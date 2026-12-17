"""Knowledge Check quiz definitions: validation, scoring and rendering.

Kajabi quizzes are built by hand in the Kajabi admin. This module is the
source-of-truth checker for the quiz content in knowledge-checks.json and a
reference model of the intended quiz behaviour (scoring, retakes, feedback,
answer protection). Run the tests with:  python3 -m unittest discover quizzes
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "knowledge-checks.json"
SNAPSHOT = HERE / "source-snapshot.json"
LETTERS = "ABCD"

# The 12 Knowledge Check lessons, in course order. Each quiz must map to exactly one.
EXPECTED_LESSONS = {
    2201899253: "Knowledge Check: Understanding Money",
    2201899258: "Knowledge Check: Banking",
    2201899263: "Knowledge Check: Budgeting and Cash Flow",
    2201899268: "Knowledge Check: Savings and Goals",
    2201899287: "Knowledge Check: Understanding Credit",
    2201899293: "Knowledge Check: Credit Improvement",
    2201899300: "Knowledge Check: Housing Positioning",
    2201899306: "Knowledge Check: Financial Stability",
    2201899322: "Knowledge Check: Entrepreneurial Foundations",
    2201899327: "Knowledge Check: Starting a Business",
    2201899333: "Knowledge Check: Business Financial Management",
    2201899339: "Knowledge Check: Business Growth",
}


def load(path: Path = DATA) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_snapshot(path: Path = SNAPSHOT) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- validation
def validate(data: dict, snapshot: dict | None = None) -> list[str]:
    """Return a list of problems; an empty list means the quiz set is valid."""
    errs: list[str] = []
    s = data["settings"]
    nq, nc = s["questions_per_quiz"], s["choices_per_question"]
    if (nq, nc, s["correct_per_question"], s["passing_score_percent"]) != (3, 4, 1, 100):
        errs.append("settings must be 3 questions, 4 choices, 1 correct, 100% passing")
    quizzes = data["quizzes"]
    if len(quizzes) != 12:
        errs.append(f"expected 12 quizzes, found {len(quizzes)}")
    ids = [q["id"] for q in quizzes]
    if len(set(ids)) != len(ids):
        errs.append("duplicate quiz ids")
    lessons = [q["lesson_id"] for q in quizzes]
    if len(set(lessons)) != len(lessons):
        errs.append("two quizzes point at the same lesson (duplicate quiz)")
    if set(lessons) != set(EXPECTED_LESSONS):
        errs.append("quiz lessons do not match the 12 Knowledge Check lessons")
    total = 0
    for qz in quizzes:
        tag = qz["title"]
        if EXPECTED_LESSONS.get(qz["lesson_id"]) != qz["title"]:
            errs.append(f"{tag}: title does not match lesson {qz['lesson_id']}")
        qs = qz["questions"]
        total += len(qs)
        if len(qs) != nq:
            errs.append(f"{tag}: has {len(qs)} questions, needs {nq}")
        srcs = [q["source_index"] for q in qs]
        if len(set(srcs)) != len(srcs):
            errs.append(f"{tag}: the same source question is used twice")
        stems = [q["stem"].strip().lower() for q in qs]
        if len(set(stems)) != len(stems):
            errs.append(f"{tag}: duplicate question text")
        for i, q in enumerate(qs, 1):
            ch = q["choices"]
            if len(ch) != nc:
                errs.append(f"{tag} Q{i}: has {len(ch)} choices, needs {nc}")
            if len({c.strip().lower() for c in ch}) != len(ch):
                errs.append(f"{tag} Q{i}: duplicate choices")
            if any(not c.strip() for c in ch):
                errs.append(f"{tag} Q{i}: empty choice")
            if not (isinstance(q["correct"], int) and 0 <= q["correct"] < len(ch)):
                errs.append(f"{tag} Q{i}: correct index out of range (exactly one correct answer required)")
            if not q.get("explanation", "").strip():
                errs.append(f"{tag} Q{i}: missing explanation")
            if q["stem_status"] not in ("verbatim", "adapted"):
                errs.append(f"{tag} Q{i}: stem_status must be verbatim or adapted")
            if q["stem_status"] == "adapted" and not q.get("original_stem"):
                errs.append(f"{tag} Q{i}: adapted stem must record original_stem")
            if snapshot is not None:
                errs.extend(_check_against_source(tag, i, q, qz["lesson_id"], snapshot))
    if total != 36:
        errs.append(f"expected 36 questions in total, found {total}")
    return errs


def _norm(t: str) -> str:
    return " ".join(t.replace("’", "'").split()).strip()


def _check_against_source(tag, i, q, lesson_id, snapshot) -> list[str]:
    """Each question must come from the live lesson, with its correct answer unchanged."""
    errs = []
    src_qs = snapshot["lessons"][str(lesson_id)]["questions"]
    k = q["source_index"]
    if not 1 <= k <= len(src_qs):
        return [f"{tag} Q{i}: source_index {k} not in lesson"]
    src = src_qs[k - 1]
    original = q.get("original_stem", q["stem"])
    if _norm(original) != _norm(src["q"]):
        errs.append(f"{tag} Q{i}: question text differs from lesson question {k}")
    if q["stem_status"] == "verbatim" and _norm(q["stem"]) != _norm(src["q"]):
        errs.append(f"{tag} Q{i}: marked verbatim but stem was changed")
    if not (isinstance(q["correct"], int) and 0 <= q["correct"] < len(q["choices"])):
        return errs  # already reported by validate()
    answer = _norm(q["choices"][q["correct"]])
    expected = _norm(src["a"])
    if expected.startswith("Examples: "):
        e2 = expected[len("Examples: "):]
        expected_ok = answer.lower() in (expected.lower(), e2.lower(), (e2[:1].upper() + e2[1:]).lower())
    else:
        expected_ok = answer == expected
    if not expected_ok:
        errs.append(f"{tag} Q{i}: correct answer differs from the lesson's answer: {src['a']!r}")
    return errs


# ---------------------------------------------------------------- scoring model
@dataclass
class Attempt:
    quiz_id: str
    attempt_no: int
    answers: list[int]
    correct_count: int
    total: int
    score_percent: int
    passed: bool
    submitted_at: str
    feedback: list[dict] = field(default_factory=list)


@dataclass
class QuizSession:
    """One student's attempts at one quiz. Unlimited retakes; best result kept."""
    quiz: dict
    pass_percent: int = 100
    attempts: list[Attempt] = field(default_factory=list)

    def questions_for_student(self) -> list[dict]:
        """What a student sees before submitting: stems and choices only."""
        return student_view(self.quiz)

    def submit(self, answers: list[int], now: datetime | None = None) -> Attempt:
        qs = self.quiz["questions"]
        if len(answers) != len(qs):
            raise ValueError(f"answer all {len(qs)} questions before submitting")
        for a in answers:
            if not (isinstance(a, int) and 0 <= a < 4):
                raise ValueError("each answer must be one of A–D")
        right = sum(1 for q, a in zip(qs, answers) if a == q["correct"])
        pct = round(100 * right / len(qs))
        when = (now or datetime.now(timezone.utc)).isoformat()
        att = Attempt(self.quiz["id"], len(self.attempts) + 1, list(answers), right, len(qs),
                      pct, pct >= self.pass_percent, when, feedback(self.quiz, answers))
        self.attempts.append(att)
        return att

    @property
    def completed(self) -> bool:
        return any(a.passed for a in self.attempts)

    @property
    def completed_at(self) -> str | None:
        for a in self.attempts:
            if a.passed:
                return a.submitted_at
        return None

    @property
    def best_score(self) -> int | None:
        return max((a.score_percent for a in self.attempts), default=None)


def feedback(quiz: dict, answers: list[int]) -> list[dict]:
    """Post-submission feedback: right/wrong, the correct answer and the explanation."""
    out = []
    for q, a in zip(quiz["questions"], answers):
        out.append({
            "question": q["stem"],
            "your_answer": f"{LETTERS[a]}) {q['choices'][a]}",
            "correct": a == q["correct"],
            "correct_answer": f"{LETTERS[q['correct']]}) {q['choices'][q['correct']]}",
            "explanation": q["explanation"],
        })
    return out


def student_view(quiz: dict) -> list[dict]:
    """Questions as shown before submission. Never includes answers or explanations."""
    return [{"question": q["stem"], "choices": [f"{LETTERS[j]}) {c}" for j, c in enumerate(q["choices"])]}
            for q in quiz["questions"]]


# ---------------------------------------------------------------- rendering
def render_setup_markdown(data: dict) -> str:
    """Admin setup sheet with answer key, for building the quizzes in Kajabi."""
    s = data["settings"]
    L = ["# Knowledge Check quizzes: Kajabi setup sheet (3 questions each)", "",
         "> **Generated from `quizzes/knowledge-checks.json`.** Change the JSON, then run "
         "`python3 quizzes/build.py`; don't edit this file by hand.",
         "> **Admin only:** this sheet contains the answer key. Don't share it with students.", "",
         f"**12 quizzes · 36 questions · {s['choices_per_question']} choices each · 1 correct answer · "
         f"passing score {s['passing_score_percent']}% ({s['passing_rule']}) · retakes {s['retakes']}.**", "",
         "## How to add each quiz (approved 2026-12-17)", "",
         "Kajabi's current course builder adds a quiz as its own item in the course outline (the old "
         "lesson-level Assessment option isn't on this account). The owner approved adding the 12 quizzes "
         "as new items, one directly after each Knowledge Check lesson. The course goes from 93 to 105 items. "
         "No existing lesson is edited, moved or deleted.", "",
         "1. Products → Courses → **The Legacy Blueprint**.",
         "2. Open the step, then the module named under each quiz below.",
         "3. Click **Add content → Quiz** for that module. Title it **Quiz: <topic>** (for example, *Quiz: Understanding Money*).",
         "4. If the new quiz isn't directly after the module's Knowledge Check lesson, drag it there.",
         "5. Add the 3 questions as **Multiple choice**. Enter the choices A–D in order and mark the ✅ one as correct.",
         "6. Apply the settings below, then **publish** the quiz so in-house students can see it.", "",
         "## Settings for every quiz", "",
         "| Requirement | Kajabi setting | Value |", "|---|---|---|",
         "| Passing score 100% | **Passing grade** | On, **100%** |",
         "| Allow retakes | Retake option, if shown | Allow, with no limit |",
         "| Show feedback after submission | **Hide answers on results page** (if shown) | **Off**, so students see the correct answer after submitting |",
         "| Explanations | Per-question explanation or feedback field, if shown | Paste the *Explanation* text below |",
         "| Answers hidden before submission | Kajabi shows no answers before submit | No action needed. The on-page Answers lists were removed from all 12 lessons on 2026-12-17 (originals in `quizzes/lesson-body-backup-2026-12-17.json`) |",
         "| Don't block students | **Require passing grade to unlock next module** | **Off**, unless you approve it separately |",
         "", "Enter the choices in the order shown (A–D). The position of the correct answer already varies.", ""]
    for qz in data["quizzes"]:
        topic = qz['title'].split(": ", 1)[1]
        L += [f"## Quiz: {topic}", "",
              f"*Add to {qz['module']}, directly after the lesson **{qz['title']}** "
              f"(lesson ID {qz['lesson_id']})*", ""]
        for i, q in enumerate(qz["questions"], 1):
            tag = "" if q["stem_status"] == "verbatim" else f"  *(wording adapted for multiple choice; original: \"{q['original_stem']}\")*"
            L.append(f"**Q{i}. {q['stem']}**{tag}")
            L.append("")
            for j, c in enumerate(q["choices"]):
                mark = "  ✅ **correct**" if j == q["correct"] else ""
                L.append(f"- {LETTERS[j]}) {c}{mark}")
            L += ["", f"*Explanation:* {q['explanation']}", ""]
        dropped = "; ".join(f"original Q{d['source_index']}: {d['reason']}" for d in qz["dropped"])
        L += [f"<sub>Not used: {dropped}</sub>", ""]
    return "\n".join(L)
