import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from restore_private_board_failure_state import (
    latest_archive_key,
    restore_latest_private_board_failure_state,
    sanitize_board_failure_state,
)


class RestorePrivateBoardFailureStateTests(unittest.TestCase):
    def test_archive_listing_non_progress_cursor_fails_closed(self):
        def fetch(url, headers):
            return {"objects": [], "truncated": True, "cursor": "repeat"}
        with self.assertRaisesRegex(RuntimeError, "pagination was incomplete"):
            latest_archive_key("https://bridge.example", {}, "47090000000", fetch=fetch)

    def test_malformed_listing_record_fails_closed(self):
        def fetch(url, headers):
            return {"objects": [{"key": "history/run-47080000000.json"}, "malformed"],
                    "truncated": False, "cursor": None}
        with self.assertRaisesRegex(RuntimeError, "malformed object record"):
            latest_archive_key("https://bridge.example", {}, "47090000000", fetch=fetch)

    def test_restore_uses_private_headers_and_safe_archive_key(self):
        requested = []
        document = {"schema_version": 1, "archive": True,
                    "run_id": "47080000000", "board_failure_state": {}}
        def fetch(url, headers):
            requested.append((url, headers))
            if "/archives?" in url:
                return {"objects": [{"key": "history/run-47080000000.json"}],
                        "truncated": False, "cursor": None}
            return document
        with tempfile.TemporaryDirectory() as tmp:
            restore_latest_private_board_failure_state(
                "https://bridge.example", "ci-token", "dashboard-key",
                "47090000000", Path(tmp), fetch=fetch,
            )
        self.assertEqual(requested[0][1]["X-Archive-CI-Token"], "ci-token")
        self.assertEqual(requested[0][1]["X-Dashboard-Key"], "dashboard-key")
        self.assertTrue(requested[1][0].endswith("/archives/history/run-47080000000.json"))

    def test_selects_latest_previous_run_across_bounded_pages(self):
        pages = [
            {"objects": [
                {"key": "history/run-47000000000.json"},
                {"key": "history/run-47076364288.json"},
                {"key": "jobs.json"},
            ], "truncated": True, "cursor": "next-page"},
            {"objects": [
                {"key": "history/run-47080000000.json"},
                {"key": "history/run-47090000000.json"},  # current execution, excluded
            ], "truncated": False, "cursor": None},
        ]
        calls = []
        def fetch(url, headers):
            calls.append(url)
            if "/archives?" in url:
                page_index = 0 if "cursor=" not in url else 1
                return pages[page_index]
            return {
                "schema_version": 1,
                "archive": True,
                "run_id": "47080000000",
                "board_failure_state": {},
            }
        self.assertEqual(
            latest_archive_key("https://bridge.example", {}, "47090000000", fetch=fetch),
            ("47080000000", "history/run-47080000000.json"),
        )
        self.assertEqual(len(calls), 2)

    def test_restores_only_valid_private_404_and_429_fields(self):
        document = {
            "schema_version": 1,
            "archive": True,
            "run_id": "47080000000",
            "board_failure_state": {
                "ashby|stale-board": {
                    "type": "ashby", "slug": "stale-board", "reason": "http_404",
                    "retry_after": "2026-12-30T12:00:00+00:00",
                    "last_failure_at": "2026-12-01T12:00:00+00:00",
                    "company": "PRIVATE COMPANY NAME",
                },
                "greenhouse|limited-board": {
                    "type": "greenhouse", "slug": "limited-board", "reason": "http_429",
                    "retry_after": "2026-12-04T12:00:00+00:00",
                },
                "lever|server-error": {
                    "type": "lever", "slug": "server-error", "reason": "http_503",
                    "retry_after": "2026-12-04T12:00:00+00:00",
                },
                "wrong-key|slug": {
                    "type": "ashby", "slug": "actual-slug", "reason": "http_404",
                    "retry_after": "2026-12-30T12:00:00+00:00",
                },
            },
        }
        def fetch(url, headers):
            if "/archives?" in url:
                return {"objects": [{"key": "history/run-47080000000.json"}],
                        "truncated": False, "cursor": None}
            return document
        with tempfile.TemporaryDirectory() as tmp:
            run_id, count = restore_latest_private_board_failure_state(
                "https://bridge.example", "ci-token", "dashboard-key",
                "47090000000", Path(tmp), fetch=fetch,
            )
            self.assertEqual(run_id, "47080000000")
            self.assertEqual(count, 2)
            stored = (Path(tmp) / "previous_board_failure_state.json").read_text(encoding="utf-8")
            self.assertNotIn("PRIVATE COMPANY NAME", stored)
            self.assertNotIn("company", stored)
            self.assertNotIn("http_503", stored)
            self.assertEqual(
                set(__import__("json").loads(stored)),
                {"ashby|stale-board", "greenhouse|limited-board"},
            )

    def test_latest_archive_with_empty_state_clears_stale_fallback(self):
        document = {"schema_version": 1, "archive": True,
                    "run_id": "47080000000", "board_failure_state": {}}
        def fetch(url, headers):
            if "/archives?" in url:
                return {"objects": [{"key": "history/run-47080000000.json"}],
                        "truncated": False, "cursor": None}
            return document
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(tmp) / "previous_board_failure_state.json"
            old.write_text('{"ashby|ancient":{"reason":"http_404"}}', encoding="utf-8")
            restore_latest_private_board_failure_state(
                "https://bridge.example", "ci-token", "dashboard-key",
                "47090000000", Path(tmp), fetch=fetch,
            )
            self.assertEqual(old.read_text(encoding="utf-8"), "{}")

    def test_invalid_latest_archive_does_not_overwrite_existing_state(self):
        def fetch(url, headers):
            if "/archives?" in url:
                return {"objects": [{"key": "history/run-47080000000.json"}],
                        "truncated": False, "cursor": None}
            return {"schema_version": 1, "archive": True,
                    "run_id": "47070000000", "board_failure_state": {}}
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(tmp) / "previous_board_failure_state.json"
            old.write_text('{"keep":"existing"}', encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "identity/schema validation"):
                restore_latest_private_board_failure_state(
                    "https://bridge.example", "ci-token", "dashboard-key",
                    "47090000000", Path(tmp), fetch=fetch,
                )
            self.assertEqual(old.read_text(encoding="utf-8"), '{"keep":"existing"}')

    def test_sanitizer_does_not_accept_urls_or_invalid_board_types(self):
        state = sanitize_board_failure_state({
            "https://bad|url": {
                "type": "https", "slug": "bad|url", "reason": "http_404",
                "retry_after": "2026-12-30T12:00:00+00:00",
            }
        })
        self.assertEqual(state, {})


if __name__ == "__main__":
    unittest.main()
