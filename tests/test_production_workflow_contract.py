from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


WORKFLOW = Path(".github/workflows/production-scan.yml").read_text(encoding="utf-8")
CLORO_LIVE_SMOKE_WORKFLOW = Path(".github/workflows/cloro-live-auth-smoke.yml").read_text(encoding="utf-8")
RUNNER_SMOKE_WORKFLOW = Path(".github/workflows/runner-smoke.yml").read_text(encoding="utf-8")


class ProductionWorkflowContractTests(unittest.TestCase):
    def test_workflow_is_manual_only(self):
        self.assertIn("workflow_dispatch:", WORKFLOW)
        self.assertNotIn("\n  schedule:", WORKFLOW)
        self.assertNotIn("github.event_name == 'schedule'", WORKFLOW)
        self.assertNotIn("\n  pull_request:", WORKFLOW)
        self.assertIn("permissions:\n  contents: read", WORKFLOW)

    def test_private_source_checkout_is_read_only_and_ephemeral(self):
        self.assertIn("repository: happytiswis-sudo/engineering-career-radar", WORKFLOW)
        self.assertIn("ref: main", WORKFLOW)
        self.assertIn("token: ${{ secrets.PRIVATE_SOURCE_READ_TOKEN }}", WORKFLOW)
        self.assertIn("path: private-source", WORKFLOW)
        self.assertIn("persist-credentials: false", WORKFLOW)
        self.assertIn("rm -rf private-source", WORKFLOW)

    def test_publication_is_explicitly_gated_and_preflighted(self):
        self.assertGreaterEqual(WORKFLOW.count("CAREER_RADAR_ENABLE_PRODUCTION_PUBLISH == 'true'"), 5)
        self.assertIn("Verify Supabase credentials and storage admission before scanning", WORKFLOW)
        for name in (
            "HF_TOKEN", "HF_SPACE_ID", "SUPABASE_URL",
            "SUPABASE_SERVICE_ROLE_KEY", "DASHBOARD_API_KEY", "ARCHIVE_CI_TOKEN",
        ):
            self.assertIn(name, WORKFLOW)

    def test_private_results_are_separate_from_production_publishing(self):
        self.assertIn("enable_private_results:", WORKFLOW)
        self.assertIn("inputs.enable_private_results == true", WORKFLOW)
        self.assertIn("Verify private result-store credentials before writing shortlisted jobs", WORKFLOW)
        self.assertIn("vars.CAREER_RADAR_ENABLE_PRODUCTION_PUBLISH == 'true' && inputs.enable_production_publish == true", WORKFLOW)
        self.assertIn("Persist completed shortlist to Supabase (primary results store)", WORKFLOW)
        self.assertIn("Publish public Hugging Face mirror (explicit production authorization only)", WORKFLOW)
        self.assertIn("Verify explicitly authorized Hugging Face publication and history index", WORKFLOW)
        self.assertIn("enable_production_publish:", WORKFLOW)

    def test_supabase_persistence_defaults_on_and_is_preflighted_before_scan(self):
        self.assertIn("enable_private_telemetry:", WORKFLOW)
        self.assertIn("enable_private_results:", WORKFLOW)
        self.assertIn('description: "Persist aggregate-only verified scan telemetry to private Supabase (no vacancy rows)"', WORKFLOW)
        self.assertIn('description: "Persist shortlisted jobs and the discoverable run manifest to private Supabase (the authoritative Results store); public mirrors require separate explicit production authorization"', WORKFLOW)
        self.assertIn("Verify Supabase credentials and storage admission before scanning", WORKFLOW)
        self.assertIn("from storage_preflight import check_supabase", WORKFLOW)
        self.assertIn("Supabase service-role authentication, usage RPC and 80% storage admission verified before scanning.", WORKFLOW)
        self.assertLess(WORKFLOW.index("Verify Supabase credentials and storage admission before scanning"),
                        WORKFLOW.index("Find jobs and compare against private master CV"))
        self.assertIn("default: true", WORKFLOW[WORKFLOW.index("enable_private_telemetry:"):WORKFLOW.index("enable_private_results:")])
        self.assertIn("default: true", WORKFLOW[WORKFLOW.index("enable_private_results:"):WORKFLOW.index("permissions:")])

    def test_huggingface_guard_runs_for_every_requested_mirror_and_skips_are_not_warned(self):
        self.assertIn("Check Hugging Face Space capacity before mirror upload", WORKFLOW)
        self.assertIn("id: storage-guardian-hf", WORKFLOW)
        self.assertIn("vars.CAREER_RADAR_ENABLE_PRODUCTION_PUBLISH == 'true' && inputs.enable_production_publish == true", WORKFLOW)
        self.assertIn("steps.storage-guardian-hf.outputs.hf_write_admitted == 'true'", WORKFLOW)
        warning=WORKFLOW[WORKFLOW.index("Warn when an explicitly authorized Hugging Face mirror refresh"):WORKFLOW.index("Remove private source checkout")]
        self.assertIn("steps.storage-guardian-hf.outcome == 'failure'", warning)
        self.assertIn("steps.storage-guardian-hf.outcome == 'success' && steps.storage-guardian-hf.outputs.hf_write_admitted != 'true'", warning)
        self.assertNotIn("steps.storage-guardian-hf.outputs.hf_write_admitted != 'true' ||", warning)
        self.assertIn("hf-storage-guardian-report.json", warning)
        self.assertIn("stop_threshold_bytes", warning)
        self.assertIn("item.get('write_admission') != 'allowed'", warning)
        self.assertIn("measured_used_bytes", warning)
        self.assertIn("projected_used_bytes", warning)

    def test_supabase_and_huggingface_publishers_verify_readback(self):
        self.assertIn("run: python persist_scan_telemetry.py", WORKFLOW)
        self.assertIn("run: python publish_supabase_jobs.py", WORKFLOW)
        self.assertIn("Verify explicitly authorized Hugging Face publication and history index", WORKFLOW)
        self.assertIn("remote_jobs=hf_hub_download", WORKFLOW)
        self.assertIn("remote_index=hf_hub_download", WORKFLOW)

    def test_cloro_is_enabled_with_two_private_runner_secrets_and_sanitized_preflight(self):
        self.assertIn("CLORO_SEARCH_ENABLED: 'true'", WORKFLOW)
        self.assertIn("CLORO_API_KEY_1: ${{ secrets.CLORO_API_KEY_1 }}", WORKFLOW)
        self.assertIn("CLORO_API_KEY_2: ${{ secrets.CLORO_API_KEY_2 }}", WORKFLOW)
        self.assertIn("Report Cloro API credential readiness (sanitized)", WORKFLOW)
        preflight=WORKFLOW[WORKFLOW.index("Report Cloro API credential readiness (sanitized)"):WORKFLOW.index("Find jobs and compare against private master CV")]
        self.assertIn("configured", preflight)
        self.assertNotIn("echo ${CLORO_API_KEY_1}", preflight)
        self.assertNotIn("echo ${CLORO_API_KEY_2}", preflight)

    def test_primary_supabase_and_history_publish_steps_are_preserved(self):
        self.assertIn("Persist completed shortlist to Supabase (primary results store)", WORKFLOW)
        self.assertIn("run: python publish_supabase_jobs.py", WORKFLOW)
        self.assertIn("SUPABASE_SERVICE_ROLE_KEY: ${{ secrets.SUPABASE_SERVICE_ROLE_KEY }}", WORKFLOW)
        self.assertIn("run: python publish_history.py", WORKFLOW)
        self.assertIn('python radar.py > "$RUNNER_TEMP/career-radar-scan.log" 2>&1', WORKFLOW)
        self.assertIn("HIMALAYAS_API_KEY: ${{ secrets.HIMALAYAS_API_KEY }}", WORKFLOW)

    def test_public_logs_and_artifacts_do_not_expose_private_scan_output(self):
        self.assertIn('python radar.py > "$RUNNER_TEMP/career-radar-scan.log" 2>&1', WORKFLOW)
        self.assertIn("A redacted traceback report will be attached", WORKFLOW)
        self.assertIn("career-radar-sanitized-failure", WORKFLOW)
        self.assertIn("scan-failure-sanitized.json", WORKFLOW)
        self.assertIn("traceback_frames", WORKFLOW)
        self.assertIn("Exception message, source lines, paths, environment, CV, search profile, job and provider data omitted.", WORKFLOW)
        self.assertNotIn("print(log)", WORKFLOW)
        self.assertNotIn("print(exc)", WORKFLOW)
        self.assertIn("Job titles, employer names, vacancy URLs, descriptions and CV content", WORKFLOW)
        # The only allowed artifact is an aggregate retrieval-telemetry
        # bundle; detailed board identifiers and vacancy data remain private.
        self.assertIn("actions/upload-artifact@v4", WORKFLOW)
        self.assertIn("path: private-source/source-yield-history.json", WORKFLOW)
        self.assertIn("retention-days: 90", WORKFLOW)
        start=WORKFLOW.index("      - name: Prepare privacy-safe source-yield history artifact")
        end=WORKFLOW.index("      - name: Persist verified scan telemetry to private Supabase",start)
        artifact_block=WORKFLOW[start:end]
        self.assertIn("public_aggregate_artifact(data,receipt)", artifact_block)
        # The artifact schema is owned by the private scanner helper imported
        # above, not duplicated inline in this public orchestration workflow.
        self.assertIn("from scan_telemetry import public_aggregate_artifact, verify_scan_telemetry", artifact_block)
        private_helper = Path("private-source/scan_telemetry.py")
        self.assertIn("source_board_aggregate", (private_helper.read_text(encoding="utf-8")
                                                  if private_helper.exists()
                                                  else WORKFLOW))
        # Deny-list field names are intentionally present in the sanitizer;
        # the resulting artifact is separately checked by scan_telemetry tests.
        for forbidden in ("'jobs':", "'vacancy_identity_hashes':", "'identity_hashes':",
                          "'description':", "'slug':", "'board_url':"):
            self.assertNotIn(forbidden, artifact_block)
        self.assertNotIn("'source_board_metrics':", artifact_block)
        self.assertIn("safe_groups", WORKFLOW)
        self.assertNotIn("safe_boards.append", WORKFLOW)
        self.assertIn("CAREER_RADAR_RUNNER_REPOSITORY: happytiswis-sudo/engineering-career-radar-runner", WORKFLOW)


RUNNER_VALIDATION_WORKFLOW = Path(".github/workflows/runner-workflow-validation.yml").read_text(encoding="utf-8")
CLORO_PREFLIGHT_WORKFLOW = Path(".github/workflows/cloro-credentials-preflight.yml").read_text(encoding="utf-8")


class CloroRunnerValidationTests(unittest.TestCase):
    def test_runner_pr_checks_both_cloro_secrets_and_candidate_regression(self):
        self.assertIn("cloro-credential-presence:", RUNNER_VALIDATION_WORKFLOW)
        self.assertIn("secrets.CLORO_API_KEY_1", RUNNER_VALIDATION_WORKFLOW)
        self.assertIn("secrets.CLORO_API_KEY_2", RUNNER_VALIDATION_WORKFLOW)
        self.assertIn("cloro-private-candidate-regression:", RUNNER_VALIDATION_WORKFLOW)
        import re
        candidate = re.search(r"private_fallback_ref: ([0-9a-f]{40})", RUNNER_VALIDATION_WORKFLOW)
        self.assertIsNotNone(candidate, "PR validation must retain an immutable private scanner fallback SHA")
        self.assertEqual(candidate.group(1), "453298f4fed0404a4c9413e3dcb787deb4062c0b")
        reusable = (ROOT / ".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        self.assertIn('[tinyfish-firecrawl-candidate]', reusable)
        self.assertIn('candidate="feat/tinyfish-firecrawl-retrieval-20261121"', reusable)
        self.assertIn("inputs.private_ref", RUNNER_VALIDATION_WORKFLOW)
        self.assertIn("Cloro stays safely inactive until a key is present", RUNNER_VALIDATION_WORKFLOW)
        self.assertNotIn("exit 1", RUNNER_VALIDATION_WORKFLOW[RUNNER_VALIDATION_WORKFLOW.index("cloro-credential-presence:"):RUNNER_VALIDATION_WORKFLOW.index("cloro-private-candidate-regression:")])


    def test_live_smoke_uses_cloro_google_monitor_schema_and_two_independent_keys(self):
        self.assertIn('"country": "DE"', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertIn('"hl": "de"', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertIn('"pages": 1', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertNotIn('"language":', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertNotIn('"num":', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertIn('("account_1", "CLORO_API_KEY_1")', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertIn('("account_2", "CLORO_API_KEY_2")', CLORO_LIVE_SMOKE_WORKFLOW)
        self.assertIn("no retry/fallback was used", CLORO_LIVE_SMOKE_WORKFLOW)


class CloroCredentialPreflightTests(unittest.TestCase):
    def test_preflight_checks_both_keys_without_api_calls_or_secret_echo(self):
        self.assertIn("workflow_dispatch:", CLORO_PREFLIGHT_WORKFLOW)
        self.assertIn("CLORO_API_KEY_1: ${{ secrets.CLORO_API_KEY_1 }}", CLORO_PREFLIGHT_WORKFLOW)
        self.assertIn("CLORO_API_KEY_2: ${{ secrets.CLORO_API_KEY_2 }}", CLORO_PREFLIGHT_WORKFLOW)
        self.assertIn("No Cloro API requests were made", CLORO_PREFLIGHT_WORKFLOW)
        self.assertNotIn("curl ", CLORO_PREFLIGHT_WORKFLOW)
        self.assertNotIn("urllib", CLORO_PREFLIGHT_WORKFLOW)
        self.assertNotIn("echo ${CLORO_API_KEY_1}", CLORO_PREFLIGHT_WORKFLOW)
        self.assertNotIn("echo ${CLORO_API_KEY_2}", CLORO_PREFLIGHT_WORKFLOW)


DEPLOY_WORKFLOW = Path(".github/workflows/deploy-cloudflare-dashboard.yml").read_text(encoding="utf-8")


class CloudflareDeploymentWorkflowContractTests(unittest.TestCase):
    def test_dashboard_deployment_is_manual_or_explicit_marker_gated(self):
        self.assertIn("workflow_dispatch:", DEPLOY_WORKFLOW)
        self.assertIn("\n  push:", DEPLOY_WORKFLOW)
        self.assertIn("- .github/workflows/deploy-cloudflare-dashboard.yml", DEPLOY_WORKFLOW)
        self.assertIn("github.event_name == 'workflow_dispatch'", DEPLOY_WORKFLOW)
        self.assertIn("contains(github.event.head_commit.message, '[dashboard-deploy]')", DEPLOY_WORKFLOW)
        self.assertNotIn("\n  schedule:", DEPLOY_WORKFLOW)
        self.assertIn("permissions:\n  contents: read", DEPLOY_WORKFLOW)

    def test_production_deployment_requires_fresh_signed_guardian_before_upload(self):
        gate = DEPLOY_WORKFLOW.index("Require fresh signed R2 Guardian before any production deployment")
        dashboard = DEPLOY_WORKFLOW.index("Deploy dashboard Worker and public asset bundle")
        bridge = DEPLOY_WORKFLOW.index("Deploy search Bridge Worker")
        self.assertLess(gate, dashboard)
        self.assertLess(gate, bridge)
        block = DEPLOY_WORKFLOW[gate:dashboard]
        self.assertIn("if: github.event_name != 'pull_request'", block)
        self.assertIn("/api/bridge/backup-health", block)
        for check in ("ready", "guardian_fresh", "guardian_admitted", "guardian_metrics_complete", "guardian_fresh_detail"):
            self.assertIn(check, block)
        self.assertIn("Production deployment blocked by backup Guardian", block)
        self.assertIn("no backup objects were modified", block)

    def test_private_dashboard_source_is_read_only_and_ephemeral(self):
        self.assertIn("repository: happytiswis-sudo/engineering-career-radar", DEPLOY_WORKFLOW)
        self.assertIn("github.event.pull_request.title, '[validate-private-branch]'", DEPLOY_WORKFLOW)
        self.assertIn("github.head_ref || 'main'", DEPLOY_WORKFLOW)
        self.assertIn("ref: ${{ github.event_name == 'pull_request'", DEPLOY_WORKFLOW)
        self.assertIn("token: ${{ secrets.PRIVATE_SOURCE_READ_TOKEN }}", DEPLOY_WORKFLOW)
        self.assertIn("persist-credentials: false", DEPLOY_WORKFLOW)
        self.assertIn("rm -rf private-source", DEPLOY_WORKFLOW)

    def test_cloudflare_credentials_are_required_and_not_embedded(self):
        self.assertIn("secrets.CLOUDFLARE_API_TOKEN", DEPLOY_WORKFLOW)
        self.assertIn("vars.CLOUDFLARE_ACCOUNT_ID", DEPLOY_WORKFLOW)
        self.assertIn("workingDirectory: private-source", DEPLOY_WORKFLOW)
        self.assertNotIn("apiToken: ", DEPLOY_WORKFLOW.replace("apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}", ""))


SPACE_UI_WORKFLOW = Path(".github/workflows/sync-space-ui.yml").read_text(encoding="utf-8")


class SpaceUiSyncWorkflowContractTests(unittest.TestCase):
    def test_space_ui_sync_is_manual_or_explicit_marker_gated_and_read_only_checkout(self):
        self.assertIn("workflow_dispatch:", SPACE_UI_WORKFLOW)
        self.assertIn("\n  push:", SPACE_UI_WORKFLOW)
        self.assertIn("branches:\\n      - main", SPACE_UI_WORKFLOW)
        self.assertNotIn("paths:", SPACE_UI_WORKFLOW)
        self.assertIn("if: github.ref == 'refs/heads/main' && (github.event_name == 'workflow_dispatch' || contains(github.event.head_commit.message, '[space-ui-sync]'))", SPACE_UI_WORKFLOW)
        self.assertIn("github.event_name == 'workflow_dispatch'", SPACE_UI_WORKFLOW)
        self.assertIn("contains(github.event.head_commit.message, '[space-ui-sync]')", SPACE_UI_WORKFLOW)
        self.assertIn("permissions:\n  contents: read", SPACE_UI_WORKFLOW)
        self.assertIn("repository: happytiswis-sudo/engineering-career-radar", SPACE_UI_WORKFLOW)
        self.assertIn("token: ${{ secrets.PRIVATE_SOURCE_READ_TOKEN }}", SPACE_UI_WORKFLOW)
        self.assertIn("persist-credentials: false", SPACE_UI_WORKFLOW)
        self.assertIn("rm -rf private-source", SPACE_UI_WORKFLOW)

    def test_space_ui_sync_requires_account_wide_storage_admission_before_any_upload(self):
        guardian=SPACE_UI_WORKFLOW.index("Check account-wide Hugging Face capacity before UI writes")
        publisher=SPACE_UI_WORKFLOW.index("Publish allowlisted UI assets only")
        self.assertLess(guardian,publisher)
        self.assertIn("python storage_preflight.py", SPACE_UI_WORKFLOW)
        self.assertIn("CHECK_HF_STORAGE: 'true'", SPACE_UI_WORKFLOW)
        self.assertIn("CHECK_SUPABASE_STORAGE: 'false'", SPACE_UI_WORKFLOW)
        self.assertIn("steps.storage-guardian-hf.outputs.hf_write_admitted == 'true'", SPACE_UI_WORKFLOW)
        self.assertIn("Warn when requested UI sync is blocked by Hugging Face capacity", SPACE_UI_WORKFLOW)
        self.assertIn("item.get('write_admission') != 'allowed'", SPACE_UI_WORKFLOW)
        self.assertIn("measured_used_bytes", SPACE_UI_WORKFLOW)

    def test_space_ui_sync_has_explicit_asset_allowlist_and_no_private_data_upload(self):
        for asset in ("README.md", "index.html", "frontend-v3.js", "frontend-v3.css", "ui-v2.js", "ui-v2.css", "roles-manager.js"):
            self.assertIn('"' + asset + '"', SPACE_UI_WORKFLOW)
        self.assertIn("secrets.HF_TOKEN", SPACE_UI_WORKFLOW)
        self.assertIn("vars.HF_SPACE_ID", SPACE_UI_WORKFLOW)
        self.assertIn("No jobs, CV, secrets, or scan history were uploaded.", SPACE_UI_WORKFLOW)


KEEPALIVE_WORKFLOW = Path(".github/workflows/keep-n8n-space-awake.yml").read_text(encoding="utf-8")


class KeepaliveWorkflowContractTests(unittest.TestCase):
    def test_keepalive_is_scheduled_and_manual_without_private_checkout(self):
        self.assertIn('cron: "17 */6 * * *"', KEEPALIVE_WORKFLOW)
        self.assertIn("workflow_dispatch:", KEEPALIVE_WORKFLOW)
        self.assertIn("permissions:\n  contents: read", KEEPALIVE_WORKFLOW)
        self.assertNotIn("actions/checkout", KEEPALIVE_WORKFLOW)
        self.assertNotIn("engineering-career-radar", KEEPALIVE_WORKFLOW)

    def test_keepalive_fails_closed_and_uses_authenticated_health_check(self):
        self.assertIn("secrets.HF_TOKEN", KEEPALIVE_WORKFLOW)
        self.assertIn("vars.N8N_SPACE_URL", KEEPALIVE_WORKFLOW)
        self.assertIn("if: ${{ vars.N8N_SPACE_URL != '' }}", KEEPALIVE_WORKFLOW)
        self.assertIn('url = base + "/healthz"', KEEPALIVE_WORKFLOW)
        self.assertIn('"Authorization": "Bearer " + token', KEEPALIVE_WORKFLOW)
        self.assertIn("sys.exit(1)", KEEPALIVE_WORKFLOW)


COLLISION_AUDIT_WORKFLOW = Path(".github/workflows/audit-url-collisions.yml").read_text(encoding="utf-8")
VACANCY_AUDIT_WORKFLOW = Path(".github/workflows/investigate-new-opportunities.yml").read_text(encoding="utf-8")
REGISTRY_RECONCILE_WORKFLOW = Path(".github/workflows/reconcile-seen-registry.yml").read_text(encoding="utf-8")
PRODUCTION_SCAN_WORKFLOW = Path(".github/workflows/production-scan.yml").read_text(encoding="utf-8")


class PrivateAuditWorkflowContracts(unittest.TestCase):
    def test_collision_audit_is_manual_private_checkout_and_sanitized(self):
        self.assertIn("workflow_dispatch:", COLLISION_AUDIT_WORKFLOW)
        self.assertIn("PRIVATE_SOURCE_READ_TOKEN", COLLISION_AUDIT_WORKFLOW)
        self.assertIn("persist-credentials: false", COLLISION_AUDIT_WORKFLOW)
        self.assertIn("AUDIT_REQUEST_FILE", COLLISION_AUDIT_WORKFLOW)
        self.assertIn("collision-audit-private.json", COLLISION_AUDIT_WORKFLOW)
        self.assertIn("Sanitized collision audit summary", COLLISION_AUDIT_WORKFLOW)
        self.assertNotIn("actions/upload-artifact", COLLISION_AUDIT_WORKFLOW)
        self.assertIn("rm -rf private-source", COLLISION_AUDIT_WORKFLOW)
        self.assertNotIn("\n  push:", COLLISION_AUDIT_WORKFLOW)

    def test_vacancy_audit_redacts_individual_postings_and_urls(self):
        self.assertIn("workflow_dispatch:", VACANCY_AUDIT_WORKFLOW)
        self.assertIn("PRIVATE_SOURCE_READ_TOKEN", VACANCY_AUDIT_WORKFLOW)
        self.assertIn("all-history-private.txt", VACANCY_AUDIT_WORKFLOW)
        self.assertIn("new-vacancies-private.txt", VACANCY_AUDIT_WORKFLOW)
        self.assertIn("Sanitized vacancy audit summary", VACANCY_AUDIT_WORKFLOW)
        self.assertNotIn("actions/upload-artifact", VACANCY_AUDIT_WORKFLOW)
        self.assertIn("rm -rf private-source", VACANCY_AUDIT_WORKFLOW)
        self.assertNotIn("\n  push:", VACANCY_AUDIT_WORKFLOW)

    def test_registry_reconcile_is_serialized_and_sanitized(self):
        self.assertIn("workflow_dispatch:", REGISTRY_RECONCILE_WORKFLOW)
        self.assertIn("career-radar-production-scan", REGISTRY_RECONCILE_WORKFLOW)
        self.assertIn("PRIVATE_SOURCE_READ_TOKEN", REGISTRY_RECONCILE_WORKFLOW)
        self.assertIn("registry-private.txt", REGISTRY_RECONCILE_WORKFLOW)
        self.assertIn("Sanitized registry verification", REGISTRY_RECONCILE_WORKFLOW)
        self.assertIn("rm -rf private-source", REGISTRY_RECONCILE_WORKFLOW)
        self.assertNotIn("actions/upload-artifact", REGISTRY_RECONCILE_WORKFLOW)
        self.assertNotIn("\n  push:", REGISTRY_RECONCILE_WORKFLOW)

    def test_operational_audits_are_never_push_triggered(self):
        for workflow in (COLLISION_AUDIT_WORKFLOW, VACANCY_AUDIT_WORKFLOW, REGISTRY_RECONCILE_WORKFLOW):
            self.assertNotIn("\n  push:", workflow)
            self.assertIn("workflow_dispatch:", workflow)

PRIVATE_REGRESSION_WORKFLOW = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")


class PrivateRegressionWorkflowContractTests(unittest.TestCase):
    def test_default_regression_targets_current_private_main_read_only(self):
        self.assertIn('default: "main"', PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn("repository: happytiswis-sudo/engineering-career-radar", PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn("ref: ${{ steps.private-refs.outputs.candidate }}", PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn("PRIVATE_SOURCE_READ_TOKEN", PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn("Remove private checkout", PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn("tests/**", PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn("unittest.defaultTestLoader.discover('tests'", PRIVATE_REGRESSION_WORKFLOW)

    def test_dashboard_deploy_pr_uses_private_main_not_runner_commit_sha(self):
        self.assertIn('PR_TITLE:-', PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn('== *"[dashboard-deploy]"*', PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn('candidate="main"', PRIVATE_REGRESSION_WORKFLOW)
        self.assertIn('HEAD_COMMIT_MESSAGE" == *"[dashboard-deploy]"*', PRIVATE_REGRESSION_WORKFLOW)

    def test_all_private_huggingface_writers_share_production_scan_lock(self):
        group = "group: career-radar-production-scan"
        self.assertIn(group, PRODUCTION_SCAN_WORKFLOW)
        self.assertIn(group, REGISTRY_RECONCILE_WORKFLOW)
        self.assertIn(group, SPACE_UI_WORKFLOW)


    def test_runner_smoke_authenticates_guardian_bridge_without_r2_write(self):
        self.assertIn("Verify authenticated Bridge Guardian route without writing to R2", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("vars.CARE_RADAR_BRIDGE_URL || 'https://career-radar-bridge.happytiswis.workers.dev'", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("DASHBOARD_API_KEY: ${{ secrets.DASHBOARD_API_KEY }}", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("ARCHIVE_CI_TOKEN: ${{ secrets.ARCHIVE_CI_TOKEN }}", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("bridge+'/archives/guardian'", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("data=b'{}'", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("'X-Dashboard-Key':dashboard_key", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("'X-Archive-CI-Token':archive_token", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("'User-Agent':'CareerRadar-R2-Guardian/1.0'", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("Guardian report schema or account identity is invalid", RUNNER_SMOKE_WORKFLOW)
        self.assertIn("'r2_write':'none'", RUNNER_SMOKE_WORKFLOW)



if __name__ == "__main__":
    unittest.main()
