import io
import json
import unittest
from contextlib import redirect_stdout

from adaptive_ai_crawler import __version__
from adaptive_ai_crawler.cli import main


class TestRepositorySkeleton(unittest.TestCase):
    def test_version_matches_pre_alpha(self):
        self.assertEqual(__version__, "0.1.0a0")

    def test_cli_info_reports_honest_status(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["info"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["name"], "adaptive-ai-crawler")
        self.assertFalse(payload["engine_implemented"])

    def test_research_artifacts_present(self):
        # Only runs when executing inside the source checkout (editable install).
        from pathlib import Path

        repo_root = Path(__file__).resolve().parents[1]
        research = repo_root / "docs" / "research"
        if research.exists():
            self.assertEqual(len(list(research.glob("*.md"))), 6)
            self.assertEqual(len(list(research.glob("*.json"))), 6)
            self.assertEqual(len(list(research.glob("*.png"))), 2)
            self.assertTrue((repo_root / "LICENSE").exists())


if __name__ == "__main__":
    unittest.main()
