import json
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
SKILL = ROOT / "skills" / "skill-diet" / "SKILL.md"


class SkillDietContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = SKILL.read_text(encoding="utf-8")
        cls.text = " ".join(cls.raw.split())

    def test_meets_its_own_size_budget(self):
        self.assertLessEqual(len(self.raw.splitlines()), 200)
        self.assertLessEqual(len(self.raw), 5500)

    def test_description_separates_builtin_simplify(self):
        description = self.raw.split("---", 2)[1]
        self.assertIn("/simplify", description)
        self.assertIn("사용하지 않는다", description)

    def test_report_only_by_default_and_fixed_closing_line(self):
        self.assertIn("기본은 보고서만 낸다", self.text)
        self.assertIn("아니면 그냥 제가 다 고칠까요?", self.text)

    def test_safeguards_kept_regardless_of_frequency(self):
        self.assertIn("안전장치는 빈도와 상관없이 남긴다", self.text)

    def test_registered_in_lifecycle(self):
        config = json.loads((ROOT / "lifecycle.json").read_text(encoding="utf-8"))
        self.assertIn("skill-diet", config["skills"])


if __name__ == "__main__":
    unittest.main()
