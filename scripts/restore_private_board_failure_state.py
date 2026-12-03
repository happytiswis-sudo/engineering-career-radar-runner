#!/usr/bin/env python3
"""Restore only prior private ATS 404/429 cooldown state from the latest R2 scan archive.

The full archive remains in private R2. This script extracts a small allowlist of
fields into the ephemeral private-source workspace; it never writes an artifact
or prints employer/board identities.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable

ARCHIVE_KEY_RE = re.compile(r"^history/run-(\d{7,15})\.json$")
BOARD_TYPE_RE = re.compile(r"^[a-z][a-z0-9_]{0,31}$")
SLUG_RE = re.compile(r"^[^|\r\n]{1,120}$")
MAX_ARCHIVE_BYTES = 20 * 1024 * 1024
PAGE_LIMIT = 500
MAX_LIST_PAGES = 20


def request_json(url: str, headers: dict[str, str]) -> dict:
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            raw = response.read(MAX_ARCHIVE_BYTES + 1)
    except urllib.error.HTTPError as exc:
        raise RuntimeError("private R2 request returned HTTP " + str(exc.code)) from None
    except urllib.error.URLError as exc:
        raise RuntimeError("private R2 request failed: " + type(exc.reason).__name__) from None
    if len(raw) > MAX_ARCHIVE_BYTES:
        raise RuntimeError("private R2 response exceeded the archive size limit")
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise RuntimeError("private R2 response was not valid JSON") from None
    if not isinstance(payload, dict):
        raise RuntimeError("private R2 response was not a JSON object")
    return payload


def archive_headers(ci_token: str, dashboard_key: str) -> dict[str, str]:
    return {
        "X-Dashboard-Key": dashboard_key,
        "X-Archive-CI-Token": ci_token,
        "Accept": "application/json",
        "User-Agent": "CareerRadar-PrivateCooldownRestore/1.0",
    }


def latest_archive_key(bridge: str, headers: dict[str, str], current_run_id: str,
                       fetch: Callable[[str, dict[str, str]], dict] = request_json) -> tuple[str, str] | None:
    current_id = int(current_run_id)
    cursor = None
    seen_cursors: set[str] = set()
    candidates: list[tuple[int, str]] = []
    for _ in range(MAX_LIST_PAGES):
        params = {"limit": str(PAGE_LIMIT)}
        if cursor:
            params["cursor"] = cursor
        url = bridge.rstrip("/") + "/archives?" + urllib.parse.urlencode(params)
        page = fetch(url, headers)
        objects = page.get("objects")
        if not isinstance(objects, list):
            raise RuntimeError("private R2 listing omitted its object list")
        for item in objects:
            if not isinstance(item, dict) or not isinstance(item.get("key"), str):
                raise RuntimeError("private R2 listing contained a malformed object record")
            key = item["key"]
            match = ARCHIVE_KEY_RE.fullmatch(key)
            if not match:
                continue
            run_number = int(match.group(1))
            if run_number < current_id:
                candidates.append((run_number, key))
        if page.get("truncated") is not True:
            break
        next_cursor = page.get("cursor")
        if not isinstance(next_cursor, str) or not next_cursor or next_cursor in seen_cursors:
            raise RuntimeError("private R2 listing pagination was incomplete")
        seen_cursors.add(next_cursor)
        cursor = next_cursor
    else:
        raise RuntimeError("private R2 listing exceeded its bounded pagination limit")
    if not candidates:
        return None
    run_number, key = max(candidates, key=lambda row: row[0])
    return str(run_number), key


def sanitize_board_failure_state(raw: object) -> dict:
    if not isinstance(raw, dict):
        return {}
    cleaned: dict[str, dict[str, str]] = {}
    for key, value in raw.items():
        if not isinstance(key, str) or not isinstance(value, dict):
            continue
        board_type = value.get("type")
        slug = value.get("slug")
        reason = value.get("reason")
        retry_after = value.get("retry_after")
        if not isinstance(board_type, str) or not BOARD_TYPE_RE.fullmatch(board_type.casefold()):
            continue
        if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
            continue
        if reason not in ("http_404", "http_429"):
            continue
        if not isinstance(retry_after, str) or len(retry_after) > 64:
            continue
        normalized_key = (board_type + "|" + slug).casefold()
        if key.casefold() != normalized_key:
            continue
        entry = {
            "type": board_type,
            "slug": slug[:120],
            "reason": reason,
            "retry_after": retry_after,
        }
        last_failure_at = value.get("last_failure_at")
        if isinstance(last_failure_at, str) and len(last_failure_at) <= 64:
            entry["last_failure_at"] = last_failure_at
        cleaned[normalized_key] = entry
    return cleaned


def restore_latest_private_board_failure_state(
    bridge: str, ci_token: str, dashboard_key: str, current_run_id: str,
    output_dir: Path, fetch: Callable[[str, dict[str, str]], dict] = request_json,
) -> tuple[str | None, int]:
    headers = archive_headers(ci_token, dashboard_key)
    latest = latest_archive_key(bridge, headers, current_run_id, fetch=fetch)
    if latest is None:
        return None, 0
    previous_run_id, key = latest
    url = bridge.rstrip("/") + "/archives/" + urllib.parse.quote(key, safe="/")
    document = fetch(url, headers)
    if (document.get("archive") is not True or
            str(document.get("run_id") or "") != previous_run_id or
            document.get("schema_version") != 1):
        raise RuntimeError("latest private R2 archive failed identity/schema validation")
    state = sanitize_board_failure_state(document.get("board_failure_state"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "previous_board_failure_state.json"
    temporary = output_dir / ".previous_board_failure_state.json.tmp"
    temporary.write_text(json.dumps(state, separators=(",", ":")), encoding="utf-8")
    temporary.replace(destination)
    return previous_run_id, len(state)


def main() -> int:
    bridge = os.environ.get("BRIDGE_URL", "").strip()
    ci_token = os.environ.get("ARCHIVE_CI_TOKEN", "").strip()
    dashboard_key = os.environ.get("DASHBOARD_API_KEY", "").strip()
    current_run_id = os.environ.get("GITHUB_RUN_ID", "").strip()
    if not bridge or not ci_token or not dashboard_key or not re.fullmatch(r"\d{7,15}", current_run_id):
        print("Private ATS cooldown restore skipped (required configuration unavailable).")
        return 0
    try:
        run_id, count = restore_latest_private_board_failure_state(
            bridge, ci_token, dashboard_key, current_run_id, Path("private")
        )
    except Exception as exc:
        print("Private ATS cooldown restore unavailable (" + type(exc).__name__ + "); retaining existing fallback state.")
        return 0
    if run_id is None:
        print("No previous private R2 scan archive was available for ATS cooldown restoration.")
    else:
        # Deliberately emit counts only; board slugs and employer identities are private.
        print("Restored private ATS cooldown state from prior R2 scan " + run_id +
              ": " + str(count) + " active failure records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
