# Legacy Work: In-House Activation & Test Checklist

> **Superseded for test execution by `docs/demo-student-test-action-sheet.md` (2026-12-09).** This file remains the reference for automation settings and background findings.

Prepared 2026-12-09. Nothing below has been activated. **🖱️ = you click or approve inside Kajabi.** Everything else is done or verified.

---

## A. Final automation settings (all 4 are drafts, validated as publishable)

All four:
- Send email only to **the triggering contact** (no staff or manual recipients).
- File email under **Product information** (changed from General marketing; see §C).
- Never apply any *Staff Verified* or *Program Complete* tag.

| # | Automation (ID) | Trigger | Steps, in order | Exit condition |
|---|---|---|---|---|
| 1 | In-House: Welcome on Access Granted (3033341) | **Offer is granted:** In-House Enrollment (draft offer 2151568523). Grants only; never fires on purchases. | 1) Add tag `In-House Student` 2) Add tag `LW Status: Active` 3) Email "Welcome to The Legacy Blueprint, {first name}: how to get started" | None. Only staff can grant this offer. |
| 2 | In-House: THINK Lessons Complete → Staff Review (3033342) | **Lesson completed:** Personal Financial Action Plan (2201899270) | 1) Add `LW THINK: Lessons Complete` 2) Add `LW Review: Requested` 3) Email "You finished the THINK lessons. Next: your staff review" | Exits contacts **without** `In-House Student` |
| 3 | In-House: ESTABLISH Lessons Complete → Staff Review (3033344) | **Lesson completed:** Financial Stability Action Plan (2201899308) | 1) Add `LW ESTABLISH: Lessons Complete` 2) Add `LW Review: Requested` 3) Email "…ESTABLISH lessons…" | Same |
| 4 | In-House: BUILD Lessons Complete → Staff Review (3033345) | **Lesson completed:** Economic Opportunity Plan (2201899341) | 1) Add `LW BUILD: Lessons Complete` 2) Add `LW Review: Requested` 3) Email "…BUILD lessons…" | Same |

**Email content.** The full text is in each automation; open it in Kajabi to read.
- **Welcome email:**
  - Login link (taurean-mickens.mykajabi.com/login) and password setup through Kajabi's access email.
  - Find the course; start with START HERE → *Your Program & Support*.
  - **Mark As Complete** at the top of each lesson.
  - The THINK → ESTABLISH → BUILD → OWN path.
  - Expectations: two 45–60 minute sessions per week, deliverables, step reviews, privacy.
  - Support: tell staff in person or reply to the email.
- **Step emails:** congratulations; staff will schedule a portfolio review; bring your portfolio, don't email or upload anything; you can continue to the next step.

**Changes since the last report:**
- Exit conditions added to automations 2–4.
- Email category changed to Product information on all four.
- Wording corrected from "Complete button" to **"Mark As Complete"**, the label the course theme actually shows. This is fixed in the welcome email and in the *Your Program & Support* lesson.

**One thing to watch in the test:** Kajabi says exit conditions are "checked before every send". The test confirms that in-house contacts (who have the `In-House Student` tag) get all three steps.

---

## B. Email classification findings ⚠️ Important before you enroll students

1. **This site has no transactional category for automation emails.** Its five categories (General marketing, Product information, Event information, Responsive marketing, Notifications) are all topics a contact can opt out of. Every automation email is filed under one of them.
2. **Demo Student is currently "not subscribed"** (subscribed = false; created by manual entry). Contacts that staff add manually start the same way. Automation emails are likely to be **skipped** for any contact who isn't subscribed. That would include the welcome and step-review emails for real in-house students.
3. **What does reach every student regardless:** Kajabi's **system emails**, which are transactional:
   - the access email sent when staff grant an offer with "send email" checked,
   - password-reset emails.
4. **The tags still work.** Tag steps don't depend on email permission, so progress tracking and staff segments work for every student.

**Recommendation** (choose an option; I changed no permissions):
- **Option 1 (recommended):** Customize Kajabi's system offer-grant / member access email so the essentials always arrive: "log in here, open The Legacy Blueprint, start with *Your Program & Support*". 🖱️ Kajabi → Settings → Emails (system emails). I can draft the text.
- **Option 2:** At enrollment, ask each student for **documented consent** to program emails (a signed intake line or an opt-in form). Mark them subscribed only with that consent.
- **Either way:** the *Your Program & Support* lesson contains everything in the welcome email, so a skipped email doesn't block a student.

The test in §E step 3 shows definitively whether Kajabi sends or skips the welcome email for an unsubscribed contact. Afterwards, I can read Demo Student's activity log to confirm.

---

## C. Lesson-comment privacy recommendation

- **Current state:** every lesson's comments are **Visible**, so all enrolled students can read them. This is a per-lesson setting; the course theme has no global switch.
- **Recommendation: set comments to Hidden on all lessons** (or Locked if Hidden isn't offered).
- **What changes if you do:**
  - Students can't post questions or read other students' posts on lessons. Support moves to in-person and email replies, which matches the privacy rules.
  - **Nothing is lost:** the course has had no members, so there are no comments.
  - It doesn't affect lesson content, completion tracking, quizzes or progress.
  - It can be switched back at any time.
- 🖱️ The Kajabi connection cannot change comment settings. Change it in each lesson's settings, or use bulk edit if your Kajabi plan offers it.
- **If you keep comments visible:** staff must moderate daily and delete any personal or financial details.

---

## D. Staff access audit: exact permission needed

- **Permission:** **"List and add account users"**, a checkbox on Kajabi's consent screen when the Kajabi connector is authorized.
- 🖱️ **How:** in claude.ai → Settings → Connectors → Kajabi, disconnect and reconnect. On the Kajabi consent screen, tick **List and add account users**.
- **The Kajabi login used must be the account Owner or an Administrator.** Kajabi only lets those roles list account users.
- **What I'll do with it:** list staff users and roles, and report who can grant offers or see student data. I will **not** add or remove users without your approval.

---

## E. End-to-end test: Demo Student only

**Before you start:**
- Confirm you can open the Demo Student's email inbox. The contact uses a real Gmail address; check it's one you control.
- Demo Student currently has the "LW Test Account" tag and an old grant (the archived Financial Stability product). Leave the old grant; it doesn't affect the test.

| Step | Who | Action | Expected result |
|---|---|---|---|
| 1 | 🖱️ You | Publish the **4 "In-House:" automations** in Kajabi → Automations. | Status: Published. |
| 2 | 🖱️ You | Contacts → Demo Student → **Grant Offer → In-House Enrollment**, with the access email **on**. | The grant appears on the contact. |
| 3 | You → me | Check the Demo Student inbox. | ✔ Kajabi access email arrives. ✔/✘ Welcome email: arrives if Kajabi sends to unsubscribed contacts; otherwise it's skipped (§B). Tell me, and I'll read the contact's activity log to confirm exactly what happened. |
| 4 | Me | Read Demo Student's tags. | ✔ `In-House Student`, `LW Status: Active`. ✘ No Staff Verified tags. |
| 5 | 🖱️ You | Use the access email to set a password. Log in at taurean-mickens.mykajabi.com/login in a private window. | ✔ The Legacy Blueprint is in the library. |
| 6 | 🖱️ You | Open the course → START HERE. | ✔ *Your Program & Support* is the 2nd lesson. ✔ Content displays. ✔ **Mark As Complete** button at the top. |
| 7 | 🖱️ You | Mark 2–3 START HERE lessons complete. | ✔ The progress bar in the sidebar moves. |
| 8 | 🖱️ You | Open **Personal Financial Action Plan** (THINK Checkpoint) → Mark As Complete. | THINK automation fires. |
| 9 | 🖱️ You | Open **Financial Stability Action Plan** (ESTABLISH Checkpoint) → Mark As Complete. | ESTABLISH automation fires. |
| 10 | 🖱️ You | Open **Economic Opportunity Plan** (BUILD Checkpoint) → Mark As Complete. | BUILD automation fires. |
| 11 | Me | Read tags, segments and the activity log. | ✔ `LW THINK / ESTABLISH / BUILD: Lessons Complete`, ✔ `LW Review: Requested`, ✔ Demo Student appears in *Awaiting Step Review*. ✘ **No** `Staff Verified` or `Program: Staff Verified Complete` tags. ✔/✘ Step emails sent or skipped, as in step 3. |
| 12 | 🖱️ You | Admin → Products → The Legacy Blueprint → **Progress**. | ✔ Demo Student is listed with a completion % and the completed lessons. |
| 13 | 🖱️ You (after quizzes are built) | Take one quiz as Demo Student. | ✔ Score recorded for MC questions. ✔ Open answers recorded. |
| 14 | 🖱️ You | Practise staff verification: add `LW THINK: Staff Verified` and an admin note, following the runbook. | ✔ The staff workflow works. |
| 15 | Optional | Revoke the In-House Enrollment grant from Demo Student, or keep it as the permanent test account. | — |

**The test passes when:**
- steps 2, 4, 5–12 behave as expected,
- no Staff Verified tag is applied automatically,
- the email result in step 3 is understood and the §B option is chosen.

---

## F. Go-live for existing in-house students (after the test passes)

1. 🖱️ Choose the email option (§B) and set lesson comments (§C).
2. 🖱️ Build the 12 quizzes from `docs/knowledge-check-quiz-setup.md`. This can follow go-live; the Knowledge Check lessons work without them.
3. ✋ **Approve enrollment of real students**, with the list of names. Then staff follow runbook §1 for each student, plus the cohort tag `In-House Cohort 2026-01`.
4. Within 48 hours, staff check *LW Staff: In-House Students*: everyone tagged, and everyone has logged in. Follow up with anyone who hasn't logged in.

## Also still open

- 🖱️ Confirm the site's reply-to inbox is monitored (students are told to reply to program emails).
- 🖱️ Reconnect Kajabi with the staff permission (§D).
- Confirm the 3 questions added to the multiple-choice set and the passing grade (quiz sheet).
