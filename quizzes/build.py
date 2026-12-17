"""Validate the quiz data and regenerate docs/knowledge-check-quiz-setup.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quizlib  # noqa: E402

data = quizlib.load()
errs = quizlib.validate(data, quizlib.load_snapshot())
if errs:
    print("Quiz data has problems:\n- " + "\n- ".join(errs))
    sys.exit(1)
out = Path(__file__).resolve().parent.parent / "docs" / "knowledge-check-quiz-setup.md"
out.write_text(quizlib.render_setup_markdown(data) + "\n", encoding="utf-8")
n = sum(len(q["questions"]) for q in data["quizzes"])
print(f"OK: {len(data['quizzes'])} quizzes, {n} questions. Wrote {out}")
