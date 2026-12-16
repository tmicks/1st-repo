# Legacy Work: site completion status

Updated 2026-12-16. Covers everything except the 93 lesson photos (see `docs/lesson-image-prompts.md`).

## Done and checked through the Kajabi connection

| Item | What changed | How it was checked |
|---|---|---|
| Student Library page | Kajabi sample text ("All The Tools You Need…", Lorem ipsum, blank button) replaced with a Legacy Work welcome. Heading "My Products" changed to "My Courses". | Change saved |
| Empty "Offer Collection A / B" boxes on the Library page | Hidden (not deleted) | Change saved |
| "Example Announcement" with filler text | Hidden (not deleted) | Change saved |
| Member Directory (students could see each other) | Turned off site-wide | Read back: `member_directory_disabled = true` |
| Student menu link "Member Directory" | Renamed **Get Support**, now goes to /contact. The link was not deleted. | Read back |
| Lesson comments | A course-wide hide was tried; Demo Student still saw the comment box, so it was undone. 75 lessons must be set to Hidden by hand (`docs/lesson-comments-remaining.md`). | Read back; checked visually by the owner |
| "Your Program & Support" lesson | Removed "Lesson comments may be visible…"; added "use Get Support in the menu" and a line on keeping personal details private | Read back by search |
| Course placeholder scan | Searched all lessons for "lorem", "TBD" and "coming soon" | No matches |

## Please check (2 minutes, logged in as Demo Student)

1. Open **Financial Intelligence Assessment**. It still has comments set to Visible in its own settings.
   - **No comment box at the bottom:** the theme-wide hide works, so you don't need to change the other 75 lessons.
   - **A comment box is there:** the theme setting doesn't apply to lessons, so the per-lesson steps in `docs/lesson-comment-change-list.md` are still needed.
2. Open the student menu. "Member Directory" should be gone, and **Get Support** should open the Contact page.
3. Open the **Library** page and check the new welcome.

## Only you can do these (the connection has no tool for them)

| Item | Where in Kajabi |
|---|---|
| Site name shows as **"Legacywork"** (browser tab and Kajabi emails). Change it to **Legacy Work**. | Settings → Site Details → Site Title |
| Instructor name and bio are blank (optional) | Settings → Site Details |
| Paste the general access email (text in `docs/demo-student-test-action-sheet.md`) | Settings → Emails → Member Access / Welcome email |
| Build the 12 knowledge-check quizzes (80%, unlimited retakes) | Course → each Knowledge Check lesson → Add Assessment (questions in `docs/knowledge-check-quiz-setup.md`) |
| Reconnect Kajabi with the "List and add account users" permission | Kajabi connector settings, signed in as Owner/Admin |
| Confirm that someone reads thinklegacy.info@gmail.com (support and reply-to inbox) | — |
| Approve the first cohort list | Send it to Claude when ready |

## Left alone on purpose

- Public pages, offers, pricing and checkout: no changes.
- Lead Nurture automation: still running, as you decided.
- Contacts' email subscription statuses: not changed. Automation emails to hand-entered contacts may be skipped; staff give the welcome walkthrough in person.
- Extra test contact thinklegacy.info@gmail.com: still has In-House access and the LW Test Account tag.
