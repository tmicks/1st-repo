# Blended Learning Journey: current-state assessment

*Prepared 2026-12-18, in response to the "Claude Implementation Instructions: Blended Learning Journey, Weekly Roadmap, Student Progress Tracking & Program Integration". This covers steps 1–3 of the non-negotiable development rules: inspect, identify and document. **No changes have been made.***

> **Note:** the instructions as received end partway through section 10 (Kajabi Integration), at "Legacy Work: Student weekly roadmap; Student activity checklist; Step and milestone progress." Any later sections weren't received.

## 1. What exists today

### There is no custom "Legacy Work" application
| Looked for | Found |
|---|---|
| Application code, routing, components | **None.** `tmicks/1st-repo` holds documents, brand assets and a quiz validation script (`quizzes/`). |
| Database or migrations | **None** |
| Authentication or user roles | **None** in code. Kajabi handles logins (members) and admin users. |
| Student dashboard | **None** in code. Students use Kajabi's member library and course player. |
| Kajabi integration code | **None.** All Kajabi work so far went through the Kajabi connector (admin API) in Claude sessions. |
| Other repositories | `tmicks/LOZTI-LMS` (Lights of Zion apprenticeship PDFs and logos only, no code) and `tmicks/Jarvis` (unrelated). |

**The whole Legacy Work platform today is the Kajabi site** "LegacyWork" (taurean-mickens.mykajabi.com).

### What Kajabi already provides
| Feature | Current state |
|---|---|
| Course | *The Legacy Blueprint* (2149631771): 93 lessons plus 12 quizzes (105 items). START HERE → THINK (4 modules + checkpoint) → ESTABLISH (4 modules + checkpoint) → BUILD (4 modules + checkpoint) → Optional specialization → COMPLETE YOUR LEGACY BLUEPRINT |
| Lesson format | Each lesson has *What you'll learn / Why it matters / Activity / Your action / Deliverable*, about 100–200 words. It's an outline, not full instruction. |
| Student completion | The student clicks **Mark As Complete** on each lesson. Admins see per-lesson completion on the course **Progress** page. Students see a progress % in the course player. |
| Knowledge checks | 12 quizzes, 3 questions each, 100% to pass, unlimited retakes. Scores appear on the Progress page. |
| Step milestones | Automations: marking a step's final action-plan lesson complete adds the tags *LW THINK/ESTABLISH/BUILD: Lessons Complete* and *LW Review: Requested*, and alerts staff. |
| Verification | Staff-only tags: *LW THINK/ESTABLISH/BUILD: Staff Verified* and *LW Program: Staff Verified Complete*. Students can't set them. |
| Enrollment | Free private offer *In-House Enrollment* (2151568523), plus a welcome automation |
| Evidence uploads | **Disabled** (deliberately). Deliverables are reviewed in person. |
| Instructor accounts | None. Kajabi admin users only. |

## 2. Requirement by requirement: possible in Kajabi today?

| # | Requirement | In Kajabi (no custom app) | Notes |
|---|---|---|---|
| 3 | Program structure (START HERE, THINK, ESTABLISH, BUILD, optional pathway, COMPLETE) | ✅ Mostly exists | **Conflict:** the optional module and one lesson are titled **"EEC → EEP"**. The instructions require **EEP → EEC** and say not to use "EEC → EEP". Fixing it means renaming the module and lesson 2201899357, and possibly reordering lessons, which needs your approval. |
| 3 | New subject areas (Protecting & Managing Personal Finances; Business Planning; Business Financial Statements; Business Credit & Capital) and supplemental topics | ✅ Can be **added** as new submodules or lessons, or as a "Supplemental Resources" area, without changing existing lessons | Content must be written. Some of it may come from The Finance Team. |
| 4 | A delivery type for each activity (10 types) | ⚠️ **Partly.** A label line at the top of each lesson, e.g. "Delivery: In-Person Finance Team Session · Required · Scheduled". | Kajabi has no "delivery type" field, so it would be text only, with no filtering or reporting by type. |
| 5 | 24-week roadmap | ⚠️ **Partly.** A new "Your 24-Week Roadmap" lesson or page that lists each week and links its lessons. | Reorganizing the course itself by week would change course order and isn't recommended. The roadmap can be a guide placed on top of the existing course. |
| 6 | Consistent weekly layout per week, with weekly completion status | ⚠️ **Partly.** Weekly pages can follow a consistent layout. | Kajabi can't show a *weekly* completion % automatically. Students see per-lesson checkmarks and an overall course %. |
| 7 | Student dashboard: overall %, current step, current week, next activity, step progress, goals, portfolio | ❌ **Not possible natively.** Kajabi's course player shows overall % and per-lesson checkmarks only. | A real dashboard needs a custom app (see option B). |
| 8 | Statuses: Not Started / In Progress / Completed / Awaiting Verification / Scheduled | ⚠️ **Partly.** Kajabi has complete/not complete per lesson. Staff tags can record "Awaiting verification" and "Verified", and attendance. | Students **can't see** their tags. A status like "Awaiting Verification" wouldn't be visible to them unless an automation emails it. |
| 8 | Attendance kept separate from assignment completion | ✅ Possible with **staff-applied attendance tags** (e.g. "LW Attended: Week 3 Finance Team Session"), separate from lesson completion | Staff add the tag in Kajabi. It's the same process they already use for Staff Verified tags. |
| 9 | The Finance Team (in person) and Legacy Work Connect (virtual): show workshops, dates, locations, virtual details | ✅ Possible as a **Sessions & Workshops** lesson or page, kept up to date by staff, or with Kajabi Events if your plan includes them | No instructor accounts needed |
| 10 | Kajabi as the digital-lesson platform | ✅ Already so | |
| 10 | "Legacy Work" manages the student roadmap, checklist and progress experience | ❌ **Needs a custom app**, unless "Legacy Work" means the Kajabi site itself | Kajabi's public API access to student lesson progress would also need checking before an integration is designed. |

## 3. The decision needed

**Option A: build it all inside Kajabi (recommended for this phase).**
- What it gives you: a roadmap page, weekly pages, delivery-type labels, a sessions page, attendance and verification tags, staff segments and the EEP → EEC fix.
- Cost: fast and low-risk. It uses what staff already know and adds no new logins or student data stores.
- Limits: no custom dashboard, no weekly %, and students can't see verification status.

**Option B: build a separate Legacy Work web app.**
- What it gives you: a real student dashboard, 5-level statuses, weekly progress, a goals tracker and a portfolio view.
- Cost: it's a new software project. It needs hosting, its own secure student logins, a database holding student records (which brings privacy and security obligations), a Kajabi integration (feasibility unconfirmed) and ongoing maintenance.
- Before starting it, you'd also need to decide where it's hosted, who maintains it and how students sign in.

**Option C: A now, B later.** Do Option A for the current cohort, then decide on Option B once the blended model has run for a cohort.
