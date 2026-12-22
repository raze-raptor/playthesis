"""Static checks of an installed skill. No model calls or inferred activation."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from scripts.install import install


class Routing(unittest.TestCase):
    def test_installed_routes(self):
        with TemporaryDirectory() as folder:
            root = install(Path(folder))
            skill = (root / "SKILL.md").read_text(encoding="utf8")
            description = skill.split("description: ", 1)[1].splitlines()[0]
            self.assertLessEqual(len(description), 1024)
            for phrase in ("held action", "inventory", "miss beats", "tutorial times", "rewrites"):
                self.assertIn(phrase, description)
            first = skill.split("## Other routes")[0]
            self.assertIn("(guides/gameplay.md)", first)
            self.assertNotIn("proofplay.md", first)
            guide = (root / "guides/gameplay.md").read_text(encoding="utf8")
            for phrase, section in (("competing sounds", "Exercise the intersections"),
                                    ("Comparing bots", "Play and measure")):
                route = next(line for line in first.splitlines() if phrase in line)
                self.assertIn(section, route)
                self.assertIn("## " + section, guide)
            self.assertIn("(gameplay.md)", (root / "guides/proofplay.md").read_text(encoding="utf8"))
