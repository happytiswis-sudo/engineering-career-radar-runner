import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class ProductionPublishGateTests(unittest.TestCase):
    def test_production_scan_is_manual_only_and_has_no_cron_trigger(self):
        workflow=(ROOT/'.github/workflows/production-scan.yml').read_text()
        triggers=workflow.split('permissions:',1)[0]
        self.assertIn('workflow_dispatch:',triggers)
        self.assertNotIn('schedule:',triggers)
        self.assertNotIn("github.event_name == 'schedule'",workflow)
        self.assertIn('enable_private_results:',triggers)

    def test_manual_publish_requires_explicit_dispatch_approval(self):
        workflow=(ROOT/'.github/workflows/production-scan.yml').read_text()
        self.assertIn('enable_production_publish:',workflow)
        self.assertIn('default: false',workflow)
        self.assertGreaterEqual(workflow.count("inputs.enable_production_publish == true"),5)
        self.assertIn("vars.CAREER_RADAR_ENABLE_PRODUCTION_PUBLISH == 'true'",workflow)

    def test_public_hugging_face_mirror_is_best_effort_only_after_explicit_authorization(self):
        workflow=(ROOT/'.github/workflows/production-scan.yml').read_text()
        publish_step=workflow.split('id: publish-dashboard',1)[1].split('id: ',1)[0]
        self.assertIn('continue-on-error: true', publish_step)
        self.assertIn('Supabase is the primary results store', publish_step)
        self.assertIn("vars.CAREER_RADAR_ENABLE_PRODUCTION_PUBLISH == 'true'", publish_step)
        self.assertIn('inputs.enable_production_publish == true', publish_step)
        self.assertNotIn("github.event_name == 'schedule'", publish_step)
        self.assertNotIn('inputs.enable_private_results == true', publish_step)
        self.assertIn('Warn when an explicitly authorized Hugging Face mirror refresh is blocked or fails', workflow)
        self.assertIn("steps.publish-dashboard.outcome == 'failure'", workflow)
        self.assertIn('Supabase remains authoritative', workflow)
        self.assertIn("steps.storage-guardian-hf.outputs.hf_write_admitted == 'true'", workflow)

    def test_migration_pushes_are_dry_run_unless_explicitly_authorized(self):
        workflow=(ROOT/'.github/workflows/migrate-space-history-to-r2.yml').read_text()
        self.assertIn("contains(github.event.head_commit.message, '[r2-migrate-live]')", workflow)
        self.assertIn('elif [[ "${{ github.event.head_commit.message }}" != *"[r2-migrate-live]"* ]]', workflow)
        self.assertIn('args+=(--dry-run)', workflow)
        self.assertIn('R2_GUARD_API_TOKEN', workflow)

    def test_r2_writes_fail_closed_without_fresh_account_wide_guardian(self):
        workflow=(ROOT/'.github/workflows/production-scan.yml').read_text()
        guardian=(ROOT/'scripts/r2_free_tier_guard.py').read_text()
        migration=(ROOT/'.github/workflows/migrate-space-history-to-r2.yml').read_text()
        self.assertNotIn('CAREER_RADAR_R2_FREE_TIER_GUARD_VERIFIED', workflow)
        self.assertIn('R2_GUARD_API_TOKEN', workflow)
        self.assertIn('Workers R2 Storage Read', guardian)
        self.assertIn('report["guardian_error"] = diagnostic', guardian)
        self.assertIn('R2_GUARD_API_TOKEN is missing', guardian)
        self.assertIn('DASHBOARD_API_KEY', workflow)
        self.assertIn('X-Dashboard-Key', guardian)
        self.assertIn('r2_free_tier_guard.py', workflow)
        self.assertIn("steps.r2-guardian-before-archive.outputs.r2_write_admitted == 'true'", workflow)
        self.assertIn("steps.r2-guardian-before-refresh.outputs.r2_write_admitted == 'true'", workflow)
        self.assertIn('DASHBOARD_API_KEY', migration)
        self.assertIn('R2_GUARD_API_TOKEN', migration)
        self.assertIn('return 0', guardian)
        self.assertNotIn('return 0 if admitted else 1', guardian)
        self.assertIn('r2_guardian_status=', guardian)
        self.assertIn('unknown_operations', guardian)
        self.assertIn('month_start = now.replace(day=1', guardian)
        self.assertIn('metrics_complete', guardian)
        private_workflow=(ROOT/'.github/workflows/r2-guardian-private-regression.yml').read_text()
        self.assertIn("private_ref: ${{ contains(github.event.pull_request.title, '[workday-query-resilience]')", private_workflow)
        self.assertIn("private_base_ref: ${{ contains(github.event.pull_request.title, '[workday-query-resilience]')", private_workflow)
        self.assertIn("fix/workday-query-resilience-and-shortlist-funnel", private_workflow)
        scanner_regression=(ROOT/'.github/workflows/private-scanner-regression.yml').read_text()
        self.assertIn('-z "${PRIVATE_REF:-}"', scanner_regression)

if __name__=='__main__':
    unittest.main()
