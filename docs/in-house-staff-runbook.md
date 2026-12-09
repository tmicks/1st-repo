# Legacy Work — In-House Student Staff Runbook

How staff enroll, support, review and verify in-house students in **The Legacy Blueprint** (Kajabi site "Legacy Work").

> **Privacy rules for staff:** never ask students to email, upload or post worksheets, Social Security numbers, full account numbers, passwords or PINs, or credit reports or tax returns. Staff review portfolios **with** the student and do **not** keep copies. Record only the outcome (tags + a short admin note), never financial figures.

---

## 1. Enroll a student

**Before any real enrollment:** the Demo Student test (section 7) must pass, and the program owner must approve the student list.

**Intake (before Kajabi):**
- Confirm the student's legal name and the email they will log in with.
- Confirm their cohort.
- Record their consent to receive program emails, if your chosen email approach requires it (see `in-house-activation-and-test-checklist.md` §B).
- Do not collect SSNs, account numbers or financial documents at intake.

**In Kajabi:**

1. Go to **Contacts**. Search by email first to avoid duplicates. Add the student only if they don't already exist.
2. Open the contact → **Grant Offer** → choose **In-House Enrollment** (a free, private draft offer; it grants The Legacy Blueprint only).
   - Leave Kajabi's "send access email" option **on**, so the student gets the password-setup email.
   - **Never** grant the paid public offer "The Legacy Blueprint" for in-house students. Never publish, link or share the In-House Enrollment offer.
3. Add the cohort tag, e.g. **In-House Cohort 2026-01**.
4. Once the welcome automation is published, these happen automatically:
   - The tags **In-House Student** and **LW Status: Active** are added.
   - The welcome email is sent (login, navigation, expectations, schedule, support).
5. **Check within 48 hours:**
   - The contact shows the tags *In-House Student* and *LW Status: Active*.
   - The student has logged in (the contact's sign-in count is above 0).
   - If they haven't logged in, contact them in person and walk them through **Forgot password** on the login page.
6. **Show the student, on their first day:**
   - how to log in,
   - where *START HERE → Your Program & Support* is,
   - the **Mark As Complete** button at the top of each lesson.

**Important:** students added manually start as *not subscribed* to marketing email. Kajabi may skip the automation emails for them. Kajabi's access email and password-reset emails always send. Do not mark a student as subscribed unless their consent is documented.

**Cohort tag naming convention:** `In-House Cohort YYYY-NN`, where YYYY is the start year and NN is the cohort number that year (01, 02, …). Example: `In-House Cohort 2026-01`. Create the tag before the first student of a new cohort is enrolled. Use the same spelling every time.

## 2. Tags and what they mean

| Tag | Who sets it | Meaning |
|---|---|---|
| In-House Student | Automation (on grant) | Enrolled through In-House Enrollment |
| In-House Cohort YYYY-NN | Staff | Which cohort the student belongs to |
| LW Status: Active | Automation / staff | Currently progressing |
| LW Status: Needs Support | Staff | Falling behind, stuck or asked for help |
| LW Status: Paused | Staff | On an approved pause (remove Active) |
| LW THINK / ESTABLISH / BUILD: Lessons Complete | Automation | Student marked the step's final action-plan lesson complete (**student-reported**) |
| LW Review: Requested | Automation | A step is waiting for staff review |
| LW THINK / ESTABLISH / BUILD: Staff Verified | **Staff only** | Staff reviewed the portfolio and confirmed the step's deliverables |
| LW Program: Staff Verified Complete | **Staff only** | All three steps verified and the Blueprint assembled |
| LW Test Account | Staff | Test contact; exclude it from reporting |

**Lessons Complete ≠ Staff Verified.** Lessons Complete only means the student clicked Complete. Only staff can award a Staff Verified tag, and only after a review.

## 3. Saved segments (Contacts → Segments)

- **LW Staff: In-House Students:** every in-house student.
- **LW Staff: Awaiting Step Review:** students with a pending step review. Work this list at least weekly.
- **LW Staff: Needs Support:** students flagged for follow-up.
- **LW Staff: In-House Inactive 14+ Days:** in-house students with no activity in 14 days. Reach out, and add *Needs Support* if needed.

Use the course's **Progress** page (Products → The Legacy Blueprint → Progress) for per-student lesson completion %.

## 4. Step review and verification (deliverable "submission")

Students do **not** upload or email deliverables. "Submitting" a step means:

1. The student completes the step's Deliverables Checklist and the final action-plan lesson:
   - THINK: *Personal Financial Action Plan*
   - ESTABLISH: *Financial Stability Action Plan*
   - BUILD: *Economic Opportunity Plan*
2. The automation adds two tags, *LW [STEP]: Lessons Complete* and *LW Review: Requested*. It also emails the student that staff will schedule a review.
3. Staff contact the student within 5 business days and schedule a review (in person or live video).
4. **At the review**, the student shows their portfolio (binder or their own screen). Staff go through that step's Deliverables Checklist:
   - **THINK:** Financial Intelligence Assessment, Banking Plan, Personal Budget (final), Savings Goal, Financial Goals Plan, Personal Financial Action Plan.
   - **ESTABLISH:** Credit Profile Review, Credit Action Plan, Leasing *or* Homebuyer Preparation Plan, Financial Stability Action Plan.
   - **BUILD:** Business Concept, Startup Checklist, Business Banking Plan, Business Credit Action Plan, Business Plan, Economic Opportunity Plan.
   - Confirm each item exists and is complete. Confirm no sensitive numbers are in the portfolio, and coach the student to remove any that are.
5. **Outcome:**
   - **Verified:** add *LW [STEP]: Staff Verified*. Remove *LW Review: Requested* if no other step is pending.
   - **Not yet:** tell the student exactly which items are missing and keep *LW Review: Requested*. Add *Needs Support* if they need help.
6. Add a contact **admin note**: `YYYY-MM-DD, [STEP] review, Verified / Not yet, reviewer initials, missing items (names only)`. No figures, no account details.
7. When THINK, ESTABLISH and BUILD are all verified, and the student has completed *Assemble Your Legacy Blueprint* and *Progress Review*, add **LW Program: Staff Verified Complete**.

## 5. Supporting students

- Students are told to **reply to any Legacy Work program email** for help. Make sure the site's reply-to address is monitored (Settings → Site Details / email settings).
- Weekly:
  - Check *Awaiting Step Review*, *Needs Support* and *Inactive 14+ Days*.
  - Contact each student and record the outcome in an admin note.
- If a student sends sensitive information by email, do not forward it. Delete it, and remind the student of the privacy rules.
- Lesson comments are **visible to other students**. Watch them, and remove any personal or financial details students post.

## 6. Pausing, withdrawing or removing access

- **Pause:** add *LW Status: Paused* and remove *LW Status: Active*.
- **Withdraw:** revoke the *In-House Enrollment* grant from the contact page. Do not delete the contact, and add an admin note.

## 7. Testing procedure

Always test with the **Demo Student** contact (tag *LW Test Account*). **Never test on a real student.**

**Full end-to-end test** (before go-live, and after any change to automations, offers or the course): follow `docs/in-house-activation-and-test-checklist.md` §E. In short:

1. All four "In-House:" automations are published.
2. Grant *In-House Enrollment* to Demo Student, with the access email on.
3. Check the inbox: the access email arrives; the welcome email arrives or the contact activity log shows why it was skipped.
4. Check the tags *In-House Student* and *LW Status: Active*.
5. Log in as Demo Student in a private window. Open START HERE and mark lessons complete.
6. Mark *Personal Financial Action Plan*, *Financial Stability Action Plan* and *Economic Opportunity Plan* complete.
7. Check that the three *Lessons Complete* tags and *LW Review: Requested* appear, and that **no Staff Verified tag** was added automatically.
8. Check the course **Progress** page shows Demo Student's completion.
9. Once quizzes exist, take one and confirm it was recorded.

**Quick check after a small change:** repeat only the affected steps.

**Record each test:** add an admin note on Demo Student: `YYYY-MM-DD test — pass/fail — what was checked — tester initials`.
