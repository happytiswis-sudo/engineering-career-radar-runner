import unittest
from pathlib import Path
import yaml


class ProviderSyntheticJsonWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.path = Path(".github/workflows/provider-synthetic-json-smoke.yml")
        self.workflow = yaml.load(self.path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        self.job = self.workflow["jobs"]["provider-synthetic-smoke"]
        self.step = self.job["steps"][0]
        self.script = self.step["run"]

    def test_manual_only_and_non_publishing(self):
        self.assertEqual(set(self.workflow["on"]), {"workflow_dispatch"})
        self.assertEqual(self.workflow["permissions"]["contents"], "read")
        self.assertEqual(self.workflow["concurrency"]["group"], "provider-synthetic-json-smoke")
        self.assertEqual(self.workflow["concurrency"]["cancel-in-progress"], "false")
        self.assertEqual(self.job["runs-on"], "ubuntu-latest")
        self.assertEqual(self.job["timeout-minutes"], "8")
        self.assertIn('"production_data_used": False', self.script)
        self.assertIn('"provider_settings_changed": False', self.script)
        for forbidden in (
            "enable_production_publish", "HF_TOKEN", "SUPABASE_SERVICE_ROLE_KEY",
            "R2_GUARD_API_TOKEN", "master_cv.md", "private-source/public/jobs.json",
        ):
            self.assertNotIn(forbidden, self.script)

    def test_only_provider_secrets_are_mapped_and_never_echoed(self):
        env = self.step["env"]
        self.assertEqual(env["NARAROUTER_API_KEY"], "${{ secrets.NARAROUTER_API_KEY }}")
        self.assertEqual(env["INCEPTION_API_KEY"], "${{ secrets.INCEPTION_API_KEY }}")
        self.assertEqual(env["NARAROUTER_PROVIDER"], "${{ vars.NARAROUTER_PROVIDER }}")
        self.assertNotIn("NARAROUTER_MODEL", env)
        self.assertNotIn("OPENROUTER_API_KEY", env)
        self.assertNotIn("print(os.environ", self.script)
        self.assertNotIn("Authorization", self.script.split("print(json.dumps(result", 1)[-1])

    def test_shortlist_is_provider_catalog_gated(self):
        for model in (
            "deepseek-v4-pro", "glm-5.4", "kimi-k3.1-pro",
            "claude-opus-5.5", "gpt-6-astra",
        ):
            self.assertIn('"' + model + '"', self.script)
        self.assertIn('if model not in entitled:', self.script)
        self.assertIn('base + "/models"', self.script)
        self.assertIn('base + "/chat/completions"', self.script)

    def test_nara_mirrors_current_prompt_only_request(self):
        self.assertIn('"prompt_only_current_app"', self.script)
        self.assertIn('"max_tokens": 900', self.script)
        self.assertIn('"strict_json": strict', self.script)
        self.assertIn('"schema_valid": valid', self.script)
        self.assertIn('"finish_reason": choice.get("finish_reason")', self.script)
        self.assertIn('"usage": payload.get("usage")', self.script)

    def test_mercury_has_separate_json_mode_diagnostic_probe(self):
        self.assertIn('"Inception Mercury 3"', self.script)
        self.assertIn('"mercury-3"', self.script)
        # JSON mode is added to a copied body for a separate diagnostic request;
        # the production-shaped Mercury request above must remain prompt-only.
        self.assertIn('json_mode_body = dict(body)', self.script)
        self.assertIn('json_mode_body["response_format"] = {"type": "json_object"}', self.script)
        prompt_request = self.script.index('inception_key, body')
        json_mode_copy = self.script.index('json_mode_body = dict(body)')
        json_mode_request = self.script.index('inception_key, json_mode_body')
        self.assertLess(prompt_request, json_mode_copy)
        self.assertLess(json_mode_copy, json_mode_request)
        self.assertIn('"response_format_json_object_probe"', self.script)
        self.assertIn('"prompt_only_current_app"', self.script)

    def test_artifact_is_short_lived_and_synthetic_only(self):
        artifact = self.workflow["jobs"]["provider-synthetic-smoke"]["steps"][1]
        self.assertEqual(artifact["with"]["retention-days"], "7")
        self.assertEqual(artifact["with"]["name"], "provider-synthetic-smoke-report")
        self.assertIn("provider-synthetic-smoke-report.json", artifact["with"]["path"])


if __name__ == "__main__":
    unittest.main()
