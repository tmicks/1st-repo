# Legacy Work — In-House Student Delivery: Implementation Report

Date: 2026-12-08 · Site: Legacy Work (Kajabi site 2148887009) · Course: The Legacy Blueprint (2149631771)

## Summary

The in-house enrollment, onboarding, accountability and support system is built and saved in Kajabi:

- A private free enrollment offer.
- 14 tags and 4 staff segments.
- 4 automations: a welcome email and three step-completion reviews.
- A new "Your Program & Support" lesson.
- Lesson edits resolving every "coach", "community" and "coming soon" reference.
- A staff runbook and a quiz setup sheet.

**Nothing is public. No students were enrolled or emailed.**

The four new automations are **drafts**, because Kajabi does not let an agent publish automations. They must be published in the Kajabi admin before the flow works end to end.

---

## Phase 1: In-House Enrollment ✅

| Item | Result |
|---|---|
| Offer **In-House Enrollment** (ID 2151568523) | Free; grants The Legacy Blueprint only. **Status: draft (unpublished)**. Description marks it STAFF USE ONLY. |
| Not publicly exposed | Draft offers have no live checkout. It is not linked from any page, navbar or automation email. Verified the public offers list: only *The Legacy Blueprint* ($1,800 × 3) and *Session Credit* ($49/mo) are published, both unchanged (last updated 2026-11-24). |
| Staff enrollment | Staff use **Contact → Grant Offer → In-House Enrollment** (runbook §1). |
| Tags | `In-House Student`, `In-House Cohort 2026-01` |
| Cohort convention | `In-House Cohort YYYY-NN` (runbook §1) |

## Phase 2: Student Onboarding ✅ (automation awaiting publish)

**Automation "In-House: Welcome on Access Granted"** (ID 3033341, draft, validated as publishable):

- **Trigger:** *Offer is granted: In-House Enrollment*. It does **not** fire on purchases.
- **Steps:**
  - Add tags `In-House Student` and `LW Status: Active`.
  - Send the welcome email: login URL and password setup, course navigation, START HERE first, the THINK → ESTABLISH → BUILD → OWN journey, expectations (two 45–60 minute sessions per week, deliverables, step reviews, privacy) and support ("reply to this email").

**New lesson "Your Program & Support"** (ID 2202629746) is **published** as the 2nd lesson of START HERE. It covers:

- Login and password reset; navigating the course; the journey.
- Expectations and a suggested weekly schedule.
- Lessons Complete vs Staff Verified; how step reviews work.
- Getting support; privacy reminders.

It uses only the program's existing facts: the 2 × 45–60 minute schedule, the 5-part lesson format and the step names. The course now has 93 lessons; the original 92 are intact.

## Phase 3: Student Accountability ✅ (automations awaiting publish)

**Deliverable "submission"** is a secure step review, with **no uploads and no emailed files**:

- The student completes the step's final action-plan lesson.
- Staff review the portfolio *with* the student.
- The student keeps their documents.

No file-upload fields, forms or Kajabi assessment upload questions were created.

| Automation (draft) | Trigger: lesson completed | Actions |
|---|---|---|
| In-House: THINK Lessons Complete → Staff Review (3033342) | Personal Financial Action Plan | + `LW THINK: Lessons Complete`, + `LW Review: Requested`, email the student about the review |
| In-House: ESTABLISH … (3033344) | Financial Stability Action Plan | + `LW ESTABLISH: Lessons Complete`, + `LW Review: Requested`, email |
| In-House: BUILD … (3033345) | Economic Opportunity Plan | + `LW BUILD: Lessons Complete`, + `LW Review: Requested`, email |

**Staff-verified achievement** is recorded only through staff-applied tags:

- `LW THINK: Staff Verified`
- `LW ESTABLISH: Staff Verified`
- `LW BUILD: Staff Verified`
- `LW Program: Staff Verified Complete`

**Status tags:** `LW Status: Active`, `LW Status: Needs Support`, `LW Status: Paused`; plus `LW Test Account`.

**Staff segments:**

- LW Staff: In-House Students
- LW Staff: Awaiting Step Review
- LW Staff: Needs Support
- LW Staff: In-House Inactive 14+ Days

The review procedure, checklists and audit note format are in `docs/in-house-staff-runbook.md`.

## Phase 4: Assessments ⚠️ Prepared; needs manual entry

- **Reviewed:** all 12 Knowledge Checks (49 questions).
- **Kajabi limitation:** the connection cannot create quizzes, so none were created.
- **`docs/knowledge-check-quiz-setup.md`:** every question and answer key copied word for word from the live lessons, ready to enter as recorded *Paragraph* questions. That type preserves the content exactly and records each student's answers.
- **No content invented, nothing altered:** the existing Knowledge Check lessons are unchanged.
- **Clarifications needed** (in the setup sheet):
  - Whether to approve multiple-choice distractors for auto-scoring (16 single-answer questions are listed).
  - The pass standard.
  - Acceptance of example-based answers.

## Phase 5: Coaching and Support ✅

All 7 coach references were replaced. No staff names, appointments or services were invented; each now points to the step review with "Legacy Work staff" or to an accountability partner/mentor.

| Lesson | Change |
|---|---|
| Financial Intelligence Assessment (2201899238) | "you and your coach" → "you and Legacy Work staff" |
| Personal Financial Action Plan (2201899270) | share/review with coach → review with accountability partner, bring to THINK step review |
| Developing Your Credit Action Plan (2201899292) | → bring to ESTABLISH step review |
| Financial Stability Action Plan (2201899308) | → accountability partner, then ESTABLISH step review |
| Sales (2201899336) | → practice with a friend, family member or accountability partner |
| Business Planning (2201899337) | → mentor or accountability partner, bring to BUILD step review |
| EEC → EEP Roadmap (2201899357) | → mentor or accountability partner; may ask staff to include it in a review |

Unavailable services were removed:

- **Continued Support and Follow-Up (2201899361):** removed "Legacy Work Community (details coming soon)" and "Live workshops and events (details coming soon)". Replaced them with "Legacy Work staff: reply to any program email". The 30/90/180-day check-ins remain.
- **Protecting Your Privacy (2201899237) and Credit Reports (2201899281):** the privacy warnings referred to "the community". They now say "comments" and "email", with no reference to a community that doesn't exist.

**Verified:** a course search returns 0 matches for "coach", "coming soon" and "workshop". The remaining uses of "community" are ordinary curriculum wording (e.g. "Community Development Financial Institutions"). Every other line of each edited lesson is unchanged.

## Phase 6: Testing and Reporting

**Tested (read-back verification):**

| Check | Result |
|---|---|
| In-House Enrollment offer: draft, free, grants only The Legacy Blueprint | ✅ |
| Public offers, prices and checkout unchanged | ✅ unchanged since 2026-11-24 |
| Welcome automation: trigger = offer granted (not purchased), tags and email content stored, no validation errors | ✅ |
| 3 step automations created, publishable, triggers bound to the correct lessons | ✅ |
| New lesson published in the correct position; no draft lessons in the course | ✅ |
| Coach / coming-soon / workshop references | ✅ 0 remaining |
| Pre-existing automations untouched | ✅ The 3 Legacy marketing drafts remain drafts; the 5 older waitlist-form automations (published before this work) were not changed |
| Existing contacts | ✅ The only change: Demo Student (test account) was tagged `LW Test Account` |

**Not yet tested (blocked by Kajabi permissions):**

- **Granting the offer to a test account, and welcome-email delivery.** The connection has no grant tool, and automations must be published first.
- **Student lesson completion, quiz recording and the Progress report.** These need a logged-in test student; they can't be done through the API.

These take about 15 minutes once the automations are published. Run them with the checklist below.

### Test checklist (Demo Student or a staff-owned test email; never a real student)

1. Publish the 4 "In-House:" automations.
2. Grant **In-House Enrollment** to the test contact. ✔ Access email arrives; ✔ welcome email arrives; ✔ tags *In-House Student* and *LW Status: Active* are added.
3. Log in as the test student. ✔ The course appears; ✔ *Your Program & Support* is the 2nd lesson.
4. Mark a few lessons complete. ✔ The course Progress page shows the % for the test student.
5. Mark *Personal Financial Action Plan* complete. ✔ The two tags are added; ✔ the review email arrives; ✔ the student appears in *Awaiting Step Review*.
6. After a quiz is built: take it as the test student. ✔ Answers are recorded.
7. Revoke the test grant afterwards, if desired.

## Kajabi limitations encountered

1. **Automations can't be published by the agent.** All 4 are drafts for you to publish.
2. **No quiz/assessment creation** through the connection. A setup sheet is provided instead.
3. **No offer-grant or contact-creation tool**, so end-to-end testing needs a person in the admin.
4. **Staff accounts:** the "List and add account users" permission is still not granted, so staff users could not be audited or added.
5. **Lesson comments are enabled and visible** to other students on all lessons. The connection can't change the comment mode. The new lesson warns students not to post personal details; consider setting comments to hidden or off in the course settings.
6. **The automation emails are filed under the "general_marketing" email category.** A student who has unsubscribed from marketing emails would not receive them. Kajabi's own access email (sent on grant) is unaffected. Consider a dedicated "Program" email category in Kajabi.
7. **Who can grant offers:** any Kajabi user role allowed to grant offers could grant In-House Enrollment. Limit admin roles to authorized staff.
