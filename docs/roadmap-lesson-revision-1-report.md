# Roadmap Lesson — Revision 1 Change Report (2026-12-18)

Kajabi location: The Legacy Blueprint → START HERE → **Your 24-Week Roadmap** (lesson 2202889294).
Status: **Draft, not published.** Same position, right after "How The Legacy Blueprint Works".

Backup of the draft before this revision: `program/kajabi/backups/roadmap-lesson-draft-before-rev1-2026-12-18.html` (it matched the repository copy exactly before editing).

## Corrections made (only the draft lesson's text was edited)

| # | Request | What changed in the draft |
|---|---|---|
| 1 | Weeks 5 and 17 | "Coming soon" now reads "**Supplemental topics (not yet in the course)**", followed by "No course lessons are assigned this week" and a note that these topics may be provided separately (Finance Team workshop or Legacy Work Connect session) "if and when" available. Nothing suggests there is a lesson to open. |
| 2 | Week 15 | I reviewed the existing *Business Planning* lesson (2201899337). The week now lists what that lesson already asks for: the Business Plan (Lean Format) template, the Business Plan deliverable, and bringing it to the BUILD step review. A tip notes that the template's marketing and sales section is covered in Week 19. No new lesson was added. |
| 3 | Week 18 | I reviewed *Capital and Funding Pathways* (2201899338) and *Business Credit Education* (2201899328). Week 18 still lists only Capital and Funding Pathways, with its own activity (two funding sources and what each asks for; contact SBDC or SCORE) and its deliverable (Funding Pathways Worksheet). It adds a "Builds on" line pointing to Business Credit Education and the Business Credit Action Plan in Week 16. No new curriculum. |
| 4 | Knowledge checks | Checked against the live course. The table is below. |
| 5 | Orientation | "Your 24-Week Roadmap *(this lesson)*" is now listed right after "How The Legacy Blueprint Works". |
| 6 | Start dates | The deliverable now says to write the start weeks on your **Program Schedule**, in the **Start Here** section of the Legacy Blueprint Portfolio (binder or digital folder). It also says the portfolio stays with the student and nothing is uploaded. This matches the portfolio sections in *Your Legacy Blueprint Portfolio* and the Program Schedule in *How The Legacy Blueprint Works*. |

## Knowledge check confirmation (live course, 2026-12-18)

Each knowledge check is the last lesson of its course module and is directly followed by its quiz. Every lesson in that module falls in the same week or an earlier one in the roadmap.

| Roadmap week | Knowledge check (lesson ID) | Quiz item | Course module |
|---|---|---|---|
| 1 | Understanding Money (2201899253) | 2202846786 | THINK Module 1 |
| 2 | Banking (2201899258) | 2202846087 | THINK Module 2 |
| 3 | Budgeting and Cash Flow (2201899263) | 2202846189 | THINK Module 3 |
| **4** | **Savings and Goals (2201899268)** | **2202846469** | **THINK Module 4: Savings and Financial Goals** |
| 7 | Understanding Credit (2201899287) | 2202846572 | ESTABLISH Module 1 |
| 8 | Credit Improvement (2201899293) | 2202846579 | ESTABLISH Module 2 |
| 10 | Housing Positioning (2201899300) | 2202846614 | ESTABLISH Module 3 (lessons in Weeks 9–10) |
| 11 | Financial Stability (2201899306) | 2202846649 | ESTABLISH Module 4 |
| 13 | Entrepreneurial Foundations (2201899322) | 2202846685 | BUILD Module 1 |
| 14 | Starting a Business (2201899327) | 2202846730 | BUILD Module 2 |
| 16 | Business Financial Management (2201899333) | 2202846760 | BUILD Module 3 |
| 19 | Business Growth (2201899339) | 2202846772 | BUILD Module 4 (lessons in Weeks 15, 18 and 19) |

## Preserved

- The 24-week structure, week titles, lesson titles and order, and EEP → EEC wording are unchanged. All 94 lesson names listed in the roadmap match live course titles.
- After the edit, the whole course was compared with a copy taken just before it. The only item that differs is the draft lesson's text. All other 105 items and every module are unchanged (titles, positions, publishing states, images, quizzes). No contacts, tags or student records were touched.

## Repository files

- `program/build_roadmap.py` — adds the roadmap lesson to orientation and the Week 15 and Week 18 notes taken from the existing lessons.
- `program/render_roadmap_lesson.py` — supplemental-topics wording and the Program Schedule deliverable.
- `program/roadmap.json`, `program/kajabi/roadmap-lesson.html`, `program/kajabi/PREVIEW-roadmap-lesson.html` — regenerated.
- `program/test_roadmap.py` — 2 new tests: the roadmap lesson's position, and knowledge-check placement. 13 pass, and the 17 quiz tests still pass.
- `program/kajabi/backups/roadmap-lesson-draft-before-rev1-2026-12-18.html` — backup.

## Rendering

The preview has no sideways scrolling at phone (390 px) or desktop (1100 px) width: 11 section headings and 110 list items. Kajabi's course theme can only be checked with the lesson's **Preview** button in the Kajabi admin.

---

# Revision 2 — Final wording addition (2026-12-18)

Requested: add the following sentence to Weeks 5 and 17 only. "These supplemental topics are not required to complete your Legacy Blueprint. Continue to the next week's assigned lessons at your own pace."

- Backup of the draft before this edit: `program/kajabi/backups/roadmap-lesson-draft-before-rev2-2026-12-18.html`. It matched the live draft exactly.
- The sentence was added to the end of the "Supplemental topics" item in Week 5 and in Week 17. It appears exactly twice.
- **Comparison with the backup:** exactly 2 lines differ, and removing the added sentence makes the draft identical to the backup. Nothing else in the lesson changed.
- **Whole course read back:** 106 items. The draft is the only item that differs from the previous read-back. All modules, other lessons, quizzes, positions and publishing states are unchanged.
- The draft is still **unpublished**, with the same title and position.
- The preview has no sideways scrolling at phone and desktop widths.

---

# Published (2026-12-22)

On 2026-12-22 the owner authorized publishing ("Publish roadmap lesson").

- **Before publishing:** the live draft still exactly matched the approved revision 2 text (`program/kajabi/roadmap-lesson.html`). The rest of the course matched the 2026-12-18 read-back.
- **Change:** the publishing status of *Your 24-Week Roadmap* (2202889294) went from draft to **published**. The lesson text was not re-sent and did not change.
- **Checked after publishing:** whole course read back, 106 items. The only difference is that lesson's publishing status. It is 4th in START HERE, right after "How The Legacy Blueprint Works", and all 7 START HERE lessons are published. Nothing else changed (other lessons, quizzes, modules, positions, tags, contacts).
- The course has 1 member (the Demo Student test account). No students were enrolled and no emails were sent.
