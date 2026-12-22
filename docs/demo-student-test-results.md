# Demo Student test results

**Date:** 2026-12-15
**Result:** PASS
**Test contact:** Demo Student (Kajabi contact 2755018209, tagged LW Test Account)

## Checks

| # | Check | Result | Time (UTC) |
|---|---|---|---|
| 1 | In-House Enrollment (offer 2151568523) granted; course access to The Legacy Blueprint | Pass | 15:08:48 |
| 2 | Welcome automation (3033341) entered and completed | Pass | 15:08:57–58 |
| 3 | Tags added: In-House Student, LW Status: Active | Pass | 15:08:58 |
| 4 | Student set a password and logged in (sign-in count 1) | Pass | about 15:2x |
| 5 | THINK automation (3033342) ran after Personal Financial Action Plan was marked complete; added THINK: Lessons Complete and Review: Requested | Pass | 15:23:15 |
| 6 | ESTABLISH automation (3033344) ran after Financial Stability Action Plan; added ESTABLISH: Lessons Complete | Pass | 15:31:41 |
| 7 | BUILD automation (3033345) ran after Economic Opportunity Plan; added BUILD: Lessons Complete | Pass | 15:32:56 |
| 8 | Contact appears in segment "LW Staff: Awaiting Step Review" (it is the only contact there) | Pass | — |
| 9 | No early automation exits | Pass | — |
| 10 | No Staff Verified tags applied automatically | Pass | — |

## Notes

- **Automation emails:** contacts entered by hand start as *not subscribed*. The activity log shows no automation emails sent to this contact, so the welcome and step emails were most likely skipped. Tags and segments are unaffected. Subscription statuses were left unchanged, as instructed. Staff should give the welcome walkthrough in person.
- **Existing members:** an existing member does not get a new set-password email when access is granted. Use **Forgot password** on the login page.
- **Delay:** automations ran about 10 seconds after the trigger.
- **Extra test contact:** thinklegacy.info@gmail.com (2771976760) also has In-House access and the test tags from an earlier attempt. It was left in place.
- **Public offer grant:** Demo Student also has an admin grant of the public Legacy Blueprint offer (2151535227), made 2026-12-15 at 14:54 UTC. It is free and was left in place.
- **Lead Nurture automation:** "Lead Nurture – Legacy Readiness Checklist → Legacy Blueprint" (1739358) was published 2026-12-15. The owner chose to keep it running.

## Staff follow-up still to do on the test contact

Practise the review flow from the staff runbook:
1. Review the action plans in person.
2. Add the matching Staff Verified tags.
3. Remove Review: Requested.

---

## Knowledge Check quiz test (2026-12-17)

The owner took **Quiz: Understanding Money** while signed in as Demo Student (contact 2755018209). Results are as the owner reported them. Kajabi's API doesn't expose quiz attempts, so they couldn't be read back. Kajabi does show Demo Student active in the student area at 02:51 UTC.

| Check | Expected | Result | Status |
|---|---|---|---|
| Attempt 1: answers B, C, A (2 of 3 right) | 67%, not passed | **0%** | Rechecked 2026-12-22: ✅ 67% (see below) |
| Feedback after submitting | Correct answer and explanation shown | No explanations, because none were entered in the quiz | Owner decided on 2026-12-17 to skip explanations. Students see their score only. Explanations stay in the setup sheet in case they're wanted later |
| Retake allowed | Yes | Yes | ✅ |
| Attempt 2: answers B, C, B | 100%, passed | 100% | ✅ |
| Quiz: Banking has 3 questions | 3 | 3 | ✅ |
| Progress page shows the quiz result | Score, attempts, date | Yes | ✅ |

**Possible reasons for the 0% on attempt 1:**
- The answers picked weren't exactly B, C, A.
- Kajabi shows 0% for any failed attempt.
- Q1 or Q2 has its correct answer marked differently in Kajabi.

Attempt 2 scored 100% with B and C on Q1 and Q2, so the third reason is unlikely.

**Recheck (2026-12-22), resolved.** The owner took Quiz: Understanding Money again as Demo Student, choosing answers by their text: the correct answers to Q1 and Q2, and "Plan, Budget, Spend, Save" (wrong) for Q3. Result, as the owner reported it: **67%, not passed**. Answer order was the same as the setup sheet (not shuffled), and a retake was offered. Partial scoring, the 100% pass mark and retakes all work. The 0% on 2026-12-17 was not reproduced; it was most likely a different answer chosen by mistake. No quiz settings were changed.
