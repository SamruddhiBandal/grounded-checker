import unittest

from checker import check


# Codex-generated development fixtures. Applicant-authored examples belong separately.
class GroundingTests(unittest.TestCase):
    policy = "Guests can borrow one umbrella. The desk closes at 6 p.m."

    def test_supported_with_evidence(self):
        self.assertEqual(check(self.policy, "- Guests can borrow one umbrella."), [{
            "claim": "Guests can borrow one umbrella.",
            "verdict": "supported",
            "evidence": "Guests can borrow one umbrella.",
        }])

    def test_changed_quantity_and_negation_are_not_supported(self):
        result = check(
            self.policy,
            "Guests can borrow two umbrellas. Guests cannot borrow one umbrella.",
        )
        self.assertEqual([item["verdict"] for item in result], ["not_supported"] * 2)

    def test_mixed_answer(self):
        result = check(
            self.policy,
            "Guests can borrow one umbrella. A deposit is required.",
        )
        self.assertEqual([item["verdict"] for item in result], ["supported", "not_supported"])
        self.assertIsNone(result[1]["evidence"])


if __name__ == "__main__":
    unittest.main()
