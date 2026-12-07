import unittest
from pathlib import Path


class ProviderSyntheticJsonWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.path = Path(".github/workflows/provider-synthetic-json-smoke.yml")
        self.workflow_text = self.path.read_text(encoding="utf-8")
        lines = self.workflow_text.splitlines()
        run_index = next(
            i for i, line in enumerate(lines) if line.strip() == "run: |"
        )
        run_indent = len(lines[run_index]) - len(lines[run_index].lstrip())
        script_lines = []
        for line in lines[run_index + 1:]:
            if line.strip():
                indent = len(line) - len(line.lstrip())
                if indent <= run_indent:
                    break
                script_lines.append(line[run_indent + 2:])
            else:
                script_lines.append("")
        self.script = "\n".join(script_lines)
        env_start = self.workflow_text.index("        env:\n")
        run_start = self.workflow_text.index("        run: |", env_start)
        self.env_text = self.workflow_text[env_start:run_start]

    def test_manual_only_and_non_publishing(self):
        self.assertIn("on:\n  workflow_dispatch:", self.workflow_text)
        self.assertIn("permissions:\n  contents: read", self.workflow_text)
        self.assertIn("group: provider-synthetic-json-smoke", self.workflow_text)
        self.assertIn("cancel-in-progress: false", self.workflow_text)
        self.assertIn("runs-on: ubuntu-latest", self.workflow_text)
        self.assertIn("timeout-minutes: 8", self.workflow_text)
        self.assertIn('"production_data_used": False', self.script)
        self.assertIn('"provider_settings_changed": False', self.script)
        for forbidden in (
            "enable_production_publish", "HF_TOKEN", "SUPABASE_SERVICE_ROLE_KEY",
            "R2_GUARD_API_TOKEN", "master_cv.md", "private-source/public/jobs.json",
        ):
            self.assertNotIn(forbidden, self.script)

    def test_only_provider_secrets_are_mapped_and_never_echoed(self):
        self.assertIn("NARAROUTER_API_KEY:", self.env_text)
        self.assertIn("secrets.NARAROUTER_API_KEY", self.env_text)
        self.assertIn("INCEPTION_API_KEY:", self.env_text)
        self.assertIn("secrets.INCEPTION_API_KEY", self.env_text)
        self.assertIn("NARAROUTER_PROVIDER:", self.env_text)
        self.assertIn("vars.NARAROUTER_PROVIDER", self.env_text)
        self.assertNotIn("NARAROUTER_MODEL:", self.env_text)
        self.assertNotIn("OPENROUTER_API_KEY:", self.env_text)
        self.assertNotIn("print(os.environ", self.script)
        self.assertNotIn("Authorization", self.script.split("print(json.dumps(result", 1)[-1])

    def test_shortlist_is_provider_catalog_gated(self):
        for model in (
            "deepseek-v4-pro", "glm-5.4", "kimi-k3.1-pro",
            "claude-opus-5.5", "gpt-6-astra",
        ):
            self.assertIn('"' + model + '"', self.script)
        self.assertIn("if model not in entitled:", self.script)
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
        self.assertIn("json_mode_body = dict(body)", self.script)
        self.assertIn('json_mode_body.pop("max_tokens", None)', self.script)
        self.assertIn('json_mode_body["max_completion_tokens"] = 8192', self.script)
        self.assertIn('json_mode_result["completion_token_budget"]', self.script)
        self.assertIn(
            'json_mode_body["response_format"] = {"type": "json_object"}',
            self.script,
        )
        prompt_request = self.script.index("inception_key, body")
        json_mode_copy = self.script.index("json_mode_body = dict(body)")
        json_mode_request = self.script.index("inception_key, json_mode_body")
        self.assertLess(prompt_request, json_mode_copy)
        self.assertLess(json_mode_copy, json_mode_request)
        self.assertIn('"response_format_json_object_probe"', self.script)
        self.assertIn('"prompt_only_current_app"', self.script)

    def test_nara_stops_repeating_requests_after_insufficient_credits(self):
        self.assertIn("for candidate_index, model in enumerate(CANDIDATES):", self.script)
        self.assertIn("status == 402", self.script)
        self.assertIn('"insufficient credit" in error_message', self.script)
        self.assertIn('"completion_blocked"] = "insufficient_credits"', self.script)
        self.assertIn('"status": "skipped_insufficient_credits"', self.script)
        self.assertIn("break", self.script)

    def test_artifact_is_short_lived_and_synthetic_only(self):
        self.assertIn("name: provider-synthetic-smoke-report", self.workflow_text)
        self.assertIn("retention-days: 7", self.workflow_text)
        self.assertIn("path: provider-synthetic-smoke-report.json", self.workflow_text)


if __name__ == "__main__":
    unittest.main()
