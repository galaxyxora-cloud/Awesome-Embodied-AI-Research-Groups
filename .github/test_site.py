"""Offline checks for the Markdown-to-Pages build."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from maintain_groups import REGIONS, REPOSITORY, read_groups
from maintain_papers import TOPICS, build_site, read_feed


TEAM = (
    '| <a id="lab"></a>Test Lab<br><sub>实验室</sub> | VLA · data<br><sub>VLA · 数据</sub> | '
    '[Work](embodiments/arms.md#act)<br><sub>[合作](embodiments/arms.md#act)</sub> | '
    '[Lab](https://example.org/)<br><sub>[主页](https://example.org/)</sub> |'
)
ACADEMIC = "### Europe\n" + TEAM


class GroupIndexTests(unittest.TestCase):
    def test_aliases_and_bilingual_links(self):
        shortcuts = "## Browse by Research Track\n| VLA | [Alias](#lab) · [简称](#lab) |\n"
        group, = read_groups(shortcuts + ACADEMIC)
        self.assertEqual(group["aliases"], ["Alias", "简称"])
        self.assertEqual(group["title_zh"], "实验室")
        self.assertEqual(group["regions"], ["europe"])
        self.assertEqual(group["topics"], ["vla", "arms", "data"])
        self.assertEqual(group["work"], [{"en": "Work", "zh": "合作", "url": REPOSITORY + "embodiments/arms.md#act"}])
        self.assertEqual(group["sites"], [{"en": "Lab", "zh": "主页", "url": "https://example.org/"}])

    def test_industry_can_span_regions(self):
        row = TEAM.replace("| VLA", "| Norway / United States<br><sub>挪威 / 美国</sub> | VLA")
        group, = read_groups("## Industry and Open Research\n" + row)
        self.assertEqual(group["kind"], "industry")
        self.assertEqual(group["regions"], ["europe", "north-america"])
        self.assertEqual(group["region_zh"], "挪威 / 美国")

    def test_invalid_rows_report_source(self):
        for content in (
            ACADEMIC + "\n" + TEAM,
            ACADEMIC.replace('<a id="lab"></a>', ""),
            ACADEMIC.replace("https://", "http://"),
            ACADEMIC.replace("https://example.org/", "https://other.example.org/", 1),
            ACADEMIC.replace("| VLA", "| extra | VLA"),
            "## Browse by Research Track\n| VLA | [Missing](#missing) |\n" + ACADEMIC,
        ):
            with self.subTest(content=content), self.assertRaisesRegex(ValueError, "groups.md"):
                read_groups(content)

    def test_generated_index(self):
        feed = read_feed()
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            build_site(root, feed)
            data = json.loads((root / "papers.json").read_text(encoding="utf-8"))
            page = (root / "index.html").read_text(encoding="utf-8")
            for asset in ("app.js", "styles.css", "papers.json", "robotics-hero.webp"):
                self.assertTrue((root / asset).is_file())
                self.assertIn("./" + asset, page)
            self.assertNotIn("<!-- PREPRINT SEARCH LINKS -->", page)
            self.assertIn("https://arxiv.org/search/", page)
            self.assertEqual(data["pending"], feed["pending"])
            self.assertTrue(data["papers"])
            self.assertEqual(data["groups"], read_groups())
            for group in data["groups"]:
                self.assertTrue(group["regions"] and set(group["regions"]) <= REGIONS.keys())
                self.assertTrue(group["topics"] and set(group["topics"]) <= TOPICS.keys())
                for link in group["sites"] + group["work"]:
                    self.assertTrue(link["url"].startswith("https://"))


if __name__ == "__main__":
    unittest.main()
