import importlib.util
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import MagicMock, patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "r2_free_tier_guard.py"
SPEC = importlib.util.spec_from_file_location("r2_free_tier_guard", SCRIPT)
GUARD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GUARD)


class R2FreeTierGuardianTests(unittest.TestCase):
    def report(self, **updates):
        value = {
            "metrics_complete": True,
            "admitted": True,
            "storage_class": "standard_only",
            "storage_peak_bytes": 1_000_000,
            "class_a_operations_month_to_date": 100,
            "class_b_operations_month_to_date": 100,
            "unknown_operations": [],
        }
        value.update(updates)
        return value


    def test_cloudflare_request_accepts_graphql_response_without_rest_success_flag(self):
        response_payload = {"data": {"viewer": {"accounts": []}}, "errors": None}
        response = MagicMock()
        response.__enter__.return_value.read.return_value = __import__("json").dumps(response_payload).encode()
        with patch.object(GUARD.urllib.request, "urlopen", return_value=response):
            result = GUARD.cloudflare_request(
                "https://api.cloudflare.com/client/v4/graphql",
                "test-token",
                "POST",
                {"query": "{ viewer { accounts { r2StorageAdaptiveGroups { sum { payloadSize } } } } }"},
                graphql=True,
            )
        self.assertEqual(result, response_payload)

    def test_cloudflare_request_reports_graphql_errors_without_rest_envelope(self):
        response_payload = {"data": None, "errors": [{"message": "permission denied", "path": ["viewer"]}]}
        response = MagicMock()
        response.__enter__.return_value.read.return_value = __import__("json").dumps(response_payload).encode()
        with patch.object(GUARD.urllib.request, "urlopen", return_value=response):
            with self.assertRaisesRegex(RuntimeError, "permission denied"):
                GUARD.cloudflare_request(
                    "https://api.cloudflare.com/client/v4/graphql",
                    "test-token",
                    "POST",
                    {"query": "{ viewer { accounts { r2StorageAdaptiveGroups { sum { payloadSize } } } } }"},
                    graphql=True,
                )

    def test_cloudflare_request_still_requires_success_for_rest(self):
        response_payload = {"success": False, "errors": [{"code": 10000, "message": "invalid token"}]}
        response = MagicMock()
        response.__enter__.return_value.read.return_value = __import__("json").dumps(response_payload).encode()
        with patch.object(GUARD.urllib.request, "urlopen", return_value=response):
            with self.assertRaisesRegex(RuntimeError, "code 10000: invalid token"):
                GUARD.cloudflare_request(
                    "https://api.cloudflare.com/client/v4/accounts/account/r2/metrics",
                    "test-token",
                )

    def test_admits_complete_low_usage(self):
        self.assertTrue(GUARD.evaluate(self.report()))

    def test_fails_closed_on_missing_metrics(self):
        self.assertFalse(GUARD.evaluate(self.report(metrics_complete=False)))
        self.assertFalse(GUARD.evaluate(self.report(storage_peak_bytes=None)))

    def test_fails_closed_on_unknown_operation(self):
        self.assertFalse(GUARD.evaluate(self.report(unknown_operations=["NewOperation"])))

    def test_fails_closed_on_infrequent_access(self):
        self.assertFalse(GUARD.evaluate(self.report(storage_class="mixed")))

    def test_storage_limit_has_safety_margin(self):
        self.assertTrue(GUARD.evaluate(self.report(storage_peak_bytes=6_999_999_999)))
        self.assertFalse(GUARD.evaluate(self.report(storage_peak_bytes=7_000_000_000)))

    def test_operation_limits_have_safety_margin(self):
        self.assertFalse(GUARD.evaluate(self.report(class_a_operations_month_to_date=700_000)))
        self.assertFalse(GUARD.evaluate(self.report(class_b_operations_month_to_date=7_000_000)))

    def test_operation_classification_rejects_unknown_types(self):
        rows = [
            {"dimensions": {"actionType": "PutObject"}, "sum": {"requests": 3}},
            {"dimensions": {"actionType": "GetObject"}, "sum": {"requests": 9}},
            {"dimensions": {"actionType": "DeleteObject"}, "sum": {"requests": 4}},
            {"dimensions": {"actionType": "UncataloguedNewOperation"}, "sum": {"requests": 1}},
        ]
        a, b, unknown = GUARD.classify_operations(rows)
        self.assertEqual((a, b, unknown), (3, 9, ["UncataloguedNewOperation"]))

    def test_storage_upper_bound_sums_each_bucket_peak(self):
        now = GUARD.utc_now()
        timestamp = GUARD.iso(now)
        rows = [
            {"dimensions": {"bucketName": "a", "datetime": timestamp},
             "max": {"payloadSize": 100, "metadataSize": 10, "objectCount": 1, "uploadCount": 0}},
            {"dimensions": {"bucketName": "a", "datetime": timestamp},
             "max": {"payloadSize": 120, "metadataSize": 10, "objectCount": 1, "uploadCount": 0}},
            {"dimensions": {"bucketName": "b", "datetime": timestamp},
             "max": {"payloadSize": 50, "metadataSize": 5, "objectCount": 1, "uploadCount": 0}},
        ]
        peak, latest, buckets = GUARD.storage_peak_bytes(rows)
        self.assertEqual(peak, 185)
        self.assertEqual(buckets, 2)
        self.assertEqual(latest, timestamp)

    def test_account_metrics_requires_all_class_state_fields(self):
        valid = {"success": True, "result": {
            "standard": {
                "published": {"payloadSize": 10, "metadataSize": 1, "objects": 1},
                "uploaded": {"payloadSize": 0, "metadataSize": 0, "objects": 0},
            },
            "infrequentAccess": {
                "published": {"payloadSize": 0, "metadataSize": 0, "objects": 0},
                "uploaded": {"payloadSize": 0, "metadataSize": 0, "objects": 0},
            },
        }}
        with patch.object(GUARD, "cloudflare_request", return_value=valid):
            self.assertEqual(GUARD.current_account_storage("account", "token"), (11, 0))
        incomplete = {"success": True, "result": {
            "standard": {"published": {"payloadSize": 10}, "uploaded": {}},
            "infrequentAccess": {
                "published": {"payloadSize": 0, "metadataSize": 0, "objects": 0},
                "uploaded": {"payloadSize": 0, "metadataSize": 0, "objects": 0},
            },
        }}
        with patch.object(GUARD, "cloudflare_request", return_value=incomplete):
            with self.assertRaisesRegex(RuntimeError, "omitted"):
                GUARD.current_account_storage("account", "token")

    def test_storage_fails_closed_on_pending_multipart_uploads(self):
        timestamp = GUARD.iso(GUARD.utc_now())
        rows = [{"dimensions": {"bucketName": "bucket", "datetime": timestamp},
                 "max": {"payloadSize": 10, "metadataSize": 1,
                         "objectCount": 1, "uploadCount": 1}}]
        with self.assertRaisesRegex(RuntimeError, "multipart"):
            GUARD.storage_peak_bytes(rows)

    def test_graphql_uses_month_to_date_for_operations_and_storage(self):
        operations_start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        storage_start = operations_start
        end = datetime(2026, 1, 31, tzinfo=timezone.utc)
        response = {"data": {"viewer": {"accounts": [{
            "r2OperationsAdaptiveGroups": [{"sum": {"requests": 1}, "dimensions": {"actionType": "GetObject"}}],
            "r2StorageAdaptiveGroups": [{"max": {"payloadSize": 1, "metadataSize": 0},
                                         "dimensions": {"bucketName": "bucket", "datetime": "2026-01-31T00:00:00Z"}}],
        }]}}}
        with patch.object(GUARD, "cloudflare_request", return_value=response) as request:
            GUARD.graphql_query("account", "token", operations_start, storage_start, end)
        query = request.call_args.args[3]["query"]
        self.assertIn('datetime_geq: "2026-01-01T00:00:00Z"', query)
        self.assertIn('datetime_geq: "2026-01-01T00:00:00Z"', query)


    def test_guardian_publication_network_failure_denies_r2_without_failing_scan(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "github-output"
            env = {
                "CLOUDFLARE_ACCOUNT_ID": "account",
                "R2_GUARD_API_TOKEN": "cloudflare-test-token",
                "ARCHIVE_CI_TOKEN": "archive-test-token",
                "DASHBOARD_API_KEY": "dashboard-test-key",
                "BRIDGE_URL": "https://career-radar-bridge.happytiswis.workers.dev",
                "GITHUB_OUTPUT": str(output),
            }
            from contextlib import redirect_stderr
            from io import StringIO
            stderr = StringIO()
            with patch.dict(os.environ, env, clear=True), \
                 patch.object(GUARD, "graphql_query", return_value=([], [])), \
                 patch.object(GUARD, "classify_operations", return_value=(1, 1, [])), \
                 patch.object(GUARD, "storage_peak_bytes", return_value=(100, GUARD.iso(GUARD.utc_now()), 1)), \
                 patch.object(GUARD, "current_account_storage", return_value=(100, 0)), \
                 patch.object(GUARD, "publish_report", side_effect=GUARD.urllib.error.URLError("DNS unavailable")), \
                 redirect_stderr(stderr):
                result = GUARD.main()
            self.assertEqual(result, 0)
            values = output.read_text(encoding="utf-8")
            self.assertIn("r2_write_admitted=false", values)
            self.assertIn("r2_guardian_status=publication_failed", values)
            warning = stderr.getvalue()
            self.assertIn("network str host=career-radar-bridge.happytiswis.workers.dev", warning)
            self.assertIn("reason=DNS unavailable", warning)
            self.assertNotIn("ARCHIVE_CI_TOKEN", warning)

    def test_guardian_denial_is_explicit_and_nonfatal(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "github-output"
            env = {
                "CLOUDFLARE_ACCOUNT_ID": "account",
                "R2_GUARD_API_TOKEN": "cloudflare-test-token",
                "ARCHIVE_CI_TOKEN": "archive-test-token",
                "DASHBOARD_API_KEY": "dashboard-test-key",
                "BRIDGE_URL": "https://career-radar-bridge.happytiswis.workers.dev",
                "GITHUB_OUTPUT": str(output),
            }
            with patch.dict(os.environ, env, clear=True), \
                 patch.object(GUARD, "graphql_query", return_value=([], [])), \
                 patch.object(GUARD, "classify_operations", return_value=(1, 1, ["UnknownOperation"])), \
                 patch.object(GUARD, "storage_peak_bytes", return_value=(100, GUARD.iso(GUARD.utc_now()), 1)), \
                 patch.object(GUARD, "current_account_storage", return_value=(100, 0)), \
                 patch.object(GUARD, "publish_report"):
                result = GUARD.main()
            self.assertEqual(result, 0)
            values = output.read_text(encoding="utf-8")
            self.assertIn("r2_write_admitted=false", values)
            self.assertIn("r2_guardian_status=denied", values)


    def test_production_workflow_uses_canonical_bridge_and_keeps_guardian_nonfatal(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    ".github" / "workflows" / "production-scan.yml").read_text(encoding="utf-8")
        self.assertNotIn("career-radar-bridge.happytis.workers.dev", workflow)
        self.assertIn("career-radar-bridge.happytiswis.workers.dev", workflow)
        self.assertIn("steps.r2-guardian-before-state-restore.outputs.r2_write_admitted == 'true'", workflow)
        self.assertIn("steps.r2-guardian-before-refresh.outputs.r2_write_admitted == 'true'", workflow)
        self.assertIn("Warn when the R2 Guardian state-restore check cannot run", workflow)
        self.assertIn("Warn when the R2 Guardian archive admission check cannot run", workflow)
        self.assertIn("Warn when the R2 Guardian refresh cannot be verified", workflow)




if __name__ == "__main__":
    unittest.main()
