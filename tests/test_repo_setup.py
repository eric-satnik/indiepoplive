"""Repository setup and hygiene checks for indiepoplive."""

from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent


class RepoSetupTest(unittest.TestCase):
    def test_required_factory_files_exist(self) -> None:
        required = (
            "AGENTS.md",
            ".agents/skills/do-issue/SKILL.md",
            ".github/ISSUE_TEMPLATE/bug.yml",
            ".github/ISSUE_TEMPLATE/feature.yml",
            ".github/pull_request_template.md",
            ".github/workflows/test.yml",
            ".gitignore",
            "README.md",
        )
        for rel in required:
            self.assertTrue((REPO_ROOT / rel).is_file(), f"Missing {rel}")

    def test_do_issue_skill_frontmatter(self) -> None:
        text = (REPO_ROOT / ".agents/skills/do-issue/SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("\nname: do-issue\n", text)
        self.assertIn("\ndescription:", text)

    def test_gitignore_excludes_secrets_and_tooling(self) -> None:
        lines = {
            line.strip()
            for line in (REPO_ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        }
        for entry in (".env", ".wrangler/", "node_modules/"):
            self.assertIn(entry, lines)

    def test_readme_has_no_hardcoded_home_path(self) -> None:
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("/Users/", readme)

    def test_test_workflow_runs_unittest_with_read_permissions(self) -> None:
        wf = (REPO_ROOT / ".github/workflows/test.yml").read_text(encoding="utf-8")
        self.assertIn("python -m unittest discover -s tests", wf)
        self.assertIn("contents: read", wf)


if __name__ == "__main__":
    unittest.main()
