import unittest

from scripts.check_portfolio import PortfolioError, validate_portfolio


def entry(entry_id="sample-work"):
    return {
        "id": entry_id,
        "title": "Synthetic example",
        "summary": "A test entry used only by the validator tests.",
        "agent": "ratchet",
        "status": "verified",
        "approval": "approved",
        "repository_url": "https://github.com/example/project",
        "evidence_url": "https://github.com/example/project/pull/1",
    }


class PortfolioTests(unittest.TestCase):
    def test_empty_portfolio_is_valid(self):
        self.assertEqual(validate_portfolio([]), [])

    def test_verified_and_approved_entry_is_valid(self):
        self.assertEqual(validate_portfolio([entry()]), [entry()])

    def test_unverified_entry_is_rejected(self):
        record = entry()
        record["status"] = "draft"

        with self.assertRaisesRegex(PortfolioError, "status must be verified"):
            validate_portfolio([record])

    def test_unapproved_entry_is_rejected(self):
        record = entry()
        record["approval"] = "pending"

        with self.assertRaisesRegex(PortfolioError, "approval must be approved"):
            validate_portfolio([record])

    def test_duplicate_ids_are_rejected(self):
        with self.assertRaisesRegex(PortfolioError, "duplicate portfolio id"):
            validate_portfolio([entry(), entry()])

    def test_url_with_credentials_is_rejected(self):
        record = entry()
        record["repository_url"] = "https://@github.com/example/project"

        with self.assertRaisesRegex(PortfolioError, "without credentials"):
            validate_portfolio([record])

    def test_non_github_link_is_rejected(self):
        record = entry()
        record["evidence_url"] = "https://example.invalid/evidence"

        with self.assertRaisesRegex(PortfolioError, "public HTTPS GitHub URL"):
            validate_portfolio([record])

    def test_unexpected_fields_are_rejected(self):
        record = entry()
        record["private_notes"] = "must not be published"

        with self.assertRaisesRegex(PortfolioError, "unexpected fields"):
            validate_portfolio([record])


if __name__ == "__main__":
    unittest.main()
