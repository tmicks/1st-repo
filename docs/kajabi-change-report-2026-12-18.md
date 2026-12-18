# Kajabi Change Report — 2026-12-18

Approved by the owner on 2026-12-18. Site: LegacyWork (2148887009). Course: The Legacy Blueprint (2149631771).

## Live Kajabi changes (completed and checked by reading the course back)

| # | Kajabi location | Change | State after |
|---|---|---|---|
| 1 | START HERE module (2161111452), new lesson **2202889294** "Your 24-Week Roadmap" | Created between "How The Legacy Blueprint Works" and "Protecting Your Privacy" | **Draft** (not visible to students). Body matches `program/kajabi/roadmap-lesson.html` exactly. |
| 2 | Contacts → Tags | Created: LW EEP → EEC: Opted In (2150524963), LW EEP → EEC: Staff Verified (2150524964), LW Attended: THINK Checkpoint (2150524965), LW Attended: ESTABLISH Checkpoint (2150524966), LW Attended: BUILD Checkpoint (2150524967) | Each has 0 contacts. No existing tag was renamed or duplicated. |
| 3a | Module 2161111486 title | "OPTIONAL SPECIALIZATION — EEC → EEP: Clean-Energy Contractor Development" → "OPTIONAL SPECIALIZATION — EEP → EEC: Clean-Energy Contractor Development" | Published, same position |
| 3b | Lesson 2201899357 title | "Your EEC → EEP Business Development Roadmap" → "Your EEP → EEC Business Development Roadmap" | Published, same position; body unchanged |
| 3c | Lesson 2201899236 "How The Legacy Blueprint Works", body | One list item: "Optional — EEC → EEP:" → "Optional — EEP → EEC:" | Published; the rest of the body is unchanged |

**Checked after the changes:** the whole course was compared with a copy taken just before. 105 items before and 106 after. The only differences are the 4 changes above. Every other title, position, publishing state, image and quiz is the same. Contacts and student records were not touched.

## Not changed (still say "EEC → EEP"; outside the approved scope)

| Lesson | Where |
|---|---|
| 2201899357 Your EEP → EEC Business Development Roadmap | Body: the heading at the top and 2 more mentions (now different from its new title) |
| 2202629746 Your Program & Support | Body: "an optional specialization (EEC → EEP)" |
| 2201899239 Your Legacy Blueprint Portfolio | Body: "Optional: EEC → EEP Business Development Roadmap" |
| 2201899341 Economic Opportunity Plan | Body: "the optional EEC → EEP specialization" |
| 2201899358 Assemble Your Legacy Blueprint | Body: "Optional: EEC → EEP Business Development Roadmap" |

## Repository files

- `program/kajabi/backups/eep-eec-rename-before-2026-12-18.json` — module title, lesson titles and full bodies of lessons 3 and 89 from before the change, for rollback.
- `program/build_roadmap.py`, `program/roadmap.json` — lesson 89 title updated; orientation week title tidied.
- `program/render_roadmap_lesson.py`, `program/kajabi/roadmap-lesson.html`, `program/kajabi/PREVIEW-roadmap-lesson.html` — the lesson body as published to the draft.
- `docs/staff-progress-tracking-plan.md`, `docs/blended-learning-phase1-plan.md` — status updated.
- `docs/kajabi-change-report-2026-12-18.md` — this report.

## Rendering check

- Repository preview: no sideways scrolling at 390 px (phone) or 1100 px (desktop); 11 section headings and 101 list items.
- The Kajabi course theme (Premier) has not been checked, because drafts can't be seen from the student side. Use Kajabi's lesson **Preview** button in the admin to see it in the real theme.
