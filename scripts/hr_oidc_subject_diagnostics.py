"""Privacy-safe GitHub Actions OIDC subject shape classification."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
from typing import Any

EXPECTED_REPOSITORY = "happytiswis-sudo/engineering-career-radar-runner"
EXPECTED_REPOSITORY_ID = "1455010889"
EXPECTED_REPOSITORY_OWNER_ID = "242049587"
EXPECTED_REF = "refs/heads/main"
EXPECTED_PRIVATE_SOURCE_REPOSITORY = "happytiswis-sudo/engineering-career-radar"
EXPECTED_PRIVATE_SOURCE_REPOSITORY_ID = "1433030579"


def decode_unverified_claims(jwt: str) -> dict[str, Any]:
    """Decode claims for diagnostics only; this function does NOT verify JWTs."""
    parts = jwt.split(".")
    if len(parts) != 3:
        return {}
    try:
        payload = parts[1] + "=" * (-len(parts[1]) % 4)
        claims = json.loads(base64.urlsafe_b64decode(payload.encode("ascii")))
    except (ValueError, UnicodeError, json.JSONDecodeError):
        return {}
    return claims if isinstance(claims, dict) else {}


def classify_subject(claims: dict[str, Any]) -> dict[str, Any]:
    sub = claims.get("sub")
    repository = claims.get("repository")
    ref = claims.get("ref")
    is_string = isinstance(sub, str) and bool(sub)
    subject_repo = subject_ref = None
    kind = "missing_or_non_string"
    if is_string:
        if sub.startswith("repo:") and ":" in sub[5:]:
            subject_repo, suffix = sub[5:].split(":", 1)
            if suffix.startswith("ref:"):
                subject_ref = suffix[4:]
                if subject_repo.isdigit():
                    kind = "repository_id_subject"
                else:
                    kind = "branch_or_tag_ref"
            elif suffix == "pull_request":
                kind = "pull_request"
            elif suffix.startswith("environment:"):
                kind = "environment"
            elif suffix.startswith("workflow:"):
                kind = "workflow"
            else:
                kind = "repository_scoped_other"
        elif sub.startswith("repo_id:"):
            kind = "repository_id_subject"
        else:
            kind = "non_repository_subject"
    return {
        "subject_kind": kind,
        "subject_is_string": is_string,
        "subject_repo_matches_repository_claim": bool(subject_repo is not None and subject_repo == repository),
        "subject_ref_matches_ref_claim": bool(subject_ref is not None and subject_ref == ref),
        "subject_repo_is_numeric": bool(subject_repo is not None and subject_repo.isdigit()),
        "subject_repo_matches_repository_id_claim": bool(
            subject_repo is not None and subject_repo.isdigit()
            and subject_repo == str(claims.get("repository_id") or "")
        ),
        "subject_repo_matches_repository_owner_id_claim": bool(
            subject_repo is not None and subject_repo.isdigit()
            and subject_repo == str(claims.get("repository_owner_id") or "")
        ),
        "subject_repo_matches_private_source_repository_claim": subject_repo == EXPECTED_PRIVATE_SOURCE_REPOSITORY,
        "subject_repo_matches_private_source_repository_id": subject_repo == EXPECTED_PRIVATE_SOURCE_REPOSITORY_ID,
        "repository_claim_matches_expected": repository == EXPECTED_REPOSITORY,
        "ref_claim_matches_expected": ref == EXPECTED_REF,
        "subject_matches_signed_repository_ref": bool(is_string and sub == f"repo:{repository}:ref:{ref}"),
        "repository_id_claim_present": bool(claims.get("repository_id")),
        "repository_id_claim_matches_expected": str(claims.get("repository_id") or "") == EXPECTED_REPOSITORY_ID,
        "repository_owner_id_claim_matches_expected": str(claims.get("repository_owner_id") or "") == EXPECTED_REPOSITORY_OWNER_ID,
    }


def ephemeral_subject_fingerprint(subject: str | None) -> str:
    """Non-correlatable per-invocation fingerprint; never expose the subject."""
    if not isinstance(subject, str) or not subject:
        return "unavailable"
    return hmac.new(secrets.token_bytes(32), subject.encode(), hashlib.sha256).hexdigest()[:16]
