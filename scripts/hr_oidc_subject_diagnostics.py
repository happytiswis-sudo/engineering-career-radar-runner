"""Privacy-safe GitHub Actions OIDC subject identity classification."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import re
import secrets
from typing import Any

EXPECTED_REPOSITORY = "happytiswis-sudo/engineering-career-radar-runner"
EXPECTED_REPOSITORY_ID = "1455010889"
EXPECTED_REPOSITORY_OWNER = "happytiswis-sudo"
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


def _workflow_repository(value: Any) -> str | None:
    """Extract only owner/repository from a signed workflow_ref claim."""
    if not isinstance(value, str):
        return None
    marker = "/.github/workflows/"
    prefix, separator, suffix = value.partition(marker)
    if not separator or "@" not in suffix:
        return None
    parts = prefix.split("/")
    if len(parts) != 2 or not all(parts):
        return None
    return prefix


def _subject_repository(subject: Any) -> tuple[str | None, str | None, str]:
    """Return internal repository component/ref and a fixed shape label."""
    if not isinstance(subject, str) or not subject:
        return None, None, "missing_or_non_string"
    if not subject.startswith("repo:"):
        return None, None, "non_repository_subject"
    repository, separator, suffix = subject[5:].partition(":")
    if not separator:
        return None, None, "malformed_repository_subject"
    if suffix.startswith("ref:"):
        ref = suffix[4:]
        if re.fullmatch(r"[^/@:]+@[0-9]+/[^/@:]+@[0-9]+", repository):
            return repository, ref, "immutable_owner_repo_id_ref"
        if repository.isdigit():
            return repository, ref, "numeric_repository_ref"
        if repository.count("/") == 1:
            return repository, ref, "owner_repository_ref"
        return repository, ref, "other_repository_component_ref"
    if suffix == "pull_request":
        return repository, None, "pull_request"
    if suffix.startswith("environment:"):
        return repository, None, "environment"
    if suffix.startswith("workflow:"):
        return repository, None, "workflow"
    return repository, None, "repository_scoped_other"


def _repository_identity(component: str | None) -> tuple[str | None, str | None, str | None, str | None]:
    """Normalize name or immutable owner@id/repo@id component internally."""
    if not isinstance(component, str):
        return None, None, None, None
    immutable = re.fullmatch(r"([^/@:]+)@([0-9]+)/([^/@:]+)@([0-9]+)", component)
    if immutable:
        owner, owner_id, repository, repository_id = immutable.groups()
        return owner, owner_id, repository, repository_id
    named = re.fullmatch(r"([^/@:]+)/([^/@:]+)", component)
    if named:
        owner, repository = named.groups()
        return owner, None, repository, None
    if component.isdigit():
        return None, None, None, component
    return None, None, None, None


def classify_subject(claims: dict[str, Any]) -> dict[str, Any]:
    sub = claims.get("sub")
    repository = claims.get("repository")
    repository_owner = claims.get("repository_owner")
    ref = claims.get("ref")
    subject_component, subject_ref, kind = _subject_repository(sub)
    owner_name, owner_id, repository_name, repository_id = _repository_identity(subject_component)
    subject_name_repository = (
        f"{owner_name}/{repository_name}" if owner_name and repository_name else None
    )
    is_string = isinstance(sub, str) and bool(sub)
    workflow_repository = _workflow_repository(claims.get("workflow_ref"))
    job_workflow_repository = _workflow_repository(claims.get("job_workflow_ref"))

    def exact(left: str | None, right: Any) -> bool:
        return left is not None and isinstance(right, str) and left == right

    def casefold(left: str | None, right: Any) -> bool:
        return left is not None and isinstance(right, str) and left.casefold() == right.casefold()

    return {
        "subject_kind": kind,
        "subject_is_string": is_string,
        "subject_repo_component_has_owner_repo_shape": bool(subject_component is not None and "/" in subject_component),
        "subject_repo_component_is_numeric": bool(subject_component is not None and subject_component.isdigit()),
        "subject_repo_component_is_immutable_id_format": kind == "immutable_owner_repo_id_ref",
        "subject_repo_component_contains_uppercase": bool(
            subject_component is not None and any(character.isupper() for character in subject_component)
        ),
        "subject_repo_component_matches_repository_claim_exact": exact(subject_component, repository),
        "subject_repo_name_matches_repository_claim": exact(subject_name_repository, repository),
        "subject_repo_name_matches_repository_claim_casefold": casefold(subject_name_repository, repository),
        "subject_repo_name_matches_workflow_ref_repository": exact(subject_name_repository, workflow_repository),
        "subject_repo_name_matches_workflow_ref_repository_casefold": casefold(subject_name_repository, workflow_repository),
        "subject_repo_name_matches_job_workflow_ref_repository": exact(subject_name_repository, job_workflow_repository),
        "subject_repo_name_matches_job_workflow_ref_repository_casefold": casefold(subject_name_repository, job_workflow_repository),
        "subject_owner_name_matches_repository_owner_claim": exact(owner_name, repository_owner),
        "subject_owner_id_matches_repository_owner_id_claim": exact(owner_id, str(claims.get("repository_owner_id") or "")),
        "subject_repo_id_matches_repository_id_claim": exact(repository_id, str(claims.get("repository_id") or "")),
        "subject_owner_name_matches_expected": exact(owner_name, EXPECTED_REPOSITORY_OWNER),
        "subject_owner_id_matches_expected": exact(owner_id, EXPECTED_REPOSITORY_OWNER_ID),
        "subject_repo_name_matches_expected": exact(subject_name_repository, EXPECTED_REPOSITORY),
        "subject_repo_id_matches_expected": exact(repository_id, EXPECTED_REPOSITORY_ID),
        "subject_repo_matches_private_source_repository_claim": exact(subject_name_repository, EXPECTED_PRIVATE_SOURCE_REPOSITORY),
        "subject_repo_matches_private_source_repository_id": exact(repository_id, EXPECTED_PRIVATE_SOURCE_REPOSITORY_ID),
        "workflow_ref_repository_present": workflow_repository is not None,
        "job_workflow_ref_present": isinstance(claims.get("job_workflow_ref"), str) and bool(claims.get("job_workflow_ref")),
        "job_workflow_ref_repository_present": job_workflow_repository is not None,
        "subject_ref_matches_ref_claim": exact(subject_ref, ref),
        "repository_claim_matches_expected": exact(EXPECTED_REPOSITORY, repository),
        "repository_owner_claim_matches_expected": exact(EXPECTED_REPOSITORY_OWNER, repository_owner),
        "ref_claim_matches_expected": exact(EXPECTED_REF, ref),
        "subject_matches_signed_repository_ref": bool(
            is_string and isinstance(repository, str) and isinstance(ref, str)
            and sub == f"repo:{repository}:ref:{ref}"
        ),
        "subject_matches_signed_repository_identity_ref": bool(
            exact(subject_name_repository, repository) and exact(subject_ref, ref)
        ),
        "subject_matches_expected_immutable_repository_identity": bool(
            exact(owner_name, EXPECTED_REPOSITORY_OWNER)
            and exact(owner_id, EXPECTED_REPOSITORY_OWNER_ID)
            and exact(repository_name, EXPECTED_REPOSITORY.split("/", 1)[1])
            and exact(repository_id, EXPECTED_REPOSITORY_ID)
            and exact(subject_ref, EXPECTED_REF)
        ),
        "repository_id_claim_present": bool(claims.get("repository_id")),
        "repository_id_claim_matches_expected": str(claims.get("repository_id") or "") == EXPECTED_REPOSITORY_ID,
        "repository_owner_id_claim_matches_expected": str(claims.get("repository_owner_id") or "") == EXPECTED_REPOSITORY_OWNER_ID,
    }


def ephemeral_subject_fingerprint(subject: str | None) -> str:
    """Non-correlatable per-invocation fingerprint; never expose the subject."""
    if not isinstance(subject, str) or not subject:
        return "unavailable"
    return hmac.new(secrets.token_bytes(32), subject.encode(), hashlib.sha256).hexdigest()[:16]
