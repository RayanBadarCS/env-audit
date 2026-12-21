import tempfile
import unittest
from pathlib import Path

from env_audit import audit


class EnvironmentAuditTests(unittest.TestCase):
    def test_reports_missing_unexpected_and_empty_variables(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "example").write_text("APP_ENV=development\nDATABASE_URL=\n", encoding="utf-8")
            (root / "env").write_text("APP_ENV=production\nEXTRA=value\n", encoding="utf-8")
            missing, unexpected, empty = audit(root / "example", root / "env")

        self.assertEqual(missing, ["DATABASE_URL"])
        self.assertEqual(unexpected, ["EXTRA"])
        self.assertEqual(empty, [])

    def test_detects_empty_required_value(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "example").write_text("TOKEN=required\n", encoding="utf-8")
            (root / "env").write_text("TOKEN=\n", encoding="utf-8")
            missing, unexpected, empty = audit(root / "example", root / "env")

        self.assertEqual(missing, [])
        self.assertEqual(unexpected, [])
        self.assertEqual(empty, ["TOKEN"])


if __name__ == "__main__":
    unittest.main()
