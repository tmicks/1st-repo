# Legacy Work: site completion status

Updated 2026-12-16. Covers everything except the 93 lesson photos (see `docs/lesson-image-prompts.md`).

## Done through the Kajabi connection

| Item | What changed | How it was checked |
|---|---|---|
| Student Library page | Kajabi sample text ("All The Tools You Need…", Lorem ipsum, blank button) replaced with a Legacy Work welcome. Heading "My Products" changed to "My Courses". | Change saved |
| Empty "Offer Collection A / B" boxes on the Library page | Hidden (not deleted) | Change saved |
| "Example Announcement" with filler text | Hidden (not deleted) | Change saved |
| Member Directory (students could see each other) | Turned off site-wide | Read back: `member_directory_disabled = true` |
| Student menu link "Member Directory" | Renamed **Get Support**, now goes to /contact. The link was not deleted. | Read back |
| "Your Program & Support" lesson | Removed "Lesson comments may be visible…"; added "use Get Support in the menu" and a line on keeping personal details private | Read back by search |
| Module descriptions (6 modules, 15 submodules) | Short descriptions added; they were empty | Kajabi confirmed all 21 updated. Structure re-read: 93 lessons, same titles and order, all published. |
| Course placeholder scan | Searched all lessons for "lorem", "TBD" and "coming soon" | No matches |

## Still open

### Lesson comments: 75 of 93 still Visible (owner will finish later)

- **Tried, and didn't work:**
  - Hiding the course theme's comments section (undone).
  - A bulk or course-level option in Kajabi. Lessons still read Visible, and Demo Student still sees the comment box.
- **What works:** each lesson set to **Hidden** and **saved** one by one. The first 18 were done this way and read back as Hidden.
- **Steps:**
  1. Test **Financial Intelligence Assessment** first: https://app.kajabi.com/admin/posts/2201899238/edit
  2. Ask Claude to read it back and confirm the change saved.
  3. Do the other 74 using `docs/lesson-comments-remaining.md`.
  4. Ask Claude to check all 93.
- **Until then,** students on those 75 lessons can see a comment box. The lessons already warn students not to post personal details, and staff should remind them in person.

### Only the owner can do these (the connection has no tool for them)

| Item | Where in Kajabi |
|---|---|
| ✅ Done 2026-12-17: the site title was changed from "Legacywork" to **"LegacyWork"**, read back from Kajabi. The owner chose to keep it without a space. | Settings → Site Details → Site Title |
| Instructor name and bio are blank (optional) | Settings → Site Details |
| ✅ Done 2026-12-17 (owner reported): the general access email was pasted and saved. Kajabi's built-in emails can't be read through the API, so this isn't verified from here. Check it the next time access is granted to a test account, or with Kajabi's test-send if available. | Settings → Emails → Member Access / Welcome email |
| ✅ Done 2026-12-17: 12 knowledge-check quizzes, 3 questions each, 100% to pass, unlimited retakes, each added as a new item after its Knowledge Check lesson. See `quizzes/kajabi-build-status.md`. | Course outline → Add content → Quiz |
| ⏸️ Skipped 2026-12-17 by the owner: reconnect Kajabi with the "List and add account users" permission. The staff audit wasn't done. Staff roles can be checked any time under Kajabi Settings → Users. | Kajabi connector settings, signed in as Owner/Admin |
| ✅ Confirmed 2026-12-17 by the owner: the support and reply-to inbox (thinklegacy.info@gmail.com) is monitored. | — |
| 93 lesson photos | Make them with `docs/lesson-image-prompts.md`, upload to the Media Library, then ask Claude to attach them |
| Approve the first cohort list | Send it to Claude when ready |

## Left alone on purpose

- Public pages, offers, pricing and checkout: no changes.
- Lead Nurture automation: still running, as the owner decided.
- Contacts' email subscription statuses: not changed. Automation emails to hand-entered contacts may be skipped; staff give the welcome walkthrough in person.
- Extra test contact thinklegacy.info@gmail.com: still has In-House access and the LW Test Account tag.
