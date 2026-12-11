import base64
import json
import unittest

from scripts.hr_oidc_subject_diagnostics import (
    classify_subject, decode_unverified_claims, ephemeral_subject_fingerprint,
)


RUNNER = "happytiswis-sudo/engineering-career-radar-runner"
WORKFLOW = RUNNER + "/.github/workflows/hr-acceptance-report.yml@refs/heads/main"
IMMUTABLE = "happytiswis-sudo@242049587/engineering-career-radar-runner@1455010889"


class OidcSubjectDiagnosticsTests(unittest.TestCase):
    def base_claims(self, sub=None):
        return {
            "sub": sub or f"repo:{RUNNER}:ref:refs/heads/main",
            "repository": RUNNER,
            "repository_owner": "happytiswis-sudo",
            "repository_id": "1455010889",
            "repository_owner_id": "242049587",
            "ref": "refs/heads/main",
            "workflow_ref": WORKFLOW,
        }

    def test_legacy_repository_subject_matches_all_signed_context(self):
        result = classify_subject(self.base_claims())
        self.assertEqual(result["subject_kind"], "owner_repository_ref")
        self.assertTrue(result["subject_repo_name_matches_repository_claim"])
        self.assertTrue(result["subject_repo_name_matches_workflow_ref_repository"])
        self.assertTrue(result["subject_matches_signed_repository_ref"])
        self.assertTrue(result["subject_matches_signed_repository_identity_ref"])

    def test_immutable_subject_matches_owner_repo_ids_and_signed_workflow(self):
        result = classify_subject(self.base_claims(f"repo:{IMMUTABLE}:ref:refs/heads/main"))
        self.assertEqual(result["subject_kind"], "immutable_owner_repo_id_ref")
        self.assertTrue(result["subject_repo_component_is_immutable_id_format"])
        self.assertFalse(result["subject_repo_component_matches_repository_claim_exact"])
        self.assertTrue(result["subject_repo_name_matches_repository_claim"])
        self.assertTrue(result["subject_repo_name_matches_repository_claim_casefold"])
        self.assertTrue(result["subject_repo_name_matches_workflow_ref_repository"])
        self.assertTrue(result["subject_owner_name_matches_repository_owner_claim"])
        self.assertTrue(result["subject_owner_id_matches_repository_owner_id_claim"])
        self.assertTrue(result["subject_repo_id_matches_repository_id_claim"])
        self.assertTrue(result["subject_matches_expected_immutable_repository_identity"])
        self.assertTrue(result["subject_matches_signed_repository_identity_ref"])
        self.assertFalse(result["subject_matches_signed_repository_ref"])

    def test_case_only_repository_difference_is_detected_not_normalized_away(self):
        claims = self.base_claims(f"repo:{RUNNER.upper()}:ref:refs/heads/main")
        result = classify_subject(claims)
        self.assertFalse(result["subject_repo_name_matches_repository_claim"])
        self.assertTrue(result["subject_repo_name_matches_repository_claim_casefold"])
        self.assertFalse(result["subject_repo_name_matches_workflow_ref_repository"])
        self.assertTrue(result["subject_repo_name_matches_workflow_ref_repository_casefold"])
        self.assertFalse(result["subject_matches_signed_repository_identity_ref"])

    def test_immutable_owner_or_repository_id_mismatch_is_detected(self):
        wrong_owner_id = "other-owner@999999/engineering-career-radar-runner@1455010889"
        result = classify_subject(self.base_claims(f"repo:{wrong_owner_id}:ref:refs/heads/main"))
        self.assertFalse(result["subject_owner_id_matches_repository_owner_id_claim"])
        self.assertFalse(result["subject_matches_expected_immutable_repository_identity"])
        wrong_repo_id = "happytiswis-sudo@242049587/engineering-career-radar-runner@999999"
        result = classify_subject(self.base_claims(f"repo:{wrong_repo_id}:ref:refs/heads/main"))
        self.assertFalse(result["subject_repo_id_matches_repository_id_claim"])
        self.assertFalse(result["subject_matches_expected_immutable_repository_identity"])

    def test_subject_matches_reusable_workflow_repository_separately(self):
        reusable_repo = "trusted-org/shared-workflows"
        claims = self.base_claims(f"repo:{reusable_repo}:ref:refs/heads/main")
        claims["job_workflow_ref"] = reusable_repo + "/.github/workflows/reusable.yml@refs/heads/main"
        result = classify_subject(claims)
        self.assertFalse(result["subject_repo_name_matches_repository_claim"])
        self.assertTrue(result["subject_repo_name_matches_job_workflow_ref_repository"])
        self.assertTrue(result["job_workflow_ref_repository_present"])

    def test_unrelated_repository_is_not_accepted(self):
        result = classify_subject(self.base_claims("repo:attacker/other:ref:refs/heads/main"))
        self.assertFalse(result["subject_repo_name_matches_repository_claim"])
        self.assertFalse(result["subject_matches_signed_repository_identity_ref"])

    def test_wrong_ref_is_not_accepted(self):
        result = classify_subject(self.base_claims(f"repo:{RUNNER}:ref:refs/heads/feature"))
        self.assertFalse(result["subject_ref_matches_ref_claim"])
        self.assertFalse(result["subject_matches_signed_repository_identity_ref"])

    def test_numeric_repository_subject_is_classified_not_authorized(self):
        result = classify_subject(self.base_claims("repo:1455010889:ref:refs/heads/main"))
        self.assertEqual(result["subject_kind"], "numeric_repository_ref")
        self.assertFalse(result["subject_repo_name_matches_repository_claim"])
        self.assertFalse(result["subject_matches_expected_immutable_repository_identity"])

    def test_private_source_identity_is_not_confused_with_runner_identity(self):
        claims = self.base_claims(
            "repo:happytiswis-sudo@242049587/engineering-career-radar@1433030579:ref:refs/heads/main"
        )
        result = classify_subject(claims)
        self.assertTrue(result["subject_repo_matches_private_source_repository_id"])
        self.assertFalse(result["subject_matches_expected_immutable_repository_identity"])

    def test_workflow_ref_malformed_is_reported_only_as_absent(self):
        claims = self.base_claims()
        claims["workflow_ref"] = "not-a-workflow-ref"
        claims["job_workflow_ref"] = "not-a-workflow-ref"
        result = classify_subject(claims)
        self.assertFalse(result["workflow_ref_repository_present"])
        self.assertTrue(result["job_workflow_ref_present"])
        self.assertFalse(result["job_workflow_ref_repository_present"])

    def test_repository_component_shape_is_coarse_and_safe(self):
        result = classify_subject(self.base_claims("repo:odd/component/shape:ref:refs/heads/main"))
        self.assertEqual(result["subject_kind"], "other_repository_component_ref")
        self.assertFalse(result["subject_repo_component_is_immutable_id_format"])
        self.assertFalse(any(isinstance(value, str) and "odd" in value for value in result.values()))

    def test_pull_request_and_environment_subjects_are_distinguished(self):
        self.assertEqual(classify_subject({"sub": "repo:owner/repo:pull_request"})["subject_kind"], "pull_request")
        self.assertEqual(classify_subject({"sub": "repo:owner/repo:environment:prod"})["subject_kind"], "environment")

    def test_decode_is_explicitly_unverified_and_malformed_is_safe(self):
        payload = base64.urlsafe_b64encode(json.dumps({"sub": "repo:owner/repo:pull_request"}).encode()).decode().rstrip("=")
        self.assertEqual(decode_unverified_claims("a." + payload + ".c")["sub"], "repo:owner/repo:pull_request")
        self.assertEqual(decode_unverified_claims("not-a-jwt"), {})

    def test_fingerprint_is_ephemeral_and_not_the_subject(self):
        first = ephemeral_subject_fingerprint("private-subject")
        second = ephemeral_subject_fingerprint("private-subject")
        self.assertNotEqual(first, "private-subject")
        self.assertNotEqual(first, second)
        self.assertEqual(ephemeral_subject_fingerprint(None), "unavailable")


if __name__ == "__main__":
    unittest.main()
