import base64
import json
import unittest

from scripts.hr_oidc_subject_diagnostics import classify_subject, decode_unverified_claims, ephemeral_subject_fingerprint


class OidcSubjectDiagnosticsTests(unittest.TestCase):
    def test_expected_repository_branch_matches_claims(self):
        claims = {"sub": "repo:happytiswis-sudo/engineering-career-radar-runner:ref:refs/heads/main",
                  "repository": "happytiswis-sudo/engineering-career-radar-runner", "ref": "refs/heads/main"}
        result = classify_subject(claims)
        self.assertEqual(result["subject_kind"], "branch_or_tag_ref")
        self.assertTrue(result["subject_repo_matches_repository_claim"])
        self.assertTrue(result["subject_ref_matches_ref_claim"])
        self.assertTrue(result["subject_matches_signed_repository_ref"])

    def test_different_repository_is_not_accepted(self):
        claims = {"sub": "repo:attacker/other:ref:refs/heads/main",
                  "repository": "happytiswis-sudo/engineering-career-radar-runner", "ref": "refs/heads/main"}
        result = classify_subject(claims)
        self.assertFalse(result["subject_repo_matches_repository_claim"])
        self.assertFalse(result["subject_matches_signed_repository_ref"])

    def test_wrong_ref_is_not_accepted(self):
        claims = {"sub": "repo:happytiswis-sudo/engineering-career-radar-runner:ref:refs/heads/feature",
                  "repository": "happytiswis-sudo/engineering-career-radar-runner", "ref": "refs/heads/main"}
        result = classify_subject(claims)
        self.assertFalse(result["subject_ref_matches_ref_claim"])
        self.assertFalse(result["subject_matches_signed_repository_ref"])

    def test_repository_id_subject_is_classified_not_authorized(self):
        result = classify_subject({"sub": "repo:1455010889:ref:refs/heads/main",
                                   "repository": "happytiswis-sudo/engineering-career-radar-runner",
                                   "ref": "refs/heads/main", "repository_id": "1455010889"})
        self.assertEqual(result["subject_kind"], "repository_id_subject")
        self.assertTrue(result["subject_repo_matches_repository_id_claim"])
        self.assertTrue(result["subject_ref_matches_ref_claim"])
        self.assertFalse(result["subject_matches_signed_repository_ref"])

    def test_numeric_subject_id_is_classified_even_when_claim_ids_do_not_match(self):
        result = classify_subject({
            "sub": "repo:1433030579:ref:refs/heads/main",
            "repository": "happytiswis-sudo/engineering-career-radar-runner",
            "repository_id": "1455010889",
            "repository_owner_id": "242049587",
            "ref": "refs/heads/main",
        })
        self.assertEqual(result["subject_kind"], "repository_id_subject")
        self.assertTrue(result["subject_repo_is_numeric"])
        self.assertFalse(result["subject_repo_matches_repository_id_claim"])
        self.assertFalse(result["subject_repo_matches_repository_owner_id_claim"])
        self.assertTrue(result["subject_repo_matches_private_source_repository_id"])
        self.assertTrue(result["subject_ref_matches_ref_claim"])
        self.assertFalse(result["subject_matches_signed_repository_ref"])

    def test_expected_repository_and_owner_ids_match_signed_claims(self):
        result = classify_subject({
            "sub": "repo:1433030579:ref:refs/heads/main",
            "repository": "happytiswis-sudo/engineering-career-radar-runner",
            "repository_id": "1455010889",
            "repository_owner_id": "242049587",
            "ref": "refs/heads/main",
        })
        self.assertTrue(result["repository_id_claim_matches_expected"])
        self.assertTrue(result["repository_owner_id_claim_matches_expected"])

    def test_unrelated_repository_and_owner_ids_do_not_match(self):
        result = classify_subject({
            "sub": "repo:999999999:ref:refs/heads/main",
            "repository": "happytiswis-sudo/engineering-career-radar-runner",
            "repository_id": "999999999",
            "repository_owner_id": "999",
            "ref": "refs/heads/main",
        })
        self.assertFalse(result["repository_id_claim_matches_expected"])
        self.assertFalse(result["repository_owner_id_claim_matches_expected"])
        self.assertFalse(result["subject_repo_matches_private_source_repository_id"])

    def test_pull_request_and_environment_subjects_are_distinguished(self):
        self.assertEqual(classify_subject({"sub": "repo:owner/repo:pull_request"})["subject_kind"], "pull_request")
        self.assertEqual(classify_subject({"sub": "repo:owner/repo:environment:prod"})["subject_kind"], "environment")

    def test_decode_is_explicitly_unverified_and_malformed_is_safe(self):
        payload = base64.urlsafe_b64encode(json.dumps({"sub": "repo:owner/repo:pull_request"}).encode()).decode().rstrip("=")
        self.assertEqual(decode_unverified_claims("a." + payload + ".c")["sub"], "repo:owner/repo:pull_request")
        self.assertEqual(decode_unverified_claims("not-a-jwt"), {})

    def test_fingerprint_does_not_equal_subject(self):
        self.assertNotEqual(ephemeral_subject_fingerprint("private-subject"), "private-subject")
        self.assertEqual(ephemeral_subject_fingerprint(None), "unavailable")


if __name__ == "__main__":
    unittest.main()
