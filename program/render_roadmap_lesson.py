"""Renders the student-facing roadmap lesson (Kajabi lesson HTML) from roadmap.json.

Output: program/kajabi/roadmap-lesson.html (lesson body, same h2/h3/p/ul style as
existing lessons) and program/kajabi/PREVIEW-roadmap-lesson.html (a browser preview).

Only activities that already exist in Kajabi, plus scheduled checkpoints, are listed.
Activities still marked new_content_needed are not shown, except as "Coming soon" topics
for weeks that have no existing lessons yet.

Run:  python3 program/render_roadmap_lesson.py
"""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "kajabi"

LABEL = {
    "digital_lesson": "Lesson",
    "knowledge_check": "Knowledge Check + quiz",
    "reading_resource": "Lesson",
    "reflection_goal_setting": "Reflection &amp; goal setting",
    "scheduled_virtual_session": "Live check-in (Legacy Work Connect)",
    "in_person_finance_team": "In-person workshop (The Finance Team)",
}
STEP_HEAD = {
    "start": "Before you begin",
    "think": "STEP 1 — THINK (Weeks 1–6)",
    "establish": "STEP 2 — ESTABLISH (Weeks 7–12)",
    "build": "STEP 3 — BUILD (Weeks 13–20)",
    "eep_eec": "OPTIONAL — EEP → EEC (Weeks 21–22)",
    "complete": "COMPLETE YOUR LEGACY BLUEPRINT (Weeks 23–24)",
}


def e(s):
    return html.escape(s, quote=False)


def item(a):
    if a["delivery_type"] in ("scheduled_virtual_session", "in_person_finance_team"):
        return f"<li><strong>{LABEL[a['delivery_type']]}:</strong> {e(a['title'])} — date to be announced</li>"
    label = LABEL.get(a["delivery_type"], "Lesson")
    extra = " <em>(reviewed by staff)</em>" if a["verification_required"] else ""
    if a.get("kajabi_lesson_id") == 2202889294:
        extra = " <em>(this lesson)</em>"
    return f"<li><strong>{label}:</strong> {e(a['title'])}{extra}</li>"


def render(data):
    acts = {a["id"]: a for a in data["activities"]}
    out = [
        "<h2>Your 24-Week Roadmap</h2>",
        "<h3>What you&#39;ll learn</h3>",
        "<p>This roadmap shows a <strong>suggested</strong> week-by-week path through The Legacy Blueprint. "
        "It is a guide, not a deadline. You can move faster or slower, and you can come back to any lesson.</p>",
        "<p>Your learning happens in three places:</p>",
        "<ul>",
        "<li><strong>Here in the course:</strong> lessons, knowledge checks and action plans.</li>",
        "<li><strong>Legacy Work Connect:</strong> live virtual sessions and check-ins.</li>",
        "<li><strong>The Finance Team:</strong> in-person workshops. Not every workshop is required.</li>",
        "</ul>",
        "<p>Session dates, locations and how to register will be shared by the Legacy Work team.</p>",
        "<h3>Why it matters</h3>",
        "<p>A clear weekly plan helps you keep steady progress and know what to bring to each check-in.</p>",
    ]
    current = None
    for w in data["weeks"]:
        if w["step"] != current:
            current = w["step"]
            out.append(f"<h3>{STEP_HEAD[current]}</h3>")
        shown = [acts[i] for i in w["activity_ids"]
                 if acts[i]["content_status"] == "existing"
                 or acts[i]["delivery_type"] in ("scheduled_virtual_session", "in_person_finance_team")]
        coming = [acts[i]["title"] for i in w["activity_ids"]
                  if acts[i]["content_status"] != "existing" and acts[i]["delivery_type"] == "digital_lesson"]
        head = "Before Week 1" if w["week"] == 0 else f"Week {w['week']}"
        out.append(f"<p><strong>{head} — {e(w['title'])}</strong><br>{e(w['focus'])}</p>")
        lines = [item(a) for a in shown]
        lines += [f"<li><strong>{e(n['label'])}:</strong> {e(n['text'])}</li>" for n in w.get("roadmap_notes", [])]
        if not any(a["content_status"] == "existing" for a in shown) and coming:
            lines.append("<li>No course lessons are assigned this week.</li>")
            lines.append("<li><strong>Supplemental topics (not yet in the course):</strong> " + e("; ".join(coming))
                         + ". These may be provided separately, for example at a Finance Team workshop or a "
                         "Legacy Work Connect session. The Legacy Work team will tell you if and when they "
                         "are available. These supplemental topics are not required to complete your Legacy "
                         "Blueprint. Continue to the next week's assigned lessons at your own pace.</li>")
        out.append("<ul>\n" + "\n".join(lines) + "\n</ul>")
    out += [
        "<p><strong>OWN</strong> is not a separate step. It is the long-term destination: owning your financial "
        "decisions, your credit profile, your housing path and, if you choose, your business.</p>",
        "<h3>Activity</h3>",
        "<p>Read through the roadmap and mark on your calendar which week you plan to start each step.</p>",
        "<h3>Your action</h3>",
        "<p>Mark each lesson complete in the course when you finish it. Real-world tasks and action plans "
        "marked <em>(reviewed by staff)</em> are checked with the Legacy Work team. Do not upload documents here.</p>",
        "<h3>Deliverable</h3>",
        "<p>✅ <strong>My Roadmap Start Dates</strong> — write the week you plan to begin THINK, ESTABLISH and "
        "BUILD on your <strong>Program Schedule</strong>, in the <strong>Start Here</strong> section of your "
        "Legacy Blueprint Portfolio (your binder or digital folder). Your portfolio stays with you; nothing is "
        "uploaded to the course.</p>",
    ]
    return "\n\n".join(out) + "\n"


def main():
    data = json.loads((HERE / "roadmap.json").read_text(encoding="utf-8"))
    body = render(data)
    OUT.mkdir(exist_ok=True)
    (OUT / "roadmap-lesson.html").write_text(body, encoding="utf-8")
    preview = ("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
               "<meta name='viewport' content='width=device-width,initial-scale=1'>"
               "<title>Roadmap lesson preview</title><style>body{font-family:system-ui,sans-serif;"
               "max-width:760px;margin:0 auto;padding:16px;line-height:1.55;background:#fff;color:#1a1a1a}"
               "h2{margin-top:0}h3{margin-top:1.8em}</style></head><body>\n" + body + "</body></html>\n")
    (OUT / "PREVIEW-roadmap-lesson.html").write_text(preview, encoding="utf-8")
    print(f"wrote {len(body.split())} words")


if __name__ == "__main__":
    main()
