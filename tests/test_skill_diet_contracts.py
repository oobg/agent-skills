import json
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
SKILL = ROOT / "skills" / "skill-diet" / "SKILL.md"
README = SKILL.with_name("README.md")


class SkillDietContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = SKILL.read_text(encoding="utf-8")
        cls.text = " ".join(cls.raw.split())

    def test_meets_its_own_size_budget(self):
        # 문자 단위(len)로 센다. 바이트(wc -c)가 아니다.
        self.assertLessEqual(len(self.raw.splitlines()), 200)
        self.assertLessEqual(len(self.raw), 5000)

    def test_single_size_standard_for_all_instruction_files(self):
        self.assertEqual(self.text.count("200줄 안, 약 5,000자(문자)"), 1)
        self.assertEqual(self.text.count("5,000자"), 1)
        self.assertIn("모든 지시문", self.text)
        self.assertIn("자체 기준", self.text)
        self.assertNotIn("5,500", self.text)
        readme = " ".join(README.read_text(encoding="utf-8").split())
        self.assertIn("200줄", readme)
        self.assertIn("5,000자", readme)
        self.assertNotIn("5,500", readme)

    def test_confirms_canonical_copy_from_install_record(self):
        self.assertIn(".skill-lock.json", self.text)
        self.assertIn("diff -rq", self.text)
        self.assertIn("실제로 쓰이는 판", self.text)

    def test_checks_install_record_for_skills_or_reports_it(self):
        self.assertIn("스킬을 점검할 때는 설치 기록(skill-lock)을 꼭 확인하고, 확인하지 못하면 그렇다고 보고서에 적는다", self.text)
        self.assertIn("스킬이 아닌 지시문은 설치 기록을 보지 않고, 사용자가 준 파일과 그 프로젝트·하위 폴더만 후보로 삼는다", self.text)
        self.assertIn("사용자가 말하지 않은 사용자 수준 파일", self.text)
        self.assertIn("시도했으나 막힘", self.text)
        self.assertIn("홈 디렉터리를 훑거나", self.text)

    def test_stops_fix_and_reevaluate_loop(self):
        self.assertIn("고치고 재평가하는 것은 한 요청에 2회까지다", self.text)
        self.assertIn("재평가에서 회귀가 없으면 멈춘다", self.text)
        self.assertIn("한계로만 적고 멈춘다", self.text)
        self.assertIn("원인이 된 변경을 한 번 되돌리고, 그래도 남으면 사용자에게 묻는다", self.text)

    def test_leaves_unrelated_changes_alone(self):
        self.assertIn("무관한 staged·미커밋 변경", self.text)

    def test_counts_characters_not_bytes(self):
        self.assertIn("바이트가 아닌 문자로 센다", self.text)
        self.assertIn("len()", self.text)

    def test_masks_secrets_when_quoting_logs(self):
        self.assertIn("비밀값은 가린다", self.text)

    def test_marks_behavior_check_on_verdicts(self):
        self.assertIn("같은 과제 3개 이상", self.text)
        self.assertIn("기대 동작 시나리오를 새로 만든다", self.text)

    def test_reviews_description_and_trigger(self):
        self.assertIn("1,024자", self.text)
        self.assertIn("근접 오답", self.text)

    def test_safety_rules_once_and_enforced_by_tools(self):
        self.assertIn("안전 규칙은 한 곳에 한 번만 쓴다", self.text)
        self.assertIn("훅·deny 규칙·스크립트", self.text)

    def test_judges_moves_by_load_not_total(self):
        self.assertIn("@import", self.text)
        self.assertIn("함께 로드되므로 이사다", self.text)
        self.assertIn("조건부로 읽히면 단순화다", self.text)
        self.assertIn("과제별로 읽는 분량", self.text)
        self.assertIn("전체 합계가 아니라 착수 분량과 과제별 분량으로 판단한다", self.text)

    def test_filters_excess_emphasis_but_keeps_invariants(self):
        for word in ("MUST", "ALWAYS", "NEVER", "IMPORTANT", "CRITICAL", "철저히", "멈추지 말고"):
            self.assertIn(word, self.text)
        self.assertIn("진짜 불변식만 남기고", self.text)
        self.assertIn("평서문이나 짧은 이유로 바꾼다", self.text)

    def test_checks_contradictions_beyond_safeguards(self):
        self.assertIn("모순은 안전장치 밖에서도 찾는다", self.text)
        self.assertIn("사용자·프로젝트·하위 폴더 지시끼리", self.text)
        self.assertIn("지시문 점검 도구가 있으면 그 결과를 입력으로 쓴다", self.text)
        # 존재를 확인하지 못한 도구 이름은 쓰지 않는다.
        self.assertNotIn("prompt-audit", self.text)

    def test_says_user_not_owner(self):
        self.assertNotIn("주인", self.raw)

    def test_description_separates_builtin_simplify(self):
        description = self.raw.split("---", 2)[1]
        self.assertIn("/simplify", description)
        self.assertIn("사용하지 않는다", description)

    def test_four_verdicts_match_across_description_body_and_readme(self):
        description = self.raw.split("---", 2)[1]
        self.assertIn("지울·합칠·옮길·남길", description)
        self.assertIn("지운다, 합친다, 옮긴다, 남긴다", self.text)
        readme = " ".join(README.read_text(encoding="utf-8").split())
        self.assertIn("지울지, 합칠지, 옮길지, 남길지", readme)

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
