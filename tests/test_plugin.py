"""Consistency of the plugin itself: names, links, cross-references, listings."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
SKILLS = {p.parent.name: p.read_text(encoding="utf-8") for p in (ROOT / "skills").glob("*/SKILL.md")}
PAGES = [p for p in ROOT.rglob("*.md") if ".git" not in p.relative_to(ROOT).parts[:1]]


def header(text):
    block = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    return dict(line.split(": ", 1) for line in block[1].splitlines()) if block else {}


class PluginTest(unittest.TestCase):
    def test_every_folder_is_a_skill(self):
        folders = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
        self.assertEqual(folders, set(SKILLS))

    def test_headers(self):
        for name, text in SKILLS.items():
            with self.subTest(skill=name):
                head = header(text)
                self.assertEqual(head.get("name"), name)
                if head.get("disable-model-invocation") != "true":
                    self.assertIn("Use ", head["description"])

    def test_relative_links_exist(self):
        for page in PAGES:
            for target in re.findall(r"\]\(([^)#\s]+)\)", page.read_text(encoding="utf-8")):
                if "://" not in target:
                    with self.subTest(page=page.name, link=target):
                        self.assertTrue((page.parent / target).exists())

    def test_skill_references_exist(self):
        for page in PAGES:
            text = page.read_text(encoding="utf-8")
            for target in re.findall(r"/bio-skills:([a-z-]+)", text) + re.findall(r'"bio-skills:([a-z-]+)"', text):
                with self.subTest(page=str(page.relative_to(ROOT)), skill=target):
                    self.assertIn(target, SKILLS)

    def test_manual_skills_are_not_called_by_others(self):
        manual = {n for n, t in SKILLS.items() if header(t).get("disable-model-invocation") == "true"}
        for name, text in SKILLS.items():
            with self.subTest(skill=name):
                self.assertFalse(manual & set(re.findall(r'"bio-skills:([a-z-]+)"', text)))

    def test_listed_in_readme_and_router(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertIn(f"](skills/{name}/SKILL.md)", readme)
                if name != "ask-bio":
                    self.assertIn(f"/bio-skills:{name}`", SKILLS["ask-bio"])

    def test_every_skill_states_when_it_is_done(self):
        for name, text in SKILLS.items():
            if name != "ask-bio":
                with self.subTest(skill=name):
                    self.assertIn("Done when", text)

    def test_version_is_in_changelog(self):
        version = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
        self.assertIn(f"## {version} ", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
