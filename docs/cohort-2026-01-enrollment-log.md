# In-House Cohort 2026-01: enrollment log

Names and emails are kept in Kajabi only, not in this repository.

## 2026-12-23: first 15 students (owner approved)
- **Payment:** handled outside Kajabi (owner's decision). No checkout, no charge. Net revenue $0 on every record.
- **How they were added:** the owner imported a CSV in Kajabi at 21:18 UTC. The import itself:
  - created 15 contacts and members (sign-in count 0),
  - granted **In-House Enrollment** (planned), and also **The Legacy Blueprint**, the paid public offer, as a free grant with no charge (**not planned**; runbook §1 says never grant it to in-house students),
  - set every contact to **subscribed** (**not planned**; no documented consent on file),
  - put the first name in the contact name, and the last name in custom field `custom_10` (**not planned**).
- **Automation:** *In-House: Welcome on Access Granted* ran for each student. It added *In-House Student* and *LW Status: Active* and sent its welcome email step. Its login link already used www.legacywork.org.
- **Claude:** added the tag **In-House Cohort 2026-01** to all 15 (each call succeeded; re-read on the first and last record). The tag filter in contact search still showed 0 right afterward, which is index lag.
- **Verified:** 15 new contacts. Each has both offer grants, *In-House Student*, *LW Status: Active* and the cohort tag.

- **Paid-offer grant removed (owner approved, 23:17 UTC):** Claude revoked the import's grant of *The Legacy Blueprint* paid offer on all 15 (15 of 15 calls returned status revoked, "No email was sent"). Re-read on the first and last record: paid grant revoked, *In-House Enrollment* still active, course access to The Legacy Blueprint still present.

## Open items (awaiting owner decision)
1. ~~Revoke the paid-offer grant on the 15.~~ Done 2026-12-23.
2. Subscription status: keep it only if consent is documented. Otherwise the owner decides whether to unsubscribe them (Claude doesn't change it without approval).
3. Full names: last names need to move from the custom field into the contact name, in Kajabi admin or with a careful re-import.
4. Still waiting: Keilin Sutton (email to confirm), David Jones Sr. and Terrel Pitchford (no email), 9 more students (go-ahead).
