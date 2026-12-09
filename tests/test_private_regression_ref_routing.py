from pathlib import Path
import unittest


class PrivateRegressionRefRoutingTests(unittest.TestCase):
    def test_native_opportunities_workspace_pr_routes_to_exact_private_candidate(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        marker = '"[native-opportunities-workspace]"'
        self.assertIn(marker, workflow)
        start = workflow.index(marker)
        end = workflow.index('elif [[ "$EVENT_NAME" == "pull_request" && "${PR_TITLE:-}" == *"[role-catalog-bridge-proxy]"* ]]; then', start)
        self.assertIn('candidate="feat/native-opportunities-frontend-wiring-20261205"', workflow[start:end])

    def test_validate_private_branch_marker_uses_matching_private_branch_name(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        self.assertIn("PR_HEAD_REF: ${{ github.event.pull_request.head.ref }}", workflow)
        marker = 'PR_TITLE:-}" == *"[validate-private-branch]"*'
        self.assertIn(marker, workflow)
        start = workflow.index(marker)
        end = workflow.index('elif [[ "$EVENT_NAME" == "pull_request" && "$PR_TITLE" == docs:* ]]; then', start)
        self.assertIn('candidate="$PR_HEAD_REF"', workflow[start:end])

    def test_application_workflow_pr_marker_routes_to_private_feature_branch(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        marker = '"[application-workflow-feature]"'
        self.assertIn(marker, workflow)
        start = workflow.index(marker)
        end = workflow.index('elif [[ "$EVENT_NAME" == "pull_request" && "$PR_TITLE" == docs:* ]]; then', start)
        self.assertIn('candidate="feat/application-checklist-reminders-employer-normalization-20261129"', workflow[start:end])

    def test_observability_validation_fails_closed_on_candidate_sha_drift(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        assertion = workflow.split("name: Assert exact private candidate revision", 1)[1].split("name: Merge current private base", 1)[0]
        expected_sha = "EXPECTED_OBSERVABILITY_CANDIDATE_SHA: 5b96dfb332ddc0c82cbdfe3bb7a1529911c1264f"
        self.assertIn(expected_sha, assertion)
        marker = 'if [[ "$candidate_ref" == "fix/cloudflare-observability-20261129" && "$actual_sha" != "$EXPECTED_OBSERVABILITY_CANDIDATE_SHA" ]]; then'
        self.assertIn(marker, assertion)

    def test_application_workflow_validation_fails_closed_on_candidate_sha_drift(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        assertion = workflow.split("name: Assert exact private candidate revision", 1)[1].split("name: Merge current private base", 1)[0]
        expected_sha = "EXPECTED_APPLICATION_WORKFLOW_CANDIDATE_SHA: 2397df16e832d6b595c9ea2c59e0ed0b0e621d11"
        self.assertIn(expected_sha, assertion)
        marker = 'if [[ "$candidate_ref" == "feat/application-checklist-reminders-employer-normalization-20261129" && "$actual_sha" != "$EXPECTED_APPLICATION_WORKFLOW_CANDIDATE_SHA" ]]; then'
        self.assertIn(marker, assertion)

    def test_space_ui_sync_pr_routes_to_private_main_before_runner_sha_fallback(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        marker = 'PR_TITLE:-}" == *"[space-ui-sync]"*'
        self.assertIn(marker, workflow)
        start = workflow.index(marker)
        end = workflow.index('elif [[ "$EVENT_NAME" == "pull_request" && "$PR_TITLE" == docs:* ]]; then', start)
        self.assertIn('candidate="main"', workflow[start:end])
        self.assertLess(start, workflow.index('candidate="$PR_HEAD_SHA"', end))

    def test_docs_prs_use_private_main_before_generic_runner_sha_fallback(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        docs_marker = 'PR_TITLE" == docs:*'
        fallback_marker = 'candidate="$PR_HEAD_SHA"'
        self.assertIn(docs_marker, workflow)
        docs_start = workflow.index(docs_marker)
        docs_end = workflow.index(fallback_marker, docs_start)
        docs_route = workflow[docs_start:docs_end]
        self.assertIn('candidate="main"', docs_route)
        self.assertLess(docs_start, workflow.index('PR_HEAD_SHA', docs_end))
    def test_test_only_runner_prs_route_private_regression_to_main(self):
        workflow = Path(".github/workflows/private-scanner-regression.yml").read_text(encoding="utf-8")
        test_marker = 'PR_TITLE" == test:*'
        fallback_marker = 'candidate="$PR_HEAD_SHA"'
        self.assertIn(test_marker, workflow)
        test_start = workflow.index(test_marker)
        test_end = workflow.index(fallback_marker, test_start)
        test_route = workflow[test_start:test_end]
        self.assertIn('candidate="main"', test_route)
        self.assertLess(test_start, workflow.index('PR_HEAD_SHA', test_end))



if __name__ == "__main__":
    unittest.main()
