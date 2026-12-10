from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/hr-acceptance-report.yml"


class PrivateHRAcceptanceWorkflowTests(unittest.TestCase):
    def test_report_generation_is_manual_confirmed_and_main_only(self):
        workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        self.assertEqual(set(workflow["on"]), {"workflow_dispatch"})
        inputs = workflow["on"]["workflow_dispatch"]["inputs"]
        self.assertEqual(inputs["confirm_private_report"]["type"], "boolean")
        self.assertEqual(inputs["confirm_private_report"]["default"], "false")
        self.assertEqual(workflow["permissions"]["id-token"], "write")
        job = workflow["jobs"]["generate-and-store"]
        self.assertIn("refs/heads/main", job["if"])
        self.assertIn("confirm_private_report", job["if"])

    def test_private_source_checkout_is_read_only_and_pinned_to_main(self):
        workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        steps = workflow["jobs"]["generate-and-store"]["steps"]
        checkout = next(step for step in steps if step.get("name") == "Checkout private Career Radar main (read-only)")
        self.assertEqual(checkout["with"]["repository"], "happytiswis-sudo/engineering-career-radar")
        self.assertEqual(checkout["with"]["ref"], "main")
        self.assertEqual(checkout["with"]["token"], "${{ secrets.PRIVATE_SOURCE_READ_TOKEN }}")
        self.assertEqual(checkout["with"]["persist-credentials"], "false")

    def test_report_upload_uses_oidc_and_never_publishes_report_artifacts(self):
        workflow_text = WORKFLOW.read_text(encoding="utf-8")
        workflow = yaml.load(workflow_text, Loader=yaml.BaseLoader)
        steps = workflow["jobs"]["generate-and-store"]["steps"]
        generate = next(step for step in steps if step.get("name") == "Generate sanitized HR acceptance report in private runner memory")
        upload = next(step for step in steps if step.get("name") == "Obtain short-lived GitHub OIDC identity and upload encrypted report")
        cleanup = next(step for step in steps if step.get("name") == "Remove private CV checkout and report material")
        self.assertIn("scripts/generate_hr_acceptance_report.py", generate["run"])
        self.assertIn("career-radar-hr-acceptance", upload["run"])
        self.assertIn("ACTIONS_ID_TOKEN_REQUEST_TOKEN", upload["run"])
        self.assertIn("Authorization", upload["run"])
        self.assertIn("response withheld", upload["run"])
        self.assertNotIn("upload-artifact", workflow_text)
        self.assertNotIn("GITHUB_STEP_SUMMARY", workflow_text)
        self.assertEqual(cleanup["if"], "always()")
        self.assertIn("private-source", cleanup["run"])
        self.assertIn("hr-acceptance-report.json", cleanup["run"])
        self.assertNotIn("set -x", workflow_text)
        self.assertIn("CF-Ray", upload["run"])
        self.assertIn("Content-Type", upload["run"])
        self.assertIn("safe_failure_class", upload["run"])
        self.assertIn("cloudflare_edge_access_or_waf_rejection", upload["run"])
        self.assertIn("bridge_oidc_claims_rejected", upload["run"])
        self.assertIn("failed_claims", upload["run"])
        self.assertIn("failed_claims", workflow_text)
        self.assertIn("allowed_claims", upload["run"])
        self.assertIn('"workflow_ref"', upload["run"])
        self.assertIn("allowed_claims", upload["run"])
        self.assertIn("User-Agent", upload["run"])
        self.assertNotIn("error.read().decode", upload["run"])
        self.assertIn("response withheld", upload["run"])


if __name__ == "__main__":
    unittest.main()
