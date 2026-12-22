# Blended Learning Journey: Phase 1 Technical Mapping and Implementation Plan

Date: 2026-12-18. Scope: Phase 1 (Repository Review and Technical Mapping). **Nothing live in Kajabi was changed.**
Companion files: `docs/blended-learning-current-state-assessment.md`, `program/roadmap.json`, `program/build_roadmap.py`, `program/test_roadmap.py`.

Status labels used below: **Completed & tested**, **Implemented, not fully tested**, **Recommended, not implemented**, **Blocked**, **Awaiting authorization**.

---

## 1. Current architecture summary — Completed & tested (verified by inspection)

- There is **no custom Legacy Work application**. No app code, database, authentication, routing, roles or dashboard exist in `tmicks/1st-repo` or `tmicks/LOZTI-LMS` (that repo only holds PDFs and logos).
- The whole student platform is the **Kajabi site "LegacyWork"** (site 2148887009). Kajabi already provides student login, the course player, lesson completion, quizzes and contacts/tags.
- This repo holds supporting source files: quiz definitions with a validator (`quizzes/`), documentation (`docs/`), and now the program roadmap data (`program/`).

## 2. Existing features reused — Completed & tested (verified by reading the live course)

| Existing feature | Reused for |
|---|---|
| The Legacy Blueprint course (92 lessons + Program & Support lesson = 93 lessons) | Every digital lesson in the roadmap is an existing lesson ID. None were changed. |
| START HERE (6 lessons) | Week 0 orientation |
| THINK / ESTABLISH / BUILD modules and step checkpoints | Weeks 1–20 |
| 12 Knowledge Checks + 12 Kajabi quiz items | Knowledge-check activities, at lesson numbers 11, 16, 21, 26, 35, 41, 48, 54, 61, 66, 72, 78 (matches section 11) |
| Optional clean-energy module (lessons 81–89) | Weeks 21–22, EEP → EEC (rename awaiting authorization; see item 9) |
| COMPLETE module (lessons 90–93) | Weeks 23–24, with OWN as a philosophy, not a step |
| Staff-review tags (LW Review: Requested, step-complete tags, LW Status) | The basis of staff verification |
| Portfolio lesson and action-plan lessons | Portfolio references (no student uploads) |

## 3. Files created or modified — Completed & tested

- `program/build_roadmap.py` (new): the 24-week mapping, written as code so it can be re-checked.
- `program/roadmap.json` (new, generated): 6 steps, weeks 0–24, 138 activities.
- `program/test_roadmap.py` (new): 11 tests. All pass.
- `docs/blended-learning-phase1-plan.md` (this file, new).
- No existing file was changed. The 17 quiz tests still pass.

## 4. Database changes — Recommended, not implemented

There is no database. `roadmap.json` follows the section 12 entities (steps, weeks, activities, delivery types, lesson links, statuses). It can be used as seed data if a database is built (Option B). Progress, goals, reflections, sessions, attendance and verification records have no storage yet.

## 5. New features — status

| Feature | Status |
|---|---|
| 24-week roadmap data, mapped to real lesson IDs | Completed & tested (repo only) |
| Delivery type, required/optional, self-paced/scheduled and verification flags per activity | Completed & tested (repo only) |
| List of new content needed (45 activities, incl. week 5 and week 17, which have no existing lessons) | Completed & tested (repo only) |
| Roadmap page or weekly pages in Kajabi | Awaiting authorization |
| New supplemental lessons in Kajabi | Awaiting authorization (content to be written and approved first) |
| Student dashboard with %, current week, outstanding activities, goals | Blocked in Kajabi; needs Option B |
| Student self-check-off with dates, Awaiting Verification status | Blocked in Kajabi; needs Option B |

## 6. Student workflow (proposed)

1. Student logs in to Kajabi and opens the roadmap (week list, suggested not required).
2. Digital lessons and quizzes are done in Kajabi. Kajabi records completion; opening a lesson is not completion.
3. In-person (Finance Team) and virtual (Legacy Work Connect) sessions are listed with date, place or link, and how to register.
4. Real-world assignments: the student brings proof to staff. **Staff** record the check (no student uploads).
5. At each step checkpoint, staff review and mark the step verified.

## 7. Kajabi integration status — Implemented, not fully tested

- Verified: lesson IDs, quiz item IDs and contact tags can be read with the current connector.
- **Not verified**: reading a student's lesson completion or quiz scores through the API. The contact activity feed does not show quiz attempts. Until this is verified, a separate app cannot show Kajabi progress automatically.

## 8. Finance Team and Legacy Work Connect status — Recommended, not implemented

- The roadmap has placeholders for THINK, ESTABLISH and BUILD checkpoint sessions (weeks 6, 12, 20), marked scheduled with dates to be announced.
- No session dates, locations or registration steps have been provided yet. Attendance can be tracked by staff with tags (for example `LW Attended: <session>`), kept separate from completion tags. Not created.
- No instructor accounts, dashboards or permissions were added.

## 9. EEP → EEC pathway status — Awaiting authorization

- The roadmap data uses **EEP → EEC** (week 21 EEP, week 22 EEC) and marks the pathway optional.
- The live Kajabi module is titled "OPTIONAL SPECIALIZATION — EEC → EEP: …", lesson 89 (2201899357) is titled "Your EEC → EEP Business Development Roadmap", and lesson 3 "How The Legacy Blueprint Works" (2201899236) lists "Optional — EEC → EEP". These conflict with section 5. Renaming them changes live titles and needs your approval.
- Week split note: lessons 84 (Contractor Development) and 86–89 were placed in the EEC week. Please confirm this matches how the programs work.

## 10. Testing — Completed & tested (repo only)

- `python3 -m unittest discover -s program`: 11 passed. Checks that every existing lesson (1–93) is used exactly once, that weeks are in order under the correct steps, that knowledge checks match the quiz IDs, that EEP → EEC is optional and in that order, that OWN is not a step, and that the data makes no outcome promises.
- `python3 -m unittest discover -s quizzes`: 17 passed.
- No live tests were run in this phase.

## 11. Outstanding issues

1. **Architecture decision (A, B or C)** is needed before Phases 2–6.
2. ~~**Explanations conflict**~~ **Resolved 2026-12-22:** the owner confirmed explanations stay skipped. This is an approved exception to section 11 ("Explanation after submission"). The 12 quizzes are unchanged, students see their score and can retake each quiz, and the explanations stay in `quizzes/knowledge-checks.json` in case they're wanted later.
3. ~~**Quiz score check:**~~ **Resolved 2026-12-22 (B, C, A now shows 67%, not passed).** Demo Student's first attempt (B, C, A) showed 0%, where 67% was expected. Recheck recommended.
4. Kajabi API access to student progress is not verified.
5. 45 new activities need content written and approved.
6. Session dates and locations are needed from the Finance Team and Legacy Work Connect.

## 12. Recommended next steps

- **Option A (all in Kajabi, recommended for now):** publish a roadmap lesson in START HERE, add delivery labels to lesson titles or descriptions, add the new supplemental lessons as drafts for review, and use staff tags for attendance and verification. Fast, no new system; limits: no automatic weekly % or student-visible statuses.
- **Option B (separate web app):** a small app with student login, the dashboard, checklist and staff verification, seeded from `roadmap.json`. It needs hosting, a database, a privacy review and a way to read Kajabi completion.
- **Option C:** A now, B later. `roadmap.json` is built to serve both.

## Decision log

- 2026-12-18: Owner chose **Option C** (Option A in Kajabi now, Option B app later). Phase 2 prep started: `program/render_roadmap_lesson.py` builds the student roadmap lesson (`program/kajabi/roadmap-lesson.html`) from `roadmap.json`, and `docs/staff-progress-tracking-plan.md` proposes staff tags. Neither is live yet; both are awaiting authorization.
- 2026-12-18: Owner approved three changes, and all three were made and checked. See `docs/kajabi-change-report-2026-12-18.md`. (1) "Your 24-Week Roadmap" was added as an unpublished draft. (2) 5 staff tags were created and assigned to no one. (3) "EEC → EEP" was changed to "EEP → EEC" in the module title, lesson 89's title and lesson 3.
- 2026-12-22: "Your 24-Week Roadmap" (2202889294) was **published** with owner authorization after two review rounds. See `docs/roadmap-lesson-revision-1-report.md`.
- 2026-12-22: Owner confirmed **quiz explanations stay skipped** (approved exception to section 11). No quiz was changed.
- 2026-12-22: Quiz score recheck passed: 67%, not passed, same answer order, retake offered. No quiz was changed.
