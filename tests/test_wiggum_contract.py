import unittest
from pathlib import Path

R = Path(__file__).parents[1]


class T(unittest.TestCase):
    def test_skill(self):
        t = (R / "skills/wiggum/SKILL.md").read_text()
        self.assertIn("sole root", t)
        self.assertIn("they are not caps", t)
        self.assertIn("do not review after every fix", t)
        self.assertNotIn("two total repair rounds", t)

    def test_command(self):
        t = (R / "commands/wiggum.md").read_text()
        self.assertIn("Do not run this command from another skill", t)
        self.assertNotIn("repair rounds", t)


if __name__ == "__main__":
    unittest.main()
