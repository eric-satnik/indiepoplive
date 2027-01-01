"""Static site and Cloudflare Workers configuration checks for indiepoplive."""

import json
from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = REPO_ROOT / "public"


class SiteTest(unittest.TestCase):
    def test_wrangler_config_is_valid_static_assets(self) -> None:
        config_path = REPO_ROOT / "wrangler.jsonc"
        self.assertTrue(config_path.is_file(), "Missing wrangler.jsonc")
        data = json.loads(config_path.read_text(encoding="utf-8"))
        self.assertEqual(data.get("name"), "indiepoplive")
        self.assertTrue(data.get("compatibility_date"))
        assets = data.get("assets", {})
        self.assertEqual(assets.get("directory"), "./public")
        self.assertEqual(assets.get("not_found_handling"), "404-page")

    def test_public_assets_exist_and_are_non_empty(self) -> None:
        for name in ("index.html", "404.html", "styles.css"):
            path = PUBLIC_DIR / name
            self.assertTrue(path.is_file(), f"Missing public/{name}")
            self.assertGreater(path.stat().st_size, 0, f"Empty public/{name}")

    def test_html_pages_have_required_structure(self) -> None:
        for name in ("index.html", "404.html"):
            html = (PUBLIC_DIR / name).read_text(encoding="utf-8")
            self.assertTrue(html.lower().startswith("<!doctype html>"), f"{name} missing doctype")
            self.assertIn('<html lang="en">', html, f"{name} missing lang=en")
            for snippet in (
                "<title>",
                'name="viewport"',
                'name="description"',
                'href="/styles.css"',
                "<header",
                "<main",
                "<footer",
            ):
                self.assertIn(snippet, html, f"{name} missing {snippet}")
            h1_count = len(re.findall(r"<h1\b", html, flags=re.IGNORECASE))
            self.assertEqual(h1_count, 1, f"{name} should have exactly one <h1>")

    def test_index_contains_indiepoplive_archive_copy(self) -> None:
        html = (PUBLIC_DIR / "index.html").read_text(encoding="utf-8")
        for expected in (
            "IndiePopLive",
            "1995",
            "2000",
            "Up Records",
            "K Records",
            "https://github.com/eric-satnik/indiepoplive",
            "https://ericsatnik.com",
        ):
            self.assertIn(expected, html)

    def test_public_files_have_no_hardcoded_home_paths(self) -> None:
        for path in PUBLIC_DIR.iterdir():
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("/Users/", text, f"Found /Users/ in {path.name}")


if __name__ == "__main__":
    unittest.main()
