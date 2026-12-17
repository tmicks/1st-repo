import copy
import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quizlib  # noqa: E402

DATA = quizlib.load()
SNAP = quizlib.load_snapshot()


class Structure(unittest.TestCase):
    def test_valid_against_live_lessons(self):
        self.assertEqual(quizlib.validate(DATA, SNAP), [])

    def test_exactly_12_quizzes_36_questions(self):
        self.assertEqual(len(DATA["quizzes"]), 12)
        self.assertEqual(sum(len(q["questions"]) for q in DATA["quizzes"]), 36)

    def test_each_quiz_3_questions_4_choices_1_correct(self):
        for qz in DATA["quizzes"]:
            self.assertEqual(len(qz["questions"]), 3, qz["title"])
            for q in qz["questions"]:
                self.assertEqual(len(q["choices"]), 4)
                self.assertIsInstance(q["correct"], int)
                self.assertIn(q["correct"], range(4))

    def test_steps_and_order(self):
        steps = [q["step"] for q in DATA["quizzes"]]
        self.assertEqual(steps, ["THINK"] * 4 + ["ESTABLISH"] * 4 + ["BUILD"] * 4)

    def test_lesson_association_one_to_one(self):
        lessons = [q["lesson_id"] for q in DATA["quizzes"]]
        self.assertEqual(sorted(lessons), sorted(quizlib.EXPECTED_LESSONS))
        for q in DATA["quizzes"]:
            self.assertEqual(quizlib.EXPECTED_LESSONS[q["lesson_id"]], q["title"])

    def test_each_quiz_drops_the_right_number(self):
        for qz in DATA["quizzes"]:
            src = len(SNAP["lessons"][str(qz["lesson_id"])]["questions"])
            used = {q["source_index"] for q in qz["questions"]}
            dropped = {d["source_index"] for d in qz["dropped"]}
            self.assertEqual(used | dropped, set(range(1, src + 1)), qz["title"])
            self.assertFalse(used & dropped, qz["title"])

    def test_validator_catches_problems(self):
        bad = copy.deepcopy(DATA)
        bad["quizzes"][0]["questions"].append(copy.deepcopy(bad["quizzes"][0]["questions"][0]))
        bad["quizzes"][1]["questions"][0]["choices"].pop()
        bad["quizzes"][2]["questions"][0]["correct"] = 7
        bad["quizzes"][3]["lesson_id"] = bad["quizzes"][4]["lesson_id"]
        bad["quizzes"][5]["questions"][0]["choices"][2] = "Something else"  # correct answer altered
        errs = " | ".join(quizlib.validate(bad, SNAP))
        for needle in ("has 4 questions", "has 3 choices", "out of range", "same lesson",
                       "differs from the lesson's answer", "expected 36"):
            self.assertIn(needle, errs)


class Scoring(unittest.TestCase):
    def setUp(self):
        self.quiz = DATA["quizzes"][0]
        self.key = [q["correct"] for q in self.quiz["questions"]]
        self.wrong = [(c + 1) % 4 for c in self.key]

    def test_3_of_3_passes(self):
        a = quizlib.QuizSession(self.quiz).submit(self.key)
        self.assertEqual((a.correct_count, a.score_percent, a.passed), (3, 100, True))

    def test_2_of_3_fails(self):
        ans = self.key[:2] + [self.wrong[2]]
        a = quizlib.QuizSession(self.quiz).submit(ans)
        self.assertEqual((a.correct_count, a.score_percent, a.passed), (2, 67, False))

    def test_0_of_3_fails(self):
        a = quizlib.QuizSession(self.quiz).submit(self.wrong)
        self.assertEqual((a.score_percent, a.passed), (0, False))

    def test_every_quiz_passes_only_with_full_key(self):
        for qz in DATA["quizzes"]:
            key = [q["correct"] for q in qz["questions"]]
            self.assertTrue(quizlib.QuizSession(qz).submit(key).passed)
            for i in range(3):
                ans = list(key); ans[i] = (ans[i] + 1) % 4
                self.assertFalse(quizlib.QuizSession(qz).submit(ans).passed, qz["title"])

    def test_incomplete_or_invalid_submission_rejected(self):
        s = quizlib.QuizSession(self.quiz)
        with self.assertRaises(ValueError):
            s.submit(self.key[:2])
        with self.assertRaises(ValueError):
            s.submit([0, 1, 4])
        self.assertEqual(s.attempts, [])


class RetakesAndRecords(unittest.TestCase):
    def test_retake_after_fail_then_pass_records_everything(self):
        qz = DATA["quizzes"][4]
        key = [q["correct"] for q in qz["questions"]]
        s = quizlib.QuizSession(qz)
        t1 = datetime(2027, 1, 5, 15, 0, tzinfo=timezone.utc)
        t2 = datetime(2027, 1, 5, 15, 10, tzinfo=timezone.utc)
        first = s.submit([(c + 1) % 4 for c in key], now=t1)
        self.assertFalse(first.passed)
        self.assertFalse(s.completed)
        self.assertIsNone(s.completed_at)
        second = s.submit(key, now=t2)
        self.assertTrue(second.passed)
        self.assertEqual([a.attempt_no for a in s.attempts], [1, 2])
        self.assertTrue(s.completed)
        self.assertEqual(s.completed_at, t2.isoformat())
        self.assertEqual(s.best_score, 100)

    def test_retake_allowed_after_pass(self):
        qz = DATA["quizzes"][0]
        key = [q["correct"] for q in qz["questions"]]
        s = quizlib.QuizSession(qz)
        s.submit(key); s.submit(key)
        self.assertEqual(len(s.attempts), 2)


class FeedbackAndAnswerProtection(unittest.TestCase):
    def test_student_view_has_no_answers(self):
        for qz in DATA["quizzes"]:
            view = quizlib.student_view(qz)
            blob = json.dumps(view, ensure_ascii=False)
            self.assertNotIn('"correct"', blob)
            self.assertNotIn("correct_answer", blob)
            self.assertNotIn("✅", blob)
            for q in qz["questions"]:
                self.assertNotIn(q["explanation"], blob)
            for v in view:
                self.assertEqual(set(v), {"question", "choices"})
                self.assertEqual(len(v["choices"]), 4)

    def test_feedback_only_after_submission_and_complete(self):
        qz = DATA["quizzes"][7]
        s = quizlib.QuizSession(qz)
        self.assertEqual(s.attempts, [])
        before = json.dumps(s.questions_for_student(), ensure_ascii=False)
        self.assertNotIn("explanation", before)
        att = s.submit([0, 0, 0])
        self.assertEqual(len(att.feedback), 3)
        for f, q in zip(att.feedback, qz["questions"]):
            self.assertEqual(f["explanation"], q["explanation"])
            self.assertIn(q["choices"][q["correct"]], f["correct_answer"])
            self.assertEqual(f["correct"], f["your_answer"] == f["correct_answer"])

    def test_setup_sheet_matches_data(self):
        md = quizlib.render_setup_markdown(DATA)
        self.assertEqual(md.count("✅ **correct**"), 36)
        self.assertEqual(md.count("*Explanation:*"), 36)
        for qz in DATA["quizzes"]:
            self.assertIn(f"## Quiz: {qz['title'].split(': ', 1)[1]}", md)


if __name__ == "__main__":
    unittest.main()
