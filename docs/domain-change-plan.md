# Domain change: taurean-mickens.mykajabi.com → www.legacywork.org

**Status (2026-12-23): switched.** The owner connected legacywork.org with Kajabi's nameservers. Kajabi now reports the site address as `https://www.legacywork.org`. All the places below were updated and re-read the same day. A course search finds 0 matches for the old address. Backup and revert table: `program/kajabi/backups/domain-switch-2026-12-23.md`.

**Browser check:** on the first try (2026-12-23) the domain didn't load because DNS was still spreading. The owner then confirmed the same day that www.legacywork.org works. This environment can't reach outside hosts, so the owner's check is the browser verification. The owner's subdomain change (Settings → Site Details) isn't confirmed either.

## Owner steps (Kajabi admin and registrar; my tools can't do these)
1. Kajabi **Settings → Domain → Use a custom domain** → `www.legacywork.org`. Add the DNS records Kajabi shows at the registrar. Forward the bare `legacywork.org` to `https://www.legacywork.org` if Kajabi's instructions say to. Then click **Verify**.
2. Kajabi **Settings → Site Details → Subdomain**: change `taurean-mickens` to a neutral name, e.g. `legacywork`, so the owner's name doesn't appear in system links either.

## Places with the old address (inventory taken 2026-12-23)

| # | Where | Live? | What changes | Approval |
|---|---|---|---|---|
| 1 | Automation **In-House: Welcome on Access Granted** (3033341), email step | Published; sends on every in-house grant | Login link | Covered: in-house, needed before enrollment |
| 2 | Lesson **Your Program & Support** (2202629746), START HERE | Published | Login address in text | Covered: in-house |
| 3 | Lesson **Claim Your Credit** (2202163865), Session Credit course | Published | Site address in text | Covered: in-house course content |
| 4 | Automation **Lead Nurture – Legacy Readiness Checklist** (1739358), 3 emails | Published (public marketing) | 1 site link (email 2), 2 checkout links (emails 5 and 6) | **Approved 2026-12-23** (links only) |
| 5 | Offer **The Legacy Blueprint** (2151535227), thank-you message | Published (public sales) | Login link, add-on checkout link | **Approved 2026-12-23** (links only) |
| 6 | Draft automations: Buyer Welcome (1739359, 1739360) | Drafts, don't send | Check and update if they contain it | Draft only |
| 7 | Repo docs and marketing kit (`docs/*.md`, `marketing/*.md`) | n/a | Old address | n/a |

Not yet checked: website page and theme content, navigation links, forms. These usually use relative links. I'll scan them before the switch.

## After the switch
- Check that `https://www.legacywork.org` and `/login` open, and that https works.
- Update rows 1–6. The owner approved rows 4–5 on 2026-12-23, for the address only: no wording, price or checkout changes. Re-read each one to confirm the new link.
- Search the courses again for `taurean-mickens`: it should find 0.
- Then enroll the first 15 students.
