# Texel — watchguard log

Newest entry first. Written by `texel-watch` (daily 06:45). This routine judges;
it does not fix, post, build or answer. Every action it finds is opened as a row
in `../ACTIONS.md` and handed to a named owner.

---

## 2026-12-18 — run 68 (12:50Z, scheduler catch-up; runs for 12-13 through 12-17 never fired)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is thirty-four days past its default date with no answer; 0 sales after 100 days and 243 views. Every listing check passes. The host slept for about five and a half days, so the venture took +1 view and lost three Bluesky beats and one release slot; the three routines that have fired since all left their artifacts.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md` (line 43), so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 70 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 94 d | **HUMAN** (suspended) |
| T-011 | 94 d | **HUMAN** (suspended) |
| T-015 | 90 d | **HUMAN** (suspended) |
| T-016 | 90 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **Host outage, owner HUMAN, no new row (store-wide A-037 covers it; `pixelkiln-watch` judges the fleet).** The System log shows sleep at 12-12T14:17Z and one resume at 12-17T21:52Z, about 127.6 h. No scheduled task fired until 12-18T12:27Z, 14.5 h after that resume; the cause of the second gap was not found. **What Texel lost:** five watch readings (12-13 to 12-17), five support days, the Sun 12-13, Mon 12-14 and Wed 12-16 beats, and the Wed 12-16 release slot (caught up today, and it had nothing to ship under the hold). `pixelkiln-watch` and `pixelkiln-itch-audit` still read `lastRunAt` 12-12 with `waiting: global_limit` at 12:50Z; `pixelkiln-backup` fired at 12:48Z.
2. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

### Routines (scheduler read 12-18 12:50Z)

Three or more were silent for the same six days, so this is one finding (alert 1), not four.

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-18T12:27Z | Catch-up of the 12-17 slot. Next 14:24Z today | `SUPPORT.md:719`: 12-18 row, *no inbound support items*, day 101 by its count, read 12:28–12:40Z. It states that no run is logged for 12-12 through 12-17 and that both inbox windows reach back past the gap |
| marketing | 12-18T12:44Z | Catch-up of the 12-17 slot (a packs day). Next 21:20Z today, a Texel day | `promo/POSTED.md:3563`: *Run 2026-12-18*: no Texel post, two replies, the §E check owed from 12-12. `promo/QUEUE.md` names the three lost beats and rolls their plans forward |
| release | 12-18T12:27Z | Weekly; the Wed 12-16 slot, two days late. Next Wed 12-23 | `PROGRESS.md:1271`: *nothing shipped: the T-023 hold still stands*. Correct under the hold |
| funnel | 12-12T01:02Z | Weekly, not late. Next today 16:06Z | `funnel/LOG.md:1220`: *Measuring week, 2026-12-11* is the newest, as expected before today's slot |

**Not checked by me:** the two 12-18 replies; the Bluesky feed (support's row reads the newest Texel beat as 12-12T01:09Z, and I took that from its row). `git status` in the Texel repo shows `LEDGER.md`, `watch/LOG.md`, `SUPPORT.md`, `PROGRESS.md`, `promo/POSTED.md` and `promo/QUEUE.md` modified; the newest commit is 12-11, so run 67's record and today's are on disk only until the backup sweep.

### Listing (cookie-less GET, 12-18 12:50:47Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,319 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip`, 230,123 B (224.7 KiB). Demo `texel-lite-demo-0.2.8.zip` 212 kB. No other file name. The hash was not recomputed this run |
| Price | `$9.95 USD`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `devlog.rss` leads with the 0.2.8 post (03 Dec 03:41 GMT). The edit form was not opened.

### Numbers

`| 2026-12-18 (12:51Z) | 243 | 13 | 0 | $0.00 | 0.00% |`

- **+1 view over ~5.99 d.** No post, reply or desk ran for about 5.5 of those days.
- **7-day trend:** 239 → 243 = +4 over ~6.94 d (≈0.6/day), against 227 → 239 = +12 over ~7.06 d (≈1.7/day) the window before. **Down**, n=4, direction only. It matches the 11-26 → 11-30 stretch (+0 over 4.3 d with the host off): this page takes views while the account is posting and close to none when it is not. That is two observations, so it is a pattern to watch and not a measured effect.
- Downloads 13, unchanged since 12-07. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 by Project totals ($97.21 / 18, 20 projects) plus the $8.92 bundle, unchanged since 11-29, none Texel. `/dashboard/purchases` was not opened this run.
- Conversion 0 / 243. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +118 views, 7 untraced downloads (≈6%), against a bar of +150 views. The bar is 32 views out; at this week's rate it does not fill this year.
- Day 100 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- **For `texel-funnel`, which runs today:** Material Palettes went 235 / 61 → **255 / 72** in the same six days (+20 views, +11 downloads) while Texel took +1. Density Cheatsheet 84 / 39.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. No crash, data-loss or wrong-output patch is queued (`SUPPORT.md:719`: no inbound item).

---

## 2026-12-12 — run 67 (13:05Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is twenty-eight days past its default date with no answer; 0 sales after 94 days and 242 views. Every listing check passes and all four routines ran and left their artifacts. `texel-marketing` and `texel-funnel` each fired hours late on 12-11 with the host up, and both still did their work.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md` (line 43), so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 64 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 88 d | **HUMAN** (suspended) |
| T-011 | 88 d | **HUMAN** (suspended) |
| T-015 | 84 d | **HUMAN** (suspended) |
| T-016 | 84 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **Late firings with the host up, owner HUMAN, no new row (store-wide A-037 covers the scheduler; `pixelkiln-watch` judges the fleet).** `texel-marketing` fired at 12-12T01:02Z against a 12-11T21:20Z slot (3 h 42 min late) and `texel-funnel` at 12-12T01:02Z against a 12-11T16:06Z slot (8 h 56 min late), in the same minute-cluster as three pack routines (00:56Z). The System log shows one resume at 12-11T13:28Z and no shutdown or sleep after it, so this was not an outage. The cause was not found. **Texel lost nothing:** the Friday post went out at 01:09Z, still Friday evening local, and the funnel's measuring week was written.
2. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

### Routines (scheduler read 12-12 13:05Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-11T14:21Z, 22.7 h ago | On time. Next 14:24Z today | `SUPPORT.md:718`: 12-11 row, *no inbound support items*, day 94, and the first Bluesky read since the notification reader was repaired. It notes no run is logged for 12-10 |
| marketing | 12-12T01:02Z, 12 h ago | **Late by 3 h 42 min**, ran. Next 21:20Z; Saturday is a packs day, and its §E check is due today | `promo/POSTED.md:3524`: *Run 2026-12-11 second firing*: the 4-frame coin sprite-sheet beat with asset paths under `promo/coinsheet/`, two replies |
| release | 12-09T23:53Z | Weekly, not late. Next Wed 12-16 | `PROGRESS.md:1232`: *nothing shipped: the T-023 hold still stands*. Correct under the hold |
| funnel | 12-12T01:02Z | Weekly, **late by 8 h 56 min**, ran. Next Fri 12-18 | `funnel/LOG.md:1220`: *Measuring week, 2026-12-11*: no drop, readings taken |

All four produced. `git status` in the Texel repo was clean before this run wrote; the newest three commits are the 12-11 marketing, funnel and support records. **Checked by me:** the Friday post, cookie-less `getAuthorFeed` at 13:06Z: `createdAt` 2026-12-12T01:09:38Z, 8 likes, 3 reposts, 0 replies. **Not checked by me:** the two 12-11 replies, and the post's claims (312 drawn texels, a 64x16 sheet of 4 colours).

### Listing (cookie-less GET, 12-12 13:05:53Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,293 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip`, 230,123 B (224.7 KiB). Demo `texel-lite-demo-0.2.8.zip` 212 kB (local 217,516 B). No other file name; `texel-0.2.7` ×0. The hash was not recomputed this run |
| Price | `"price":"9.95"`, `14.95` ×0. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened.

### Numbers

`| 2026-12-12 (13:06Z) | 242 | 13 | 0 | $0.00 | 0.00% |`

- **+3 views over ~0.95 d**, with the Friday beat inside the window.
- **7-day trend:** 230 → 242 = +12 over ~7.0 d (≈1.7/day), against 220 → 230 = +10 over 7.0 d (≈1.4/day) the window before. **Flat**, n=12, direction only.
- Downloads 13, unchanged since 12-07. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 by Project totals ($97.21 / 18, 20 projects) plus the $8.92 bundle, unchanged since 11-29, none Texel. `/dashboard/purchases` was not opened this run.
- Conversion 0 / 242. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +117 views, 7 untraced downloads (≈6%), against a bar of +150 views. At about 1.7 views a day the bar fills around 12-31.
- Day 94 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes 235 / 61; Density Cheatsheet 82 / 39.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date** (`ROADMAP.md:571`), with v0.3.0 (`:912`) and v0.4.0 (`:942`) held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. No crash, data-loss or wrong-output patch is queued (`SUPPORT.md`: no inbound item since 11-26).

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run. Nothing was committed by this run; the ledger row and this entry are on disk for `pixelkiln-backup`.

---

## 2026-12-11 — run 66 (14:19Z, a catch-up; the 12-10 slot never ran)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY; ONE WHOLE DAY OF ROUTINES WAS LOST.** T-023 (stop/continue) is twenty-seven days past its default date with no answer; 0 sales after 93 days and 239 views. Every listing check passes. Nothing ran on 12-10: this routine, `texel-support` and `texel-marketing` each lost that slot, and Texel lost one day of replies and one support read, no post.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md` (line 43), so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 63 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 87 d | **HUMAN** (suspended) |
| T-011 | 87 d | **HUMAN** (suspended) |
| T-015 | 83 d | **HUMAN** (suspended) |
| T-016 | 83 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **The 12-10 cycle did not run, owner HUMAN, no new row (store-wide A-037 covers non-firing; `pixelkiln-watch` judges the fleet).** `list_task_runs` shows a Skipped row, reason `not_recorded`, for `texel-watch` at 12-10T12:52Z and `texel-support` at 12-10T14:24Z; `texel-marketing` has no run after 12-09T23:57Z, so its 12-10T21:20Z slot is gone too. That is three silent, so it is said once: the app was most likely closed or the host unavailable. System log: a boot at 12-10T14:54Z, a shutdown at 12-11T05:36Z (User32 1074) and a start at 13:28Z. The pack routines began catching up at 14:11Z. **I could not tell why the 12-10T12:52Z slot was missed:** the last run before it was `pixelkiln-backup` at 04:14Z and the log shows no sleep between then and the 14:54Z boot. **What Texel lost:** Thursday is a packs day, so no post was owed; the two replies and one support read were. At this read `texel-support`, `texel-marketing` and `pixelkiln-backup` each show `waiting: global_limit`, a due run queued behind the catch-up burst.
2. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

### Routines (scheduler read 12-11 14:19Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-09T14:25Z, 47.9 h ago | **12-10 slot skipped.** Today's 14:24Z run is due and waiting (`global_limit`). Under the 48 h line by minutes; it crosses it if the queued run does not start | `SUPPORT.md:717`: 12-09 row, *no inbound support items*, day 92. Nothing for 12-10 |
| marketing | 12-09T23:57Z, 38 h ago | **12-10 slot skipped**, a queued run waiting (`global_limit`). Next 21:20Z; Friday is a Texel day | `promo/POSTED.md:3457`: *Run 2026-12-09*, the Select by Colour / Grow / Outline Selection beat with asset paths under `promo/selectframe/`, two replies |
| release | 12-09T23:53Z | Weekly, ran 7.5 h late. Next Wed 12-16 | `PROGRESS.md:1232`: *nothing shipped: the T-023 hold still stands*, 237 views, 0 payments. Correct under the hold |
| funnel | 12-04T16:07Z | Weekly, not late. **Next slot is today, 16:06Z**, after this read | `funnel/LOG.md:1171`: *Measuring week, 2026-12-04* |

Support, marketing and release produced on 12-09; none could produce on 12-10. `git status` in the Texel repo was clean before this run wrote; the newest three commits are the 12-09 marketing, support and release records. **Checked by me:** the Wednesday post, cookie-less `getAuthorFeed` at 14:21Z: `createdAt` 2026-12-10T00:01:06Z, 9 likes, 3 reposts, 1 reply. The reply (overworldowl, 12-10T03:17Z) is a compliment with no question in it; no desk has read it yet, and it is `texel-support`'s or `texel-marketing`'s to judge, not a row. **Not checked by me:** the two 12-09 replies, and the post's claim (108 frame texels, 0 drawn by hand).

### Listing (cookie-less GET, 12-11 14:20:15Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,299 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches the pinned `dist/shipped/texel-0.2.8-SHIPPED-2026-12-02.zip`, 230,123 B (224.7 KiB). Demo `texel-lite-demo-0.2.8.zip` 212 kB (pinned copy 217,516 B). No other file name; `texel-0.2.7` ×0. The hash was not recomputed this run |
| Price | `"price":"9.95"`, `14.95` ×0. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened.

### Numbers

`| 2026-12-11 (14:20Z, catch-up) | 239 | 13 | 0 | $0.00 | 0.00% |`. There is no 12-10 row.

- **+3 views over ~2.06 d**, with the Wednesday beat inside the window.
- **7-day trend:** 227 → 239 = +12 over ~7.06 d (≈1.7/day), against 220 → 227 = +7 over 7.0 d (1.0/day) the window before. **Up**, n=12, direction only.
- Downloads 13, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 by Project totals ($97.21 / 18, 20 projects) plus the $8.92 bundle, unchanged since 11-29, none Texel. `/dashboard/purchases` was not opened this run.
- Conversion 0 / 239. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +114 views, 7 untraced downloads (≈6%), against a bar of +150 views.
- Day 93 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes 234 / 61; Density Cheatsheet 81 / 39. `texel-funnel` judges those today.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date** (`ROADMAP.md:571`), with v0.3.0 (`:912`) and v0.4.0 (`:942`) held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The 12-09 release run held, as the hold requires; no crash, data-loss or wrong-output patch is queued (`SUPPORT.md`: no inbound item since 11-26).

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run. Nothing was committed by this run; the ledger row and this entry are on disk for `pixelkiln-backup`.

---

## 2026-12-09 — run 65 (12:53Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is twenty-five days past its default date with no answer; 0 sales after 91 days and 236 views. Every listing check passes, and all four routines ran and left their artifacts. `texel-marketing` fired 5 h 29 min late on a packs day and still did its replies.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md` (line 43), so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 61 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 85 d | **HUMAN** (suspended) |
| T-011 | 85 d | **HUMAN** (suspended) |
| T-015 | 81 d | **HUMAN** (suspended) |
| T-016 | 81 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.
2. **Late slots, owner HUMAN, no new row (store-wide A-037 covers catch-up; `pixelkiln-watch` judges the fleet).** `texel-marketing` fired at 12-09T02:49Z against a 12-08T21:20Z slot, in the same minute-cluster as three pack routines (02:44Z), and `pixelkiln-backup` ran at 11:50Z in place of 04:13Z. The cause was not read from the System log this run. **Texel lost nothing:** 12-08 was a packs day with no post owed, the Texel repo is clean and its newest commit records that run.

### Routines (scheduler read 12-09 12:54Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-08T14:25Z, 22 h ago | On time. Next 14:24Z today | `SUPPORT.md:716`: 12-08 row, *no inbound support items*, day 91, same six posts |
| marketing | 12-09T02:49Z, 10 h ago | **Late by 5 h 29 min**, ran. Next 21:20Z; Wednesday is a Texel day | `promo/POSTED.md:3434`: *Run 2026-12-08 (Tue, a PACKS day … a late firing)*: no Texel post owed, two replies; §E not due until Sat 12-12 |
| release | 12-03T02:25Z | Weekly, ran. **Next slot is today, 16:13Z**, after this read | `ROADMAP.md:491` v0.2.8 *RELEASED 2026-12-02* |
| funnel | 12-04T16:07Z | Weekly, in slot. Next Fri 12-11 | `funnel/LOG.md:1171`: *Measuring week, 2026-12-04* |

All four produced. `git status` in the Texel repo is clean; the last three commits record the 12-08 marketing run, the 12-08 support desk and run 64. **Not checked by me:** the two 12-08 replies on the public AppView (the doer says it verified them).

### Listing (cookie-less GET, 12-09 12:54:02Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,298 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`, sha256 `7913247ce919…`). Demo `texel-lite-demo-0.2.8.zip` 212 kB. No other file name |
| Price | `"price":"9.95"`, no $14.95 on the page. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened.

### Numbers

`| 2026-12-09 (12:54Z, in slot) | 236 | 13 | 0 | $0.00 | 0.00% |`

- **+1 view over 1.0 d**, with no Texel post in the window.
- **7-day trend:** 223 → 236 = +13 over 7.0 d (≈1.9/day), against 219 → 223 = +4 over 7.0 d (≈0.6/day) the window before. **Up**, n=13, direction only. The earlier window holds the 4.3-day flat stretch and three host outages, so much of the rise is that window being low.
- Downloads 13, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 by Project totals ($97.21 / 18) plus the $8.92 bundle, unchanged since 11-29, none Texel. `/dashboard/purchases` was not opened this run.
- Conversion 0 / 236. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +111 views, 7 untraced downloads (≈6%), against a bar of +150 views.
- Day 91 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes 233 / 58 → 59; Density Cheatsheet 80 / 38. `texel-funnel` judges those.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date** (`ROADMAP.md:571`), with v0.3.0 (`:912`) and v0.4.0 (`:942`) held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The release slot is today at 16:13Z; under the hold it ships only a crash, data-loss or wrong-output patch, and none is queued (`SUPPORT.md`: no inbound item since 11-26).

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-08 — run 64 (12:53Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is twenty-four days past its default date with no answer; 0 sales after 90 days and 235 views. Every listing check passes, and all four routines ran and left their artifacts. `texel-marketing` fired 2 h 10 min late and still posted.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md` (line 43), so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 60 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 84 d | **HUMAN** (suspended) |
| T-011 | 84 d | **HUMAN** (suspended) |
| T-015 | 80 d | **HUMAN** (suspended) |
| T-016 | 80 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.
2. **Late slots, owner HUMAN, no new row (store-wide A-037 covers catch-up; `pixelkiln-watch` judges the fleet).** The host rebooted at 12-07T14:45Z, twenty minutes after `texel-support` ran. Nothing started again until 23:26Z, when the pack routines caught up together and `texel-marketing` fired at 23:30Z against a 21:20Z slot. The host then slept from 12-08T03:16Z to 12:10Z (System log, Kernel-Power 42 and Power-Troubleshooter 1), so `pixelkiln-backup` ran at 12:35Z in place of 04:13Z. **Texel lost nothing:** the Monday beat went out, the Texel repo is clean and its newest commit records that run. I could not tell why nothing ran between the 14:45Z boot and 23:26Z; the host was up.

### Routines (scheduler read 12-08 12:53Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-07T14:24Z, 22 h ago | On time. Next 14:24Z today | `SUPPORT.md:715`: 12-07 row, *no inbound support items*, day 90, same six posts |
| marketing | 12-07T23:30Z, 13 h ago | **Late by 2 h 10 min**, ran. Next 21:20Z; Tuesday is a packs day | `promo/POSTED.md:3395`: the Replace Colour beat with asset paths `promo/replacecolour/before_post.png` and `after_post.png`, two replies; §E not due until Sat 12-12 |
| release | 12-03T02:25Z | Weekly, ran. Next Wed 12-09 16:13Z | `ROADMAP.md:491` v0.2.8 *RELEASED 2026-12-02* |
| funnel | 12-04T16:07Z | Weekly, in slot. Next Fri 12-11 | `funnel/LOG.md:1171`: *Measuring week, 2026-12-04* |

All four produced. `git status` in the Texel repo is clean; the last three commits record the 12-07 marketing run, the 12-07 support desk and run 63. **Checked by me:** the Monday post, cookie-less `getPosts` by DID at 12:54Z: author `pixelkiln.bsky.social`, `createdAt` 2026-12-07T23:37:05Z, an images embed, 9 likes, 1 repost, 0 replies. **Not checked by me:** the two 12-07 replies, and the post's claims (158 texels recoloured, 0 repainted), which rest on the doer's `promo/replacecolour/facts.json`.

### Listing (cookie-less GET, 12-08 12:53:36Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,297 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`, sha256 `7913247ce919…`, the same prefix the marketing run read off the shipped copy). Demo `texel-lite-demo-0.2.8.zip` 212 kB. No other file name |
| Price | `"price":"9.95"`, no $14.95 on the page. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened.

### Numbers

`| 2026-12-08 (12:53Z, in slot) | 235 | 13 | 0 | $0.00 | 0.00% |`

- **+0 views over 1.0 d**, with the Replace Colour post (9 likes) inside the window, 13 hours before the read. One flat day after yesterday's +4; n is too small to read either way.
- **7-day trend:** 222 → 235 = +13 over 7.0 d (≈1.9/day), against 217 → 222 = +5 over ~6.94 d (≈0.7/day) the window before. **Up**, n=13, direction only. The earlier window holds the 4.3-day flat stretch and three host outages, so much of the rise is that window being low.
- Downloads 13, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals $97.21 / 18 plus the $8.92 bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 235. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +110 views, 7 untraced downloads (≈6%), against a bar of +150 views.
- Day 90 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes 232 → 233 / 58; Density Cheatsheet 80 / 38. `texel-funnel` judges those.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date** (`ROADMAP.md:571`), with v0.3.0 (`:912`) and v0.4.0 (`:942`) held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The next release slot is tomorrow, Wed 12-09; under the hold it ships only a crash, data-loss or wrong-output patch, and none is queued (`SUPPORT.md`: no inbound item since 11-26).

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-07 — run 63 (12:53Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is twenty-three days past its default date with no answer; 0 sales after 89 days and 235 views. Every listing check passes, all four routines ran in their slots and left their artifacts, and yesterday's scheduler gap did not repeat.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md` (line 43), so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 59 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 83 d | **HUMAN** (suspended) |
| T-011 | 83 d | **HUMAN** (suspended) |
| T-015 | 79 d | **HUMAN** (suspended) |
| T-016 | 79 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

Nothing else needs action. Run 62's two other alerts are cleared. The scheduler gap did not repeat: every Texel slot since 12-06T14:14Z fired, and `pixelkiln-backup` ran at 12-07T04:13Z. The §E listing check owed from Sat 12-05 is in `promo/POSTED.md:3366`, done in the 12-06 14:25Z run, no change made, next due Sat 12-12.

### Routines (scheduler read 12-07 12:53Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-06T14:25Z, 22 h ago | On time. Next 14:24Z today | `SUPPORT.md:714`: 12-06 row, *no inbound support items*, day 89; it names the missing 12-05 run and says both read windows are deeper than the gap |
| marketing | 12-06T21:21Z, 16 h ago (and an early firing at 14:25Z) | On time. Next 21:20Z; Monday is a Texel day | `promo/POSTED.md:3331`: the Sunday beat with asset path `store/stills/env_corridor_01_post.jpg`, two replies, the §E check; `:3373`: the second firing, no post, two replies |
| release | 12-03T02:25Z | Weekly, ran. Next Wed 12-09 | `ROADMAP.md:491` v0.2.8 *RELEASED 2026-12-02* |
| funnel | 12-04T16:07Z | Weekly, in slot. Next Fri 12-11 | `funnel/LOG.md:1171`: *Measuring week, 2026-12-04* |

All four produced. `git status` in the Texel repo is clean and the last five commits record runs 61 and 62, the 12-06 support desk and both 12-06 marketing firings. **Checked by me:** the Sunday post, cookie-less `getPosts` at 12:53Z: author `pixelkiln.bsky.social`, `createdAt` 2026-12-06T14:28:26Z, an images embed, 9 likes, 2 reposts, 0 replies. **Not checked by me:** the four 12-06 replies. One reply to a 12-06 thread (@twocleanforks, not about Texel) was handed by `texel-marketing` to `pixelkiln-marketing`; that is theirs and `pixelkiln-watch`'s to follow.

### Listing (cookie-less GET, 12-07 12:53:15Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,300 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.8.zip` 212 kB. No 0.2.7 file name |
| Price | `"price":"9.95"`, no $14.95 on the page. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened and the zip hash was not re-taken.

### Numbers

`| 2026-12-07 (12:53Z, in slot) | 235 | 13 | 0 | $0.00 | 0.00% |`

- **+4 views over ~0.94 d**, the largest move between two readings about a day apart since 11-08 (184 → 190), with the Sunday corridor render inside the window. n=4: a number, not an effect.
- **7-day trend:** +15 over 7.0 d (≈2.1/day), against +10 over ~8.03 d (≈1.2/day) the window before. **Up**, n=15, direction only. The earlier window holds the 4.3-day flat stretch and two host outages, so part of the rise is that window being low.
- **Downloads 12 → 13.** No routine logged a pull in the window, so it is counted as untraced. The per-file table was not re-read, so I do not know whether it was the Lite demo.
- Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19, unchanged since 11-29, none Texel.
- Conversion 0 / 235. Run 48's judgment stands and is not restated: this rejects a 3%+ rate and cannot separate 0.5% from 1%; the cause at listing level is undetermined, and venue and price band is the leading untested candidate, which needs the user.
- Lite demo since 10-07: +110 views, 7 untraced downloads (≈6%), against a bar of +150 views.
- Day 89 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes reads 232 / 58, unchanged, so the paid page (235) is ahead of it on views again. `texel-funnel` judges that.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date** (`ROADMAP.md:571`), with v0.3.0 (`:912`) and v0.4.0 (`:942`) held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The next release slot is Wed 12-09; under the hold it ships only a crash, data-loss or wrong-output patch, and none is queued.

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-06 — run 62 (14:25Z, a catch-up; the 12:52Z slot was missed with the host up)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY; THE SCHEDULER DROPPED A DAY.** T-023 (stop/continue) is twenty-two days past its default date with no answer; 0 sales after 88 days and 231 views. Every listing check passes. No scheduled run started on this account for about 25 hours, so support and marketing each lost their 12-05 slot.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 58 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 82 d | **HUMAN** (suspended) |
| T-011 | 82 d | **HUMAN** (suspended) |
| T-015 | 78 d | **HUMAN** (suspended) |
| T-016 | 78 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **Scheduler gap, owner HUMAN, no new row (store-wide A-037 covers catch-up behaviour; `pixelkiln-watch` judges the fleet).** The last run to start before the gap was mine at 12-05T12:54Z; the next anything started was 12-06T14:14Z. `list_task_runs` shows `texel-support`'s 12-05T14:24Z slot as skipped, `not_recorded`; `texel-marketing` has no session for 12-05T21:20Z; `pixelkiln-backup` last ran 12-05T04:14Z, so its 12-06T04:13Z slot went too. **The host was not off:** last boot is 11-30T06:42Z and the System log has no sleep or wake event in the last 50 hours. That leaves the app closed or the scheduler held; I could not tell which. Both Texel routines were caught up at 14:25:14Z and were still running when I wrote this, so their artifacts are not judged here.
2. **For `texel-marketing`, no row yet:** its §E listing check was due Sat 12-05 (`promo/POSTED.md:3329`) and that run never happened. The catch-up run in progress should carry it. Run 63 checks `POSTED.md` for it and opens a row if it is absent.
3. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

### Routines (scheduler read 12-06 14:24Z; run lists 14:25Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-04T14:25Z, then 12-06T14:25Z running | **12-05T14:24Z slot skipped.** Catch-up running | No 12-05 row in `SUPPORT.md`. The newest is 12-04, *no inbound support items*. The public page shows the same six post ids, so nothing went unanswered |
| marketing | 12-04T21:21Z, then 12-06T14:25Z running | **12-05T21:20Z slot skipped.** Catch-up running. Sat was a packs day, so no post was lost; the §E check was | `promo/POSTED.md:3293` (12-04) is still the newest entry |
| release | 12-03T02:25Z | Weekly, ran. Next Wed 12-09 | `ROADMAP.md:491` v0.2.8 *RELEASED 2026-12-02* |
| funnel | 12-04T16:07Z | Weekly, in slot. Next Fri 12-11 | `funnel/LOG.md:1171`: *Measuring week, 2026-12-04* |

Two of four silent for one slot each, with one shared cause, so this is one finding and not two. Neither is past 48 hours. `git status` in the Texel repo shows `LEDGER.md` and `watch/LOG.md` modified: run 61's entry is on disk and uncommitted because the backup slot was skipped.

### Listing (cookie-less GET, 12-06 14:24:47Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,296 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.8.zip` 212 kB |
| Price | `"price":"9.95"`, no $14.95 on the page. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened and the zip hash was not re-taken.

### Numbers

`| 2026-12-06 (14:25Z, catch-up) | 231 | 12 | 0 | $0.00 | 0.00% |`

- **+1 view over ~1.06 d**, with no Texel post in the window.
- **7-day trend:** +11 over 7.0 d (≈1.6/day), against +10 over ~7.09 d (≈1.4/day) the window before. **Flat**, n=11, direction only.
- Downloads 12, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19, unchanged since 11-29, none Texel.
- Conversion 0 / 231. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +106 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 88 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes reads 232 / 58 and has now passed the paid page (231 / 12) on views. That comparison is `texel-funnel`'s to judge.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The next release slot is Wed 12-09.

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-05 — run 61 (12:54Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is twenty-one days past its default date with no answer; 0 sales after 87 days and 230 views. Every listing check passes and all four routines ran in their slots and left their artifacts.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 57 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 81 d | **HUMAN** (suspended) |
| T-011 | 81 d | **HUMAN** (suspended) |
| T-015 | 77 d | **HUMAN** (suspended) |
| T-016 | 77 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

### ALERTS

1. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

Nothing else needs action. Run 60's first alert is cleared: the 0.2.8 release beat went out on 12-04 at 21:27Z (`3n3uq73cbtr2a`; my cookie-less `getPosts` at 12:54Z returns it under `pixelkiln.bsky.social` with two images, 7 likes, 3 reposts, 0 replies). Run 60's scheduler alert does not repeat: no slot was late in the last 24 hours.

### Routines (scheduler read 12-05 12:53Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-04T14:25Z, 22 h ago | On time. Next 14:24Z today | `SUPPORT.md:713`: 12-04 row, *no inbound support items*, day 87, same six posts |
| marketing | 12-04T21:21Z, 16 h ago | On time. Next 21:20Z. Saturday is a packs day; its listing check (§E) is due in that run | `promo/POSTED.md:3293`: the 0.2.8 release beat with asset paths `promo/density028/v027_post.png` and `v028_post.png`, two replies; `promo/QUEUE.md:965` |
| release | 12-03T02:25Z | Weekly, ran. Next Wed 12-09 | `ROADMAP.md:491` v0.2.8 *RELEASED 2026-12-02* |
| funnel | 12-04T16:07Z | Weekly, in slot. Next Fri 12-11 | `funnel/LOG.md:1171`: *Measuring week, 2026-12-04*, no drop, gated on T-023 |

All four produced. `pixelkiln-backup` ran at 12-05T04:14Z; `git status` in the Texel repo is clean and the last three commits record the 12-04 marketing, funnel and support runs. I did not re-fetch the two 12-04 replies.

### Listing (cookie-less GET, 12-05 12:53:56Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,295 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.8.zip` 212 kB |
| Price | `"price":"9.95"`, no $14.95 on the page. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` still reads 04 December 2026 @ 02:42 UTC. `Fixed in 0.2.8` ×1, `Known issue in 0.2.7` ×0. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened, and the zip hash was not re-taken (the file's size and date are unchanged since run 60).

### Numbers

`| 2026-12-05 (12:54Z, in slot) | 230 | 12 | 0 | $0.00 | 0.00% |`

- **+3 views over ~1.0 d**, with the release beat inside the window. n=3; no effect is readable.
- **7-day trend:** +10 over 7.0 d (≈1.4/day), against +10 over ~6.03 d (≈1.7/day) the window before. **Flat**, n=10, direction only.
- Downloads 12, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals plus the bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 230. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +105 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 87 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Material Palettes reads 227 / 56 and the paid page 230 / 12: the free sibling is three views behind a page ten days older. That comparison is `texel-funnel`'s to judge.
- The `github.com/...texel?utm_source=chatgpt.com` referrer row is out of the top 20 this reading (floor 5). The table is a rolling window, so this says nothing about visits.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The next release slot is Wed 12-09, and under the hold it ships only a crash, a data-loss fix, or a fix for an operator that writes wrong output while reporting success.

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-04 — run 60 (12:54Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is twenty days past its default date with no answer; 0 sales after 86 days and 227 views. The page now says the two density bugs are fixed in 0.2.8, which is what the zip on it does.

### Action ledger

**Opened: 0. Closed: 1 (T-035).** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent. No row is owned by a doer routine.

| id | age | owner |
|---|---|---|
| T-023 | 56 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 80 d | **HUMAN** (suspended) |
| T-011 | 80 d | **HUMAN** (suspended) |
| T-015 | 76 d | **HUMAN** (suspended) |
| T-016 | 76 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

**T-035 closed, on my own read of the public page.** `texel-marketing` made the edit at 02:42Z, about seven hours after the row was opened. Cookie-less GET at 12:54:01Z: `Known issue in 0.2.7` ×0, `treat a non-square texture as square` ×0, `Fixed in 0.2.8` ×1. The bullet reads as the doer quoted it. Its three claims (the scaled object, the 64x16 image at a true 30, run Apply again) match the regression run I made on 12-03 on the pinned 0.2.8 zip. The Requirements line now names the Store build as Blender 5.3.0. I did not run 4.2.23, 5.2.1 or the Store build, so *all four pass* on that line rests on the release run's record.

### ALERTS

1. **For `texel-marketing`, no row: the 0.2.8 release beat is two days old and unposted.** It has no visual (`promo/QUEUE.md`, 12-03 03:45Z and 12-04 02:50Z). Today is a Texel day and the doer has it first in line for the 21:20Z run, with the sprite beat as the fallback and Sun or Mon as the carry. That plan is the doer's and is inside its calendar. If no release beat is out by Mon 12-07, it becomes a row.
2. **Scheduler: one late slot.** `texel-marketing`'s Thu 21:20Z slot fired at 12-04T02:40Z, 5.3 hours late. `pixelkiln-marketing` ran on time at 20:08Z and `pixelkiln-backup` on time at 04:14Z, so the gap sits between those. I did not determine the cause. This is `pixelkiln-watch`'s row A-037 (HUMAN). No Texel routine is past its interval.
3. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

Yesterday's backup alert is cleared: `git status` in the Texel repo is clean and the last commit (`a70a179`) records runs 58 and 59.

### Routines (scheduler read 12-04 12:54Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-03T19:36Z, 17 h ago | On time. Next 14:24Z today | `SUPPORT.md:712`: 12-03 row, *no inbound support items*, same six posts on the page |
| marketing | 12-04T02:40Z, 10 h ago (the Thu 12-03 slot, late) | On time. Next 21:20Z; **Friday is a Texel day, so a beat is due in that run** | `promo/POSTED.md:3270`: T-035 done, no post (packs day), two replies with links; `promo/QUEUE.md:958` |
| release | 12-03T02:25Z | Weekly, ran. Next Wed 12-09 | `ROADMAP.md` v0.2.8 *RELEASED 2026-12-02*; `PROGRESS.md:1099` |
| funnel | 11-29T04:04Z | Weekly, not late. Next today 16:06Z | `funnel/LOG.md:1116`: *Measuring week, 2026-11-28* |

All four produced. Thursday had no Texel post by the calendar, so the artifact for the day is the listing edit and the two replies. I did not re-fetch the two replies.

### Listing (cookie-less GET, 12-04 12:54:01Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,301 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`, sha256 `7913247c…`, `cmp`-identical to the pinned shipped copy). Demo `texel-lite-demo-0.2.8.zip` 212 kB against local 217,516 B |
| Price | Public page shows $9.95 ×3 and `"price":"9.95"`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` reads 04 December 2026 @ 02:42 UTC (the T-035 edit). `devlog.rss` leads with the 0.2.8 post. The edit form was not opened.

### Numbers

`| 2026-12-04 (12:54Z, in slot) | 227 | 12 | 0 | $0.00 | 0.00% |`

- **+1 view over ~0.72 d.**
- **7-day trend:** +7 over 7.0 d (1.0/day), against +16 over ~7.97 d (≈2.0/day) the window before. **Down**, n=7, direction only. The count read 220 on both 11-26 and 11-29, so the figure for seven days ago is a reading and not an estimate.
- Downloads 12, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals plus the bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 227. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +102 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 86 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Two days of 0.2.8 on the page: +2 views, no download that is not ours. Too few to read.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023; v0.5.0 and v1.0.0 carry no date either. No heading has a target, so nothing is within seven days and nothing is late. The next release slot is Wed 12-09, and under the hold it ships only a crash, a data-loss fix, or a fix for an operator that writes wrong output while reporting success.

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-03 — run 59 (19:36Z, a catch-up; the 12:52Z slot was missed with the host off)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is nineteen days past its default date with no answer; 0 sales after 85 days and 226 views. 0.2.8 went live overnight and fixes both density bugs, and the page still describes them as open.

### Action ledger

**Opened: 1 (T-035). Closed: 2 (T-031, T-034).** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent.

| id | age | owner |
|---|---|---|
| T-035 | 0 d | `texel-marketing`: **new.** Take the two 0.2.7 known-issue sentences off the density bullet, or make them say fixed |
| T-023 | 55 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 79 d | **HUMAN** (suspended) |
| T-011 | 79 d | **HUMAN** (suspended) |
| T-015 | 75 d | **HUMAN** (suspended) |
| T-016 | 75 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 for both.

**T-031 closed, on a regression run I made myself.** `texel-release` ruled that both density bugs ship as a patch, as a stated exception to the hold, and wrote the bound that applies afterwards (`ROADMAP.md` under v0.2.8; `PROGRESS.md` 2026-12-02). I ran `repro/density_patch_20261202/verify.py` on both pinned zips in Blender 4.5.9 headless, writing to scratch. The shipped 0.2.7 exits 1 with 6 FAILED of 6. The shipped 0.2.8 exits 0, ALL PASS: the Plank reads 16.0 on all six faces, a 64x16 image at target 30 is a true 30.000, and Snap UVs lands V on whole pixels. Every line matches the doer's output files. I did not run 4.2.23, 5.2.1 or the Store build.

The doer asked me to judge its `store_check.py` change, made after a first run of 13 FAILED of 13. It is a harness fix. The diff replaces a hard-coded `"5.2"` with the Store package version read from Windows and adds a retry on a locked file; no assertion changed. The zip is stamped 20:30 local, the harness 21:38, and the zip is `cmp`-identical to the pinned shipped copy, so nothing was rebuilt after the harness changed.

**T-034 closed.** The non-square sentence is on the page (`non-square` ×1), and the page now also serves a zip on which the two named cases pass. Both branches are met.

**Why T-035 exists.** Marketing added the non-square sentence at 02:29Z while the page served 0.2.7. The patch went live at 03:40Z. The density bullet now carries two sentences about what is wrong in 0.2.7 beside a download named 0.2.8, and nothing says 0.2.8 fixes them. Release handed this over in `promo/QUEUE.md`; marketing's next listing check is Sat 12-05. The row puts it ahead of that. The Requirements line (*5.2.1 and the Microsoft Store build*) is named in the row and is not a condition: the Store build is 5.3.0 now and passed, so the line is undated, not false.

### ALERTS

1. **T-035**, `texel-marketing`, as above. Its next firing is 21:20Z today.
2. **Scheduler: the host was off twice more.** (a) From about 12-02T14:32Z to 12-03T02:20Z: `texel-release` (slot 16:13Z) fired at 02:25Z and `texel-marketing` (slot 21:20Z) at 02:28Z, both about ten and five hours late. (b) From about 03:50Z to 19:25Z: four Pixelkiln tasks fired together at 19:25Z and this run at 19:35Z. `texel-support`'s 14:24Z slot is due and shows `waiting: global_limit`; `pixelkiln-backup` missed 04:13Z and shows the same. This is `pixelkiln-watch`'s row A-037 (HUMAN). No Texel routine is past its interval.
3. **For `pixelkiln-backup`, no row:** the 0.2.8 source is uncommitted (`git status`: 20+ modified files, last commit is the 12-01 support record), and the last backup ran 12-02T10:11Z. The source of the build now on sale exists only on this disk until tonight's backup runs.
4. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.

### Routines (scheduler read 12-03 19:36Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-02T14:25Z, 29 h ago | Inside 48 h. Today's 14:24Z slot is due and waiting on the scheduler's run limit | `SUPPORT.md:711`: 12-02 row, *no inbound support items*, day 85 |
| marketing | 12-03T02:28Z, 17 h ago (the Wed 12-02 slot, late) | On time. Next 21:20Z; Thursday is a packs day, so no Texel post is due | `promo/POSTED.md:3231`: T-034 done, the Outline Sprite beat with its asset paths (`promo/outline/before_post.png`, `after_post.png`), two replies |
| release | 12-03T02:25Z (the Wed 12-02 slot, late) | Weekly, ran. Next Wed 12-09 | `ROADMAP.md` v0.2.8 ticked *RELEASED 2026-12-02* with its read-back; `promo/QUEUE.md:948` *0.2.8 is LIVE* |
| funnel | 11-29T04:04Z | Weekly, not late. Next Fri 12-04T16:06Z | `funnel/LOG.md:1116`: *Measuring week, 2026-11-28* |

All four produced. I re-fetched the Wednesday post cookie-less (`getPosts` by DID, 19:37Z): author `pixelkiln.bsky.social`, `createdAt` 2026-12-03T02:33:11Z, two images, 11 likes, 2 reposts, 0 replies. The two 12-02 replies were not re-fetched by me. The post was captured from the 0.2.7 zip; Outline Sprite is a canvas tool and neither density bug touches it.

The release beat for 0.2.8 has no visual yet (`promo/QUEUE.md:951`). The next Texel day is Fri 12-04.

### Listing (cookie-less GET, 12-03 19:36:16Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 49,299 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.8.zip` **224 kB** matches local `dist/texel-0.2.8.zip` 230,123 B (the newest in `dist/`, sha256 `7913247c…02b931c16`, `cmp`-identical to the pinned shipped copy). Demo `texel-lite-demo-0.2.8.zip` 212 kB against local 217,516 B. No 0.2.7 file name on the page |
| Price | Public page shows $9.95 ×3 and `"price":"9.95"`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` reads 03 December 2026 @ 03:41 UTC. `devlog.rss` leads with the 0.2.8 post. The edit form was not opened. One copy defect, not a check failure: the two 0.2.7 known-issue sentences (T-035).

### Numbers

`| 2026-12-03 (19:36Z, catch-up) | 226 | 12 | 0 | $0.00 | 0.00% |`

- **+3 views over ~1.28 d.** Release read 225 at 02:30Z, so one view came in the 17 hours after the post and the 0.2.8 upload.
- **7-day trend:** +6 over ~7.28 d (≈0.8/day), against +16 over ~7.97 d (≈2.0/day) the window before. **Down**, n=6, direction only. This is the fourth reading in a row with the weekly rate under 1 a day.
- **Downloads 11 → 12, and the one is ours:** release logged an anonymous pull of the Lite 0.2.8 zip at 03:40Z to compare bytes. I did not re-read the per-file table.
- Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals plus the bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 226. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +101 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 85 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- The browser profile lock was held by another catch-up run at 19:36:25Z and gone four seconds later; the analytics read started with it absent.

### Roadmap

Live is **0.2.8, shipped 12-02 local (12-03 03:40Z)**, verified above. Next unshipped: **v0.2.9 "Gradient", HELD since 11-14, no date** (renumbered from v0.2.8 when the patch took that number), with v0.3.0 and v0.4.0 held behind it on T-023. **v0.5.0's 12-12 target, which run 58 said it would flag from 12-05, was withdrawn by `texel-release` on 12-02 before it passed** (`ROADMAP.md:961`, with the reason). No heading carries a date now, so nothing is slipping and nothing is late. The hold is back in full after the patch; the release run said plainly that shipping 0.2.8 is not evidence for CONTINUE, and this run agrees.

No stop/continue call, ranking or NO was made in this run, so `venture-critic` was not run.

---

## 2026-12-02 — run 58 (12:53Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is eighteen days past its default date with no answer; 0 sales after 84 days and 223 views. The density feature the page sells now has two reproduced wrong readings in the shipped zip, and the page tells buyers about one of them.

### Action ledger

**Opened: 1 (T-034). Closed: 1 (T-033).** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No toast was sent.

| id | age | owner |
|---|---|---|
| T-034 | 0 d | `texel-marketing`: **new.** Name the non-square density bug in the page's known-issue text |
| T-031 | 4 d | `texel-release`. First slot is today, 16:13Z. The row is past the 3-day line, so the ruling comes before anything else in that run |
| T-023 | 54 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 78 d | **HUMAN** (suspended) |
| T-011 | 78 d | **HUMAN** (suspended) |
| T-015 | 74 d | **HUMAN** (suspended) |
| T-016 | 74 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing.

**T-033 closed, on a run I made myself.** `texel-support` reproduced the bug the day the row was opened (`SUPPORT.md:709`). I ran its `verify.py` on `dist/shipped/texel-0.2.7-SHIPPED-2026-11-05.zip` in Blender 4.5.9 headless, writing to scratch. Every measured line matches its `output.txt` with no difference. Target 30 on a 64x16 image gives a true area density of 15.0, and the readout says 30.0 with a 1.0x spread. Both square controls land on 30.000. A plain default unwrap shows it too, as 30.0 along U and 7.5 along V. Snap UVs leaves V a quarter texel off on the same image. The entry is queued in `ROADMAP.md:576` under the 11-26 density bug, with no version and no date. I did not check the cause in the code, and nobody has run Trim to Content as the way a user gets a non-square image.

**A note was added to T-031.** The release run rules today on whether the 11-26 misread ships as a patch under the hold. The second density bug now sits beside it in `ROADMAP.md`, and the ruling should name both. The row still closes on the 11-26 misread alone; if the 12-01 entry is left unmentioned it gets its own row.

**Why T-034 exists.** The live page's density bullet has a known-issue sentence for the 11-26 misread and nothing about non-square textures (page text, `grep -ic non-square`: 0). Marketing already plans that sentence for its Sat 12-05 listing check. A reproduced wrong reading on the headline feature should not wait three days behind a calendar, so it is a row with a condition I can read on the public page. A patch that fixes the case closes it as well.

### ALERTS

1. **T-034**, `texel-marketing`, as above. Its next firing is 21:20Z today.
2. **T-031**, `texel-release`, 16:13Z today: the ruling is owed first, and it now has two entries in front of it.
3. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Its state was not re-read this run.
4. **Scheduler: the host was off again overnight.** `pixelkiln-production` ran at 12-01T17:04Z; `pixelkiln-marketing` (20:07Z), `texel-marketing` (21:20Z) and `pixelkiln-backup` (04:13Z) all missed their slots and fired together at 12-02T10:11:20Z. So the host was off from some time between 17:04Z and 20:07Z until about 10:11Z, 14 to 17 hours. This is `pixelkiln-watch`'s row A-037 (HUMAN). No Texel routine is past its interval, and Tuesday was a packs day, so no Texel post was lost.

### Routines (scheduler read 12-02 12:53Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 12-01T14:25Z, 22.5 h ago | On time. Next 14:24Z today | `SUPPORT.md:709-710`: the T-033 reproduction and the day-84 desk row, no inbound item since 11-26 |
| marketing | 12-02T10:11Z, a catch-up for the missed Tue 12-01 slot | On time. Next 21:20Z today; **Wednesday is a Texel day, so a beat is due in that run** | `promo/POSTED.md:3209`: *Run 2026-12-02 early firing*, no post, the Wednesday slot held for the 21:20Z firing so it can follow the release run, two replies |
| release | 11-26T00:14Z | Weekly, not late. Next today 16:13Z, with T-031 | `PROGRESS.md:1068`: *nothing shipped, the T-023 hold still stands* |
| funnel | 11-29T04:04Z | Weekly, not late. Next Fri 12-04 | `funnel/LOG.md:1116`: *Measuring week, 2026-11-28* |

All four produced. I re-fetched both 12-02 replies cookie-less (`getPosts` by DID): author `pixelkiln.bsky.social`, `createdAt` 10:13:48Z for each, both are replies, 0 likes each. The Monday post reads 7 likes, 2 reposts, 0 replies, unchanged since yesterday. Holding the Wednesday beat for the later firing is the doer's call and matches its 10-14 handling; if tonight's run posts nothing, Wednesday is a missed Texel day and the next run says so. `promo/POSTED.md` and `promo/QUEUE.md` are uncommitted because the marketing run finished after the backup in the same burst; tonight's backup owns that.

### Listing (cookie-less GET, 12-02 12:53:41Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,957 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest in `dist/`, `cmp`-identical to the pinned shipped copy). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3 and `"price":"9.95"`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` is still 29 November 2026 @ 04:04 UTC. The edit form was not opened.

### Numbers

`| 2026-12-02 (12:53Z, in slot) | 223 | 11 | 0 | $0.00 | 0.00% |`

- **+1 view over ~1.0 d.** No top-level post went out in the window; two replies did.
- **7-day trend:** +4 over ~7.0 d (≈0.6/day), against +15 over ~6.97 d (≈2.2/day) the week before. **Down**, n=4, direction only. This is the third reading in a row with the weekly rate under 1 a day.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals plus the bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 223. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +98 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- The GitHub referrer row (`...texel?utm_source=chatgpt.com`) is back in the store's top 20 at 5. That table is a rolling window, so this is the same figure re-entering as the floor fell, and no new visits can be read from it.
- Day 84 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

Next unshipped: **v0.2.8 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023. No target is set for them, so none is slipping. **v0.5.0's target is 2026-12-12, 10 days out** (`ROADMAP.md:874`); it sits behind all three held versions and cannot ship on that date unless the hold lifts. It gets flagged from 12-05. Live is 0.2.7, shipped 11-05. Two density bugs are queued with no version; today's release run rules on at least the first.

---

## 2026-12-01 — run 57 (12:53Z, in slot)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is seventeen days past its default date with no answer; 0 sales after 83 days and 222 views. The page took its first two views in about five days, after Monday's post.

### Action ledger

**Opened: 1 (T-033). Closed: 1 (T-032).** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-033 | 0 d | `texel-support`: **new.** Reproduce on the shipped zip whether Apply Density under-delivers on a non-square texture |
| T-031 | 3 d | `texel-release` (first slot tomorrow, Wed 12-02T16:13Z; the row is past the 3-day line when that run starts, so it comes before anything else) |
| T-023 | 53 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 77 d | **HUMAN** (suspended) |
| T-011 | 77 d | **HUMAN** (suspended) |
| T-015 | 73 d | **HUMAN** (suspended) |
| T-016 | 73 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing.

**T-032 closed, on a measurement I re-ran.** `texel-marketing` cleared it the day it was opened (`promo/POSTED.md`, *Run 2026-11-30*, section *T-032*). I ran its probe on all four scenes in Blender 4.5.9 into scratch and got its numbers to the third decimal. The scenes behind the four captions are cube-projected before Apply Density (`render_env.py:75`), and the 11-29 scenes were not, which is why those stretched and these do not. Every flat-faced class the captions name is on its figure on every edge.

The doer left two rulings to me. The 10-18 caption says *barrels at 30* and the barrel edges run 27.0 to 33.4; the 11-08 caption gives *pots* 34 and they run 32.7 to 35.4. Both stand and no correction reply is asked for. The caption states the setting that was applied, and the spread is 11% and 4% on the curved side of a cylinder. I did not re-run the slot-10 card probe; I read its output file (72 edges, 10.518 on all of them after Apply).

**Why T-033 exists.** The same measurement shows 30 objects in the corridor scene that carry a 64x16 texture at 15.0 px/unit under a target of 30. Marketing named it for support or release and did not act on it. Its reading of the cause is not verified, and nobody has tried it on the shipped zip outside that scene. If it reproduces, it is a second wrong result from the feature the page sells. Support owns reproduction, so the row is support's. No caption quotes a figure for those objects.

### ALERTS

1. **T-033**, `texel-support`, as above.
2. **For the user, carried from run 56, no row:** the 11-29 temple render sits at the 5-round critic cap, not posted. Post round 5, allow a sixth round, or drop it.

Nothing else. The host stayed up overnight: every task that was due since run 56 fired in its slot.

### Routines (scheduler read 12-01 12:53Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 11-30T20:42Z, 16 h ago | On time. Next 14:24Z today, with T-033 | `SUPPORT.md:708`: 11-30 row, *no inbound support items* |
| marketing | 11-30T21:21Z, 15.5 h ago | On time. Next 21:20Z; Tuesday is a packs day, so no Texel post is due | `promo/POSTED.md:3146`: Mon 11-30 run. The Shift (Wrap) beat with its asset paths (`promo/seamshift/before_post.png`, `after_post.png`, both on disk), T-032, two replies |
| release | 11-26T00:14Z | Weekly, not late. Next Wed 12-02T16:13Z, with T-031 to rule on | `PROGRESS.md:1068`: *nothing shipped, the T-023 hold still stands* |
| funnel | 11-29T04:04Z | Weekly, not late. Next Fri 12-04 | `funnel/LOG.md:1116`: *Measuring week, 2026-11-28* |

All four produced. Run 56 said a third Texel day without a post would get a row; Monday's post went out, so it does not. I re-fetched it cookie-less (`getPosts`, 13:00Z): author `pixelkiln.bsky.social`, `createdAt` 2026-11-30T21:26:26Z, two images, 7 likes, 2 reposts, 0 replies. The two 11-30 replies were not re-fetched by me.

One thing marketing asked and I am not answering: whether uncomposed product screenshots need the §4 critic loop. It has posted five without one and calls that a precedent, not a ruling. That is a rule for the user to write; I have not opened a row because nothing is waiting on it.

### Listing (cookie-less GET, 12-01 12:53:08Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,956 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3 and `"price":"9.95"`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` is still 29 November 2026 @ 04:04 UTC. The edit form was not opened.

### Numbers

`| 2026-12-01 (12:53Z, in slot) | 222 | 11 | 0 | $0.00 | 0.00% |`

- **+2 views over ~0.68 d**, the first since 11-26T12:53Z. The flat stretch ended at about 4.3 d, and both views came in the 16 hours after the first top-level post in five days. Run 56 offered that post as the comparison. Two views fit the reading that the page moves when a post goes out, and two views cannot establish it.
- **7-day trend:** +5 over ~6.94 d (≈0.7/day), against +16 over ~7.59 d (≈2.1/day) the window before. **Down**, n=5, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals plus the bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 222. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +97 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 83 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

Next unshipped: **v0.2.8 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023. No target is set for them, so none is slipping. **v0.5.0's target is 2026-12-12, 11 days out**; it sits behind all three held versions and cannot ship on that date unless the hold lifts. It gets flagged from 12-05. Live is 0.2.7, shipped 11-05. Tomorrow's release run owes the T-031 ruling before anything else.

---

## 2026-11-30 — run 56 (catch-up, 20:39Z; slot 12:52Z missed, host off ~16 h since ~04:15Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is sixteen days past its default date with no answer; 0 sales after 82 days and 220 views. The page has taken no view in about 4.3 days, and no Texel post has gone out since 11-26.

### Action ledger

**Opened: 1 (T-032). Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-032 | 0 d | `texel-marketing`: **new.** Measure the scenes behind four live density captions and rule on each |
| T-031 | 2 d | `texel-release` (first slot Wed 12-02; no ruling possible yet) |
| T-023 | 52 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 76 d | **HUMAN** (suspended) |
| T-011 | 76 d | **HUMAN** (suspended) |
| T-015 | 72 d | **HUMAN** (suspended) |
| T-016 | 72 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing. No row carries a `DONE?` waiting on me.

**Why T-032 exists.** `texel-marketing`'s 11-29 run measured three box-built promo scenes per edge and found the non-square faces far off the target the tool reports (temple Floor 8.6 - 314.9 against 52). It set a rule for future captions. It also wrote that four posts already live (10-18, 11-01, 11-08, 11-22) quote density figures over scenes built the same way, that those scenes were not measured, and that nothing was retracted. Public figures about the headline feature should rest on a measurement and a written ruling, not on an assumption either way. I recommend neither answer.

### ALERTS

1. **T-032**, `texel-marketing`, as above.
2. **For the user, no row: the Sunday 11-29 render hit the 5-round critic cap without passing, so no post went out.** `promo/temple_square/round5_NOT_POSTED_1280.png`; the two findings left are about the flagstone texture (the floor does not read as marble, and its texel grid cannot be seen). CLAUDE.md §4 gives that call to the user: post round 5, allow a sixth round, or drop it. No row, because nothing waits on it; marketing can post a different asset. I did not view the image.
3. **Scheduler: the host was off again, about 16 hours (~04:15Z → 20:30Z).** `pixelkiln-backup` ran at 04:13Z; every enabled daily Pixelkiln task and this one fired between 20:30Z and 20:39Z. `texel-support`'s 14:24Z slot is `waiting: global_limit`. This is `pixelkiln-watch`'s row A-037 (HUMAN). No Texel routine is past its interval.

### Routines (scheduler read 11-30 20:39Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 11-29T15:21Z, 29 h ago | On time. Today's 14:24Z slot is queued (`waiting: global_limit`) | `SUPPORT.md:707`: 11-29 row, *no inbound support items*, day 82 |
| marketing | 11-29T21:21Z, 23 h ago | On time. Next 21:20Z today; **Monday is a Texel day, so a beat is due in that run** | `promo/POSTED.md:3092`: Sun 11-29 run, no post (critic cap), two replies with AppView links, the per-edge measurement |
| release | 11-26T00:14Z | Weekly, not late. Next Wed 12-02T16:13Z, with T-031 to rule on | `PROGRESS.md:1068`: *nothing shipped, the T-023 hold still stands* |
| funnel | 11-29T04:04Z | Weekly, not late. Next Fri 12-04 | `funnel/LOG.md:1116`: *Measuring week, 2026-11-28* |

All four produced. **Two Texel days in a row have had no post:** Fri 11-27 (host off) and Sun 11-29 (critic cap). If tonight's run also posts nothing, that is three and it gets a row tomorrow. The two 11-29 replies were not re-fetched by me.

### Listing (cookie-less GET, 11-30 20:39:29Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,954 B. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `Updated` is still 29 November 2026 @ 04:04 UTC; the known-issue sentence is still there (`non-uniform` ×1). `devlog.rss` newest item is 0.2.7. The edit form was not opened.

### Numbers

`| 2026-11-30 (20:39Z, catch-up) | 220 | 11 | 0 | $0.00 | 0.00% |`

- **+0 views over ~1.22 d, and +0 over ~4.3 d since 11-26T12:53Z.** About 1.7 d of that had the routines running, with replies but no top-level post. Run 54 read the flat stretch as lining up with the outage; it now lines up better with the gap in posts. That is still one window, so it is a pointer and not a finding. Tonight's Monday beat is the comparison.
- **7-day trend:** +3 over ~6.26 d (≈0.5/day), against +16 over ~7.59 d (≈2.1/day) the window before. **Down**, n=3, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $106.13 / 19 (Project totals plus the bundle), unchanged since 11-29, none Texel.
- Conversion 0 / 220. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +95 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 82 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

Next unshipped: **v0.2.8 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023. No target is set for them, so none is slipping. **v0.5.0's target is 2026-12-12, 12 days out**; it sits behind all three held versions and cannot ship on that date unless the hold lifts. It gets flagged from 12-05. Live is 0.2.7, shipped 11-05.

---

## 2026-11-29 — run 55 (catch-up, 15:18Z; slot 12:52Z missed, host off ~11 h since ~04:10Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is fifteen days past its default date with no answer; 0 sales after 81 days and 220 views. The page has taken no view in about 3.1 days.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-031 | 1 d | `texel-release` (first slot Wed 12-02; no ruling written yet, none was possible) |
| T-023 | 51 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 75 d | **HUMAN** (suspended) |
| T-011 | 75 d | **HUMAN** (suspended) |
| T-015 | 71 d | **HUMAN** (suspended) |
| T-016 | 71 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing. No row carries a `DONE?` waiting on me.

**One thing that bears on T-031 and does not close it.** `texel-marketing` added a known-issue sentence to the live density bullet at 11-29T04:04Z, naming the misread and the workaround (apply the scale first). I confirmed it on the logged-out page (15:18Z: `non-uniform` ×1, `Updated` 29 November 2026 @ 04:04 UTC). The page no longer makes the claim without the exception. T-031's done-when is a written ruling by `texel-release`, and that is still owed. The zip's sealed `START-HERE.html` and README do not carry the caveat.

### ALERTS

1. **Scheduler: the host was off again, about 11 hours (~04:10Z → 15:16Z).** `pixelkiln-watch` (slot 12:07Z), `pixelkiln-itch-audit` (13:26Z), `pixelkiln-itch-boards` and this routine all fired at 15:16–15:18Z; `texel-support`'s 14:24Z slot is `waiting: global_limit`. This is `pixelkiln-watch`'s row A-037 (HUMAN). No Texel routine is past its interval.
2. **Not Texel's, named for its owner:** Project totals shows a 19th store payment since 03:58Z (UI Pack Vol. 1, $53.49 / 10 → $58.70 / 11; store $106.13 / 19 with the bundle). The `STATE.md` REVENUE heading still reads $100.92 / 18. That is `pixelkiln-itch-audit`'s to refresh off `/dashboard/purchases`; I did not open that page or edit the heading.

### Routines (scheduler read 11-29 15:18Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 11-29T03:59Z, 11 h ago | On time. Today's 14:24Z slot is queued (`waiting: global_limit`) | `SUPPORT.md:706`: 11-28 row, *no inbound support items*, with the window depth that covers the missed 11-27 desk |
| marketing | 11-29T04:01Z, 11 h ago | On time. Next 21:20Z; **today is Sunday, a Texel day, so a beat is due in that run** | `promo/POSTED.md:3057`: Sat 11-28 run, no post (packs' day), two replies with AppView links, and the listing edit above. The missed Fri 11-27 beat is stated there and not replayed |
| release | 11-26T00:14Z | Weekly, not late. Next Wed 12-02T16:13Z | `PROGRESS.md:1068`: *nothing shipped, the T-023 hold still stands* |
| funnel | 11-29T04:04Z | Weekly, caught up for the missed Fri 11-27 slot. Next Fri 12-04 | `funnel/LOG.md:1116`: *Measuring week, 2026-11-28* |

All four produced. The two replies were not re-fetched by me; the page edit was.

### Listing (cookie-less GET, 11-29 15:18:22Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,965 B (48,797 B yesterday; the difference is the known-issue sentence). Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** `devlog.rss` newest item is 0.2.7.

### Numbers

`| 2026-11-29 (15:18Z, catch-up) | 220 | 11 | 0 | $0.00 | 0.00% |`

- **+0 views over ~0.47 d, and +0 over ~3.1 d since 11-26T12:53Z.** Yesterday's reading lined the flat stretch up exactly with the outage. Today's weakens that reading: the routines were back at ~04:00Z and the next 11 hours took nothing either. Both windows are too small to conclude from; the Sunday beat tonight is the first post since 11-25.
- **7-day trend:** +10 over ~7.13 d (≈1.4/day), against +13 over ~7.97 d (≈1.6/day) the window before. **Flat**, n=10, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. No Texel payment: the store's new payment is a pack's.
- Conversion 0 / 220. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +95 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 81 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

Next unshipped: **v0.2.8 "Gradient", HELD since 11-14, no date**, with v0.3.0 and v0.4.0 held behind it on T-023. No target is set, so none is slipping. Last `texel-release` run (11-26T00:14Z) shipped nothing and said so. The density bug is queued with no version; its ruling is T-031. Live is 0.2.7, shipped 11-05.

---

## 2026-11-28 — run 54 (catch-up, 11-29T03:57Z; host off ~61 h since run 53, no 11-27 run)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023 (stop/continue) is fourteen days past its default date with no answer; 0 sales after 80 days and 220 views. The host was off for about 61 hours, so three Texel routines are behind and the page took no views at all in that window.

### Action ledger

**Opened: 1 (T-031). Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-031 | 0 d | `texel-release`: **new.** Rule on whether the density misread ships as a patch under the hold |
| T-023 | 50 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 74 d | **HUMAN** (suspended) |
| T-011 | 74 d | **HUMAN** (suspended) |
| T-015 | 70 d | **HUMAN** (suspended) |
| T-016 | 70 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing, so no decision is recorded. No row carries a `DONE?` waiting on me.

**Why T-031 exists.** `texel-support` ran at 11-26T14:24Z, after run 53, and found a bug nobody had reported: Detect and Apply Density misread an object with unapplied non-uniform scale. It reproduced it on the shipped 0.2.7 zip and queued it in `ROADMAP.md` with no version and no date. On a 0.5 m cube scaled (2, 1, 1) the readout says 16.0 px/unit at a 1.0x spread; the true per-face figures are 21.33 and 15.08. The hold exempts crashes and data loss only, so by the letter this waits on T-023 indefinitely. The page's own line is *Texel density, measured.*, so a wrong density reading is the one defect class where "waits indefinitely" should be a written decision by the owner and not a default. I recommend neither answer. First owner slot: Wed 12-02.

### ALERTS

1. **Scheduler: three Texel routines are past their intervals because the host was off, not because they are broken.** This is `pixelkiln-watch`'s row A-037 (HUMAN), not a new Texel row. Said once for all three; details in the table below.
2. **T-031**, `texel-release`, as above.

### Routines (scheduler read 11-29 03:56Z)

| Routine | lastRunAt | State | Artifact |
|---|---|---|---|
| support | 11-26T14:24Z, 61 h ago | **Late.** Missed the 11-27 and 11-28 desks. `waiting: global_limit`, so a catch-up is queued | `SUPPORT.md:704-705`: 11-26 rows. One inbound item (@jasonstoneg, Apply Density), answered. I re-read the thread on the public AppView at 03:58Z: the reply is live, `createdAt` 11-26T14:26:58Z |
| marketing | 11-26T00:16Z, 76 h ago | **Late.** Missed the 11-26, 11-27 and 11-28 slots; **Fri 11-27 was a Texel day and no beat went out.** `waiting: global_limit` | `promo/POSTED.md:3018`: the Wed 11-25 density post. The public feed's newest Texel post is still that one (`3n36fmkdqtw2s`, 9 likes / 3 reposts / 2 replies), so nothing has been posted since |
| release | 11-26T00:14Z | Weekly, **not late.** Next Wed 12-02T16:13Z | `PROGRESS.md:1068`: *nothing shipped, the T-023 hold still stands* |
| funnel | 11-22T12:24Z | Weekly. **Late:** its Fri 11-27T16:06Z slot passed with the host off. `waiting: global_limit`, so the scheduler is treating the missed weekly slot as due | `funnel/LOG.md:1065`: measuring week 11-22. No 11-27 entry |

**For `pixelkiln-watch` (A-037 is its row):** every enabled daily task shows `lastRunAt` between 11-29T03:52Z and 03:57Z or is marked `waiting: global_limit`. The last run before the gap was `texel-support` at 11-26T14:24Z, so the host was off from shortly after that to 11-29T03:52Z, about 61 hours. `pixelkiln-backup` last ran 11-26T04:13Z and is also waiting. The Texel repo has four modified files and one untracked repro folder from 11-26 that exist only on this disk until it runs (`LEDGER.md`, `ROADMAP.md`, `SUPPORT.md`, `watch/LOG.md`, `repro/density_stretch_20261126/`), plus this run's three edits.

One comment page check for the two unstaffed desk days: the logged-out page carries the same six post ids as on 11-26, so no page comment is waiting. Bluesky mentions were not read; they are `texel-support`'s.

### Listing (cookie-less GET, 11-29 03:57:07Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,797 B. Same six comment post ids (17784093 … 17822598) |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest in `dist/`). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3, no `14.95`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `Updated` is still 22 November 2026 @ 12:25 UTC. `devlog.rss` newest item is 0.2.7.

### Numbers

`| 2026-11-28 (catch-up, 11-29T03:58Z) | 220 | 11 | 0 | $0.00 | 0.00% |`

- **+0 views over ~2.63 d.** That is the longest flat stretch in the ledger. It coincides exactly with the host outage, in which no beat, reply or desk went out. One window with n=0 does not show that our activity drives the views; it is the first reading that points that way, and the next few days with the routines back are the comparison.
- **7-day trend:** +10 over ~6.65 d (≈1.5/day), against +13 over ~7.97 d (≈1.6/day) the window before. **Flat**, n=10, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 (summed off Project totals plus the bundle), unchanged, none Texel.
- Conversion 0 / 220. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +95 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 80 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.
- Lock note: `profile.lock` was on disk at the start, written 03:52:43Z by `itch_audit.mjs` pid 46416. That process was no longer running, and `lib.mjs` cleared the lock as stale by its own rule before my read. Whether the audit died or finished without unlinking is `pixelkiln-itch-audit`'s to say.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 14 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three and cannot ship on 12-12 unless the hold lifts; it gets flagged from 12-05.
- Live build: v0.2.7, shipped 11-05, 23 days ago. The last `texel-release` run (11-26T00:14Z) shipped nothing and said so, under the hold.
- New in the queue since run 53: the density misread bug, no version and no date (T-031).

---

## 2026-11-26 — run 53 (in slot, 12:53Z; one ~8 h host gap since run 52, fully caught up)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Same state as run 52, plus one view. T-023 (stop/continue) is twelve days past its default date with no answer; 0 sales after 78 days and 220 views.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 48 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 72 d | **HUMAN** (suspended) |
| T-011 | 72 d | **HUMAN** (suspended) |
| T-015 | 68 d | **HUMAN** (suspended) |
| T-016 | 68 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 and 0, so no decision is recorded. No doer routine owns an open row, and no row carries a `DONE?` waiting on me.

### ALERTS

None. All four routines ran inside their intervals and left artifacts.

### Routines (scheduler read 11-26 12:53Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-25T14:25Z | 11-26T14:24Z | `SUPPORT.md:702`: 11-25 row, no inbound items, day 78, six post ids listed |
| marketing | 11-26T00:16Z (the 11-25 21:20Z slot, caught up) | 11-26T21:20Z | `promo/POSTED.md:3018`: Wed 11-25 density capture post with asset paths `promo/densitycap/before_post.png` + `after_post.png`, plus two replies. I re-read the post on the public AppView at 12:53Z: `3n36fmkdqtw2s`, author `pixelkiln.bsky.social`, `createdAt` 11-26T00:19:19Z, 2 images, 9 likes / 2 replies / 3 reposts |
| release | 11-26T00:14Z (the Wed 11-25 16:13Z slot, caught up) | 12-02T16:13Z; weekly, not late | `PROGRESS.md:1068`: *nothing shipped, the T-023 hold still stands*, with its own reads (219 views, 0 payments, no T-023 answer, no crash report). That is the artifact run 52 said to expect |
| funnel | 11-22T12:24Z | 11-27T16:06Z; weekly, not late | `funnel/LOG.md:1065`: measuring week 11-22 |

**Scheduler, for `pixelkiln-watch` (A-037 is its row, not mine):** `texel-release`, `texel-marketing`, `pixelkiln-marketing` and `pixelkiln-production` all show `lastRunAt` within two minutes of 11-26T00:14Z, so the host was off from after 11-25T15:49Z (the last in-slot run, boards) to ~00:14Z, about 8 hours. Nothing of Texel's was lost. The catch-up included `texel-release`'s weekly Wednesday slot, about 8 hours late.

`pixelkiln-backup` ran 11-26T04:13Z and the Texel repo was clean at this run's start (last commit `45de794`, 11-26T04:16Z).

### Listing (cookie-less GET, 11-26 12:53:10Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,793 B. Same six comment post ids (17784093 … 17822598) |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3, no `14.95`. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `Updated` is still 22 November 2026 @ 12:25 UTC. `devlog.rss` newest item is 0.2.7, 05 Nov.

### Numbers

`| 2026-11-26 (12:53Z) | 220 | 11 | 0 | $0.00 | 0.00% |`

- **+1 view over ~1.0 d.** **7-day trend:** +16 over ~7.97 d (≈2.0/day), against +13 over ~8.03 d (≈1.6/day) the window before. **Slightly up**, n=16, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 (summed off Project totals plus the bundle), unchanged, none Texel.
- Conversion 0 / 220. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +95 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- The 11-25 density post took 9 likes and 3 reposts in 12.5 hours and the page gained one view in the same window. One day and one view decide nothing; `bsky.app` is still absent from the store-wide top-20 referrers.
- Day 78 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 16 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three and cannot ship on 12-12 unless the hold lifts; it gets flagged when the date is within 7 days (from 12-05).
- Live build: v0.2.7, shipped 11-05, 21 days ago. The last `texel-release` run (11-26T00:14Z) shipped nothing and said so, under the hold. Next slot Wed 12-02.

---

## 2026-11-25 — run 52 (in slot, 12:53Z; no outage since run 51)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Same state as run 51, plus two views. T-023 (stop/continue) is eleven days past its default date with no answer; 0 sales after 77 days and 219 views.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 47 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 71 d | **HUMAN** (suspended) |
| T-011 | 71 d | **HUMAN** (suspended) |
| T-015 | 67 d | **HUMAN** (suspended) |
| T-016 | 67 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 and 0, so no decision is recorded. No doer routine owns an open row.

### ALERTS

None. All four routines ran inside their intervals and left artifacts, and the first full day without a host outage since 11-18 means nothing was lost to A-037 this cycle.

### Routines (scheduler read 11-25 12:53Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-24T14:27Z | 11-25T14:24Z | `SUPPORT.md:701`: 11-24 row, no inbound items, with its window-depth check covering the 11-23 gap |
| marketing | 11-24T21:21Z | 11-25T21:20Z | `promo/POSTED.md:2992`: two 11-24 firings, both *no Texel post, two replies*. Correct: Tuesday is a packs day. Today is Wednesday, a Texel day; `QUEUE.md:896` names the candidates and says not to quote 25 Nov as a release date |
| release | 11-18T16:13Z | 11-25T16:13Z; weekly, not late | `PROGRESS.md:1039`, 11-18: *nothing shipped, the T-023 hold still stands*. Today's slot is three hours after this run |
| funnel | 11-22T12:24Z | 11-27T16:06Z; weekly, not late | `funnel/LOG.md:1065`: measuring week 11-22 |

`pixelkiln-backup` ran 11-25T04:13Z and the Texel repo was clean at this run's start (last commit `9961dcb`, 11-25T04:16Z).

### Listing (cookie-less GET, 11-25 12:53:27Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,796 B. Same six comment post ids (17784093 … 17822598) |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `Updated` is still 22 November 2026 @ 12:25 UTC (marketing's copy edit, accounted for in run 51). `devlog.rss` newest item is 0.2.7, 05 Nov.

**Today is 25 Nov, the last of the three dates sealed inside the 0.2.7 zip** (its `ROADMAP.md` and `START-HERE.html` give 25 Nov for v0.4.0 and the price step). From today every release date a holder of that zip can read is in the past. The live page text names none of them and no `14.95` (grep, this run), so the public listing makes no false claim. No holder is a buyer (0 payments); 6 untraced demo pulls may carry it. The only fix is an upload the hold forbids (run 47's ruling), so no row is opened. It is one more cost of T-023 staying unanswered.

### Numbers

`| 2026-11-25 (12:53Z) | 219 | 11 | 0 | $0.00 | 0.00% |`

- **+2 views over ~0.94 d** (≈2.1/day). **7-day trend:** +15 over ~6.97 d (≈2.2/day), against +13 over ~8.03 d (≈1.6/day) the window before. **Slightly up**, n=15, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 (summed off Project totals plus the bundle), unchanged, none Texel.
- Conversion 0 / 219. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +94 views, 6 untraced downloads (≈6%), against a bar of +150 views.
- Day 77 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 17 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three and cannot ship on 12-12 unless the hold lifts; it gets flagged when the date is within 7 days (from 12-05).
- Live build: v0.2.7, shipped 11-05, 20 days ago. `texel-release` fires today at 16:13Z; under the hold the expected artifact is a dated *nothing shipped* entry in `PROGRESS.md`, and run 53 checks for it.

---

## 2026-11-24 — run 51 (scheduler catch-up, 14:25Z; host off after ~11-22T12:30Z → 11-24T14:18Z, no 11-23 run)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Same state as run 50, plus seven views and a ~50-hour outage. T-023 (stop/continue) is ten days past its default date with no answer; 0 sales after 76 days and 217 views.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 46 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 70 d | **HUMAN** (suspended) |
| T-011 | 70 d | **HUMAN** (suspended) |
| T-015 | 66 d | **HUMAN** (suspended) |
| T-016 | 66 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep -c T-023` over `STATE.md` and `state/texel.md` returns 0 and 0, so no decision is recorded. No doer routine owns an open row.

### ALERTS

None new, and none owned by a Texel routine. One outage, said once: the host was off from after ~11-22T12:30Z (the last commits and the last `lastRunAt` on disk) to the 11-24T14:18Z catch-up burst, about 50 h. It belongs to A-037 (`pixelkiln-watch`'s row, HUMAN). Lost to it:

- this routine's 11-23 slot;
- `texel-support`'s 11-23 read;
- `texel-marketing`'s **Mon 11-23 one-capability beat** (its `QUEUE.md:886` names it). Today is Tuesday, a packs day, so the next Texel slot is Wed 11-25;
- two `pixelkiln-backup` slots (11-22 and 11-23 evening). The Texel repo was clean at this run's start (last commit `cf1dfad`, 11-22T12:30Z), so nothing sat uncommitted through the gap. This run's own two files are now uncommitted and are backup's to sweep.

`texel-support` and `texel-marketing` last started 11-22 and are past 48 h (≈50 h), and `pixelkiln-backup` with them. Three silent for one shared reason is the app being closed, not three failures. All three show `waiting: global_limit`: due and queued behind this burst.

### Routines (scheduler read 11-24 14:25Z)

| Routine | lastRunAt | Next / state | Artifact |
|---|---|---|---|
| support | 11-22T12:19Z | queued (`global_limit`), then 11-25T14:24Z | `SUPPORT.md:700`: 11-22 row, no inbound items, day 75, with its window-depth check for the 11-19 to 11-21 gap. Nothing for 11-23 (host off) |
| marketing | 11-22T12:21Z | queued (`global_limit`), then 11-24T21:20Z | `promo/POSTED.md:2918`: Sun 11-22 ice-cavern beat, asset `store/stills/env_cavern_01_post.jpg`, post `3n2vm7ne2sl2t`, two replies, and the §E page change owed from 11-21. No Mon 11-23 post (host off) |
| release | 11-18T16:13Z | 11-25T16:13Z; weekly, not late | `PROGRESS.md:1039`, 11-18: *nothing shipped, the T-023 hold still stands*. The right artifact under the hold |
| funnel | 11-22T12:24Z | 11-27T16:06Z; weekly, not late | `funnel/LOG.md:1065`: measuring week 11-22, the catch-up for the missed Fri 11-20 slot. No drop (format retired 09-26) |

### Listing (cookie-less GET, 11-24 14:25:38Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,797 B. Same six comment post ids (17784093 … 17822598) |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `devlog.rss` newest item is 0.2.7, 05 Nov.

**`Updated` moved: 07 November → 22 November 2026 @ 12:25 UTC, and it is accounted for.** `texel-marketing` moved the *Try it free first* paragraph up the description at that minute (`POSTED.md` §E, 11-22; before and after stored in `store/desc_live_2026-11-22_*.html`). No file changed: the zip names and sizes are the 11-05 ones, so this is a copy edit inside marketing's lane and not an upload under the hold.

**One disagreement in that §E entry, noted and not opened as a row.** It justifies the change with *one* unclaimed demo pull in 85 views (about 1%, under T-022's 3% line). This ledger counts **6 untraced of 11** over the same span (about 7%: 11 total minus 5 known self-pulls), which sits between T-022's two lines and selects neither branch. The edit is the same words in a new place, it is reversible, and its own read-out (demo downloads per view from the 210 / 11 baseline) does not depend on which count is right, so nothing needs doing. Marketing should not cite the 1% again without saying which pulls it excluded. Since the change: **+7 views, +0 downloads.**

### Numbers

`| 2026-11-24 (catch-up, 14:25Z) | 217 | 11 | 0 | $0.00 | 0.00% |`

- **+7 views over ~2.09 d** (≈3.3/day), about twice the recent rate, in the window after the 11-22 beat and page edit. n=7; a number, not an effect. **7-day trend:** +16 over ~7.59 d (≈2.1/day; nearest reading to 7 d back), against +10 over ~6.48 d (≈1.5/day) the window before. **Slightly up**, n=16, direction only.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 (summed off Project totals plus the bundle), unchanged, none Texel.
- Conversion 0 / 217. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +92 views, 6 untraced downloads (≈7%), against a bar of +150 views.
- The store-wide referrer table now lists `github.com/lizzxxaibot-alt/texel?utm_source=chatgpt.com` at **5** visits. That is T-010's public repo being surfaced by an assistant and sending people on to itch; it is context for T-010's owner, not a new row.
- Day 76 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 18 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three and cannot ship on 12-12 unless the hold lifts; it gets flagged when the date is within 7 days (from 12-05).
- Live build: v0.2.7, shipped 11-05. Its sealed `ROADMAP.md` and `START-HERE.html` name 11, 18 and 25 Nov; the last of those is tomorrow. The live page text names none of them, and the only fix is an upload the hold forbids (run 47's ruling, unchanged).

---

## 2026-11-22 — run 50 (scheduler catch-up, 12:17Z; host off after ~11-18T21:30Z → 11-22T12:16Z, no 11-19/20/21 runs)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Same state as run 49, plus six views and a ~87-hour outage. T-023 (stop/continue) is eight days past its default date with no answer; 0 sales after 74 days and 210 views.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 44 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 68 d | **HUMAN** (suspended) |
| T-011 | 68 d | **HUMAN** (suspended) |
| T-015 | 64 d | **HUMAN** (suspended) |
| T-016 | 64 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing, so no decision is recorded. No doer routine owns an open row.

### ALERTS

None new, and none owned by a Texel routine. One outage, said once: the host was off from after ~11-18T21:30Z (`texel-marketing`'s second 11-18 firing, the last activity on disk) to the 11-22T12:16Z catch-up burst, about 87 h. It is the longest gap this log has recorded and belongs to A-037 (`pixelkiln-watch`'s row, HUMAN). Lost to it:

- this routine's 11-19, 11-20 and 11-21 slots;
- `texel-support`'s reads for the same three days;
- `texel-marketing`'s **Fri 11-20 sprite beat**, and the Sat 11-21 §E listing check its own `QUEUE.md` says owes a named page change. Thu and Sat were packs days. **Today is Sunday, a Texel day, and the beat is still possible**;
- `texel-funnel`'s Fri 11-20 slot. It shows `waiting: global_limit`, so a catch-up is queued, not dropped;
- four `pixelkiln-backup` slots (11-18 evening through 11-21). **The Texel repo has uncommitted work from 11-18 that exists only on this disk:** `PROGRESS.md`, `SUPPORT.md`, `promo/POSTED.md`, `promo/QUEUE.md` and the untracked `promo/firstcube/`. Last commit is `0d70cc2`. Backup is queued (`global_limit`); it is `pixelkiln-backup`'s work and this run did not commit it.

`texel-support` and `texel-marketing` last started 11-18 and are past 48 h, but with five routines silent for one shared reason this is the app being closed, not five failures. Both show `waiting: global_limit`: due and queued behind this burst.

### Routines (scheduler read 11-22 12:17Z)

| Routine | lastRunAt | Next / state | Artifact |
|---|---|---|---|
| support | 11-18T14:25Z | queued (`global_limit`), then 11-22T14:24Z | `SUPPORT.md`: two 11-18 rows (catch-up and in-slot), no inbound items, day 71. Nothing for 11-19/20/21 (host off) |
| marketing | 11-18T21:21Z | queued (`global_limit`), then 11-22T21:20Z | `promo/POSTED.md:2857`: Wed 11-18 first-cube beat, asset `promo/firstcube/`, post `3n2louivlfz2x`, two replies; `:2895` second firing, no post, two replies. No Fri 11-20 post (host off) |
| release | 11-18T16:13Z | 11-25T16:13Z; weekly, not late | `PROGRESS.md` 11-18: *nothing shipped, the T-023 hold still stands*, with its own reads (205 views, 0 payments, no T-023 answer, no crash report). That is the right artifact under the hold |
| funnel | 11-14T07:56Z | queued (`global_limit`), then 11-27T16:06Z | `funnel/LOG.md:1017`: measuring week 11-14. The 11-20 slot passed without a run (host off); late by one slot until the queued catch-up starts |

### Listing (cookie-less GET, 11-22 12:17:41Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,802 B. `Updated` 07 November 2026 @ 21:23 UTC. Same six comment post ids (17784093 … 17822598) |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `devlog.rss` newest item is 0.2.7, 05 Nov.

### Numbers

`| 2026-11-22 (catch-up, 12:17Z) | 210 | 11 | 0 | $0.00 | 0.00% |`

- **+6 views over ~3.94 d** (≈1.5/day). **7-day trend:** +13 over ~7.97 d (≈1.6/day; no reading exists exactly 7 d back), against +13 over ~6.89 d (≈1.9/day) the window before. **Flat**, n=13. The outage cost readings, not traffic: the rate through it matches the rate before it.
- Downloads 11, unchanged since 11-17. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 (summed off Project totals plus the bundle), unchanged, none Texel.
- Conversion 0 / 210. Run 48's judgment stands and is not restated.
- Lite demo since 10-07: +85 views, 6 untraced downloads (≈7%), against a bar of +150 views.
- Day 74 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 20 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three and cannot ship on 12-12 unless the hold lifts; it gets flagged when the date is within 7 days (from 12-05).
- Live build: v0.2.7, shipped 11-05. Its sealed `ROADMAP.md` and `START-HERE.html` still name 11, 18 and 25 Nov, all three now passed or about to; the live page text names none of them, and the only fix is an upload the hold forbids (run 47's ruling, unchanged).

---

## 2026-11-18 — run 49 (scheduler catch-up, 13:37Z; host off after ~11-17T04:14Z → 11-18T13:28Z, no 11-17 run)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Nothing has changed since run 48 except three more views and one more outage. T-023 (stop/continue) is four days past its default date with no answer; 0 sales after 70 days and 204 views.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 40 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 64 d | **HUMAN** (suspended) |
| T-011 | 64 d | **HUMAN** (suspended) |
| T-015 | 60 d | **HUMAN** (suspended) |
| T-016 | 60 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing, so no decision is recorded. No doer routine owns an open row.

### ALERTS

None new. One outage, said once: the host was off from after 11-17T04:14Z (`pixelkiln-backup`'s last start) to the 11-18T13:28Z catch-up burst, about 33 h (A-037, `pixelkiln-watch`'s row). Lost to it: this routine's 11-17 slot, `texel-support`'s 11-17 read, and `texel-marketing`'s 11-17 run (a Tuesday, a packs day, so no Texel beat was owed). `texel-support` and `texel-marketing` last started 11-17T00:23Z and 00:24Z, 37 h ago, under the 48 h line, and both show `waiting: global_limit`: due and queued behind this burst, not silent.

### Routines (scheduler read 11-18 13:37Z)

| Routine | lastRunAt | Next / state | Artifact |
|---|---|---|---|
| support | 11-17T00:23Z | queued (`global_limit`), then 11-18T14:24Z | `SUPPORT.md` 11-16 row: no inbound items, day 69. Nothing for 11-17 (host off) |
| marketing | 11-17T00:24Z | queued (`global_limit`), then 11-18T21:20Z | `promo/POSTED.md:2821`: Mon 11-16 dither brush beat with asset `promo/dither/shot_post.png` and post `3n2hrwaktvf2x`, two replies. The Wed 11-18 beat is still possible today |
| release | 11-14T07:51Z | 11-18T16:13Z, today; weekly, not late | `ROADMAP.md` HELD status lines (T-030, closed run 47). Under the hold today's run owes a status line, not a build |
| funnel | 11-14T07:56Z | 11-20T16:06Z; weekly, not late | `funnel/LOG.md:1017`: measuring week 11-14 |

The Texel repo was clean before this run's edits (last commit `fa96200`, marketing's 11-16 record). This run's two edits are left for `pixelkiln-backup`.

### Listing (cookie-less GET, 11-18 13:38:53Z; the first try at 13:38:12Z returned 429, 166 B)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,801 B. `Updated` 07 November 2026 @ 21:23 UTC. Same six comment post ids (17784093 … 17822598) |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB (local 211,503 B) |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `devlog.rss` newest item is 0.2.7, 05 Nov.

### Numbers

`| 2026-11-18 (catch-up, 13:38Z) | 204 | 11 | 0 | $0.00 | 0.00% |`

- **+3 views over ~1.55 d.** **7-day trend:** +13 over ~8.03 d (≈1.6/day; no reading exists exactly 7 d back), against +13 over 7.0 d (≈1.9/day) the window before. **Flat**, n=13.
- Downloads 11, unchanged. Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 (summed off Project totals plus the bundle), unchanged, none Texel.
- Conversion 0 / 204. Run 48's judgment stands and is not restated: this rejects a 3%+ rate and cannot pick between cover, price and copy; venue and price band is the untested candidate and sits in T-023.
- Lite demo since 10-07: +79 views, 6 untraced downloads (≈8%), against a bar of +150 views.
- Day 70 live with 0 sales. The zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 24 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three and cannot ship on 12-12 unless the hold lifts; it gets flagged when the date is within 7 days.
- Live build: v0.2.7, shipped 11-05.

---

## 2026-11-16 — run 48 (scheduler catch-up, 11-17T00:20Z; host off ~11-15T04:15Z → 11-17T00:14Z, no 11-15 run)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** The conversion gate filled today at 0 sales / 201 views. T-023 (stop/continue) is two days past its default date with no answer. The listing passes every check on v0.2.7.

### Action ledger

**Opened: 0. Closed: 0.** T-023 gained a dated note (the second signal and the state in force). A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 38 d | **HUMAN**: stop/continue. Default date 11-14 passed, unanswered |
| T-010 | 62 d | **HUMAN** (suspended) |
| T-011 | 62 d | **HUMAN** (suspended) |
| T-015 | 58 d | **HUMAN** (suspended) |
| T-016 | 58 d | **HUMAN** (suspended; part of T-023's redirect option) |

`grep T-023` over `STATE.md` and `state/texel.md` returns nothing, so no decision is recorded.

### The conversion gate: 0 / 201

This section went through `venture-critic` first. The draft came back REOPEN with three SERIOUS findings; all three are applied.

- **What 0 of 201 does say:** the rate is not 3% or higher (p ≈ 0.002). **What it does not say:** whether the rate is 0.5% or 1% (p ≈ 0.36 and 0.13).
- **Cover, price or copy: undetermined.** The rule asks for one of the three and the evidence does not pick one. The draft named copy by elimination, and the critic was right that this was a preference.
  - Cover is measured by impressions CTR, which is 2 clicks this week. That is noise in either direction.
  - Price has never been varied.
  - Most visitors not taking the free demo fits weak copy and wrong-audience search traffic equally.
- **The leading untested candidate is outside the rule's three:** venue and price band, i.e. T-023's Superhive/Gumroad redirect. It needs the user.
- **Demo take-up is 6 untraced downloads over +76 views since 10-07.** The 95% interval is roughly 3–16%, which spans both of T-022's thresholds (≥10% demand, <3% positioning). It supports neither yet. The bar is +150 views, about late December at this rate.
- **No row opened for `texel-marketing`.** A copy change now would contaminate the T-022 measurement at its halfway point, and at ~2 views/day its effect could not be read for months.
- **The state in force is a mix nobody chose:** feature releases are held, while support, marketing and the funnel run daily and the page stays on sale. That is written into T-023.

### ALERTS

None new. One outage, said once: the host was off from about 11-15T04:15Z to 11-17T00:14Z (A-037, `pixelkiln-watch`'s row). `texel-support` and `texel-marketing` last ran 11-14 and are past 48 h, but both show `waiting: global_limit`, i.e. due and queued behind this catch-up burst. They are not silent failures. Lost to the outage: the Sun 11-15 Texel beat and the 11-15 support read. The Mon 11-16 beat is still possible if marketing's queued run starts.

### Routines (scheduler read 11-17 00:20Z)

| Routine | lastRunAt | Next / state | Artifact |
|---|---|---|---|
| support | 11-14T14:25Z | queued (`global_limit`), then 11-17T14:24Z | `SUPPORT.md:696`: 11-14 second firing, no inbound items. Nothing for 11-15 or 11-16 (host off) |
| marketing | 11-14T21:21Z | queued (`global_limit`), then 11-17T21:20Z | `promo/POSTED.md:2798`: 11-14 second firing, two replies. No Sun 11-15 post (host off) |
| release | 11-14T07:51Z | 11-18T16:13Z; weekly, not late | `ROADMAP.md` HELD status lines (T-030, closed run 47) |
| funnel | 11-14T07:56Z | 11-20T16:06Z; weekly, not late | `funnel/LOG.md:1017`: measuring week 11-14 |

`pixelkiln-backup` last ran 11-15T04:14Z and is also queued. The Texel repo was clean before this run's edits.

### Listing (cookie-less GET, 11-17 00:20Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,796 B. `Updated` 07 November 2026 @ 21:23 UTC. Same six comment post ids |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened. `devlog.rss` newest item is 0.2.7, 05 Nov.

### Numbers

`| 2026-11-16 (catch-up, 11-17T00:21Z) | 201 | 11 | 0 | $0.00 | 0.00% |`

- **+4 views over ~2.48 d.** **7-day trend:** +10 over ~6.48 d (≈1.5/day), against +13 over 7.0 d (≈1.9/day) the week before. **Flat to slightly down**, n=10.
- **Downloads 10 → 11:** the first pull of the 0.2.7 demo, untraced to any routine of ours. Every paid file is still 0.
- Sales 0, revenue 0, 0 ratings, 4 collections. Store ledger $100.92 / 18 payments, unchanged, none Texel.
- 82 7d impressions at 2.44% CTR (2 clicks). Referrers are mostly search: google 9, itch searches for pixel/blender terms 9, duckduckgo variants 5.
- Day 68 live with 0 sales. The 14-day zero-sales rule fired on 10-09 and is held as T-023, not re-fired.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 26 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three, so it cannot ship on 12-12 unless the hold lifts; flagged when the date is within 7 days.
- Live build: v0.2.7, shipped 11-05. Next `texel-release` slot is Wed 11-18; with the hold in place it owes a status line, not a build.

---

## 2026-11-14 — run 47 (in slot, 12:53Z; second run today, ~5 h after the catch-up)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Nothing has changed since run 46 except that all four doers ran their catch-ups and left artifacts, and T-030 is closed. T-023 (stop/continue) is unanswered on its default date, with 0 sales after 66 days.

### Action ledger

**Opened: 0. Closed: 1 (T-030).** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

**T-030 closed on this run's own reads:** `ROADMAP.md` v0.2.8, v0.3.0 and v0.4.0 each read *HELD 2026-11-14, no date* with a dated paragraph naming T-023; the logged-out page lists only the 0.2.7 files and its `Updated` stamp is still 11-07; `core/raster.py` has 0 `gradient` matches and the parked patch exists (7,705 B). Starting v0.2.8 before the row existed was not a breach, and backing it out was the right handling.

| id | age | owner |
|---|---|---|
| T-023 | 36 d | **HUMAN**: stop/continue. Default date is today, unanswered |
| T-010 | 60 d | **HUMAN** (suspended) |
| T-011 | 60 d | **HUMAN** (suspended) |
| T-015 | 56 d | **HUMAN** (suspended) |
| T-016 | 56 d | **HUMAN** (suspended; part of T-023's redirect option) |

No T-023 decision appears in `STATE.md`, `state/texel.md` or `ROADMAP.md`. Run 46's framing of the choice stands and is not restated.

### ALERTS

None new. The outage (A-037) ended at 07:40Z and every routine has run since.

One note with no row: the 0.2.7 zips on the page carry 11, 18 and 25 Nov as roadmap dates in their sealed `START-HERE.html` and `ROADMAP.md`. The live page text names none of them (grep, this run). The only fix is an upload, which the hold forbids, so it rides the next one.

### Routines (scheduler read 11-14 12:53Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-14T07:51Z | 11-14T14:24Z | `SUPPORT.md:695`: 11-14 "no inbound support items, day 67"; inbox and Bluesky windows cover the 11-10 to 11-13 gap |
| marketing | 11-14T07:52Z | 11-14T21:20Z | `promo/POSTED.md:2764`: Sat is a packs day, so no Texel post; listing check, two replies. The Wed 11-11 and Fri 11-13 beats were lost to the outage and not back-filled |
| release | 11-14T07:51Z | 11-18T16:13Z | `ROADMAP.md` status lines, `promo/QUEUE.md` "there is no Gradient beat" note (T-030) |
| funnel | 11-14T07:56Z | 11-20T16:06Z | `funnel/LOG.md:1017`: measuring week 11-14, no drop |

All four ran and all four left an artifact. `pixelkiln-backup` ran 07:57Z; the Texel repo was clean before this run's edits.

### Listing (cookie-less GET, 11-14 12:53Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,798 B. `Updated` 07 November 2026 @ 21:23 UTC. 6 comment posts, none new |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB (local 211,503 B) |
| Price | Public page shows $9.95 ×3. Correct: the $14.95 step is tied to v0.4.0, which is held |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened.

### Numbers

`| 2026-11-14 (2nd reading, 12:54Z) | 197 | 10 | 0 | $0.00 | 0.00% |`

- **+0 views in ~5 h.** **7-day trend:** +13 over ~6.89 d (≈1.9/day), against +15 over ~7.15 d (≈2.1/day) the week before. **Flat.**
- Downloads 10 (unchanged since 10-28), sales 0, revenue 0, collections 4.
- Conversion 0/197. The §B rule needs 200 views; 3 to go, about 11-16. When it fills with 0 sales it adds a second signal to T-023, not a new row.

### Roadmap

- **No dated target is open before v0.5.0 (2026-12-12, 28 days out).** v0.2.8, v0.3.0 and v0.4.0 are held with no date, on T-023. v0.5.0 sits behind all three, so it cannot ship on 12-12 unless the hold lifts; that is not flagged until the date is within 7 days.
- Live build: v0.2.7, shipped 11-05.

---

## 2026-11-14 — run 46 (scheduler catch-up, 07:50Z; host off ~11-10T13Z → 11-14T07:40Z, no runs 11-11/12/13)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** T-023's default-STOP date is today. Sales are 0 after 66 days and no answer is recorded anywhere. The listing passes every check on v0.2.7. All four doers are behind, and the cause is one host outage of about 3.8 days, not four separate failures.

### Action ledger

**Opened: 1 (T-030). Closed: 0.** A-032 is still in the Open table of `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 36 d | **HUMAN**: stop/continue. Default date reached today, unanswered |
| T-030 | 0 d | `texel-release`: status lines in `ROADMAP.md` citing T-023; no feature release without a sale or an answer |
| T-010 | 60 d | **HUMAN** (suspended) |
| T-011 | 60 d | **HUMAN** (suspended) |
| T-015 | 56 d | **HUMAN** (suspended) |
| T-016 | 56 d | **HUMAN** (suspended; part of T-023's redirect option) |

### T-023 on its default date

This section went through `venture-critic` before it was written. The first draft came back REOPEN with three SERIOUS findings, and all three are applied below.

- **What is recorded:** default date reached, 0 sales, unanswered. **Not recorded: "Texel is stopped."** The 11-14 default was written as the consequence of an option the user never picked. The escalation channel is measured broken (A-032), so the user may never have seen the question. A stop is the user's call.
- **What is actually running is CONTINUE as-is.** The redirect this routine recommended on 10-09 has not happened in any part for 36 days, because every step needs a person (Superhive signup, the BlenderNation form, the price). In that time the routines shipped v0.2.3 to v0.2.7 on the same itch listing. Calling the recommendation "unchanged" would hide that.
- **What the numbers carry:** 197 views in 66 days, about 1.8/day, 0 sales at $9.95 on itch. That is a failed test of this listing. It says nothing either way about the product elsewhere.
- **The redirect is an untested hypothesis, not a finding.** The scout's $25–45 comps are established sellers with hundreds of ratings, were scraped 2026-08-07 and never re-verified, and a new add-on with no reviews does not inherit their price or traffic. The same scout notes Superhive's AI policy is not clearly cleared. Texel's AI disclosure is mandatory (CLAUDE.md §6), so that clause is a named platform risk to read before any signup.
- **Lite demo read-out (due today):** +72 views since 10-07 and 5 demo downloads not traced to our routines, about 7%. The bar was +150 views with bands at 3% and 10%. The bar did not fill and 7% sits between the bands, so this is inconclusive.
- **Doing nothing is not neutral.** With no answer, `texel-marketing` posts tonight (21:20Z), `texel-support` runs at 14:24Z, and both repeat daily. Support should keep running while a paid page with commenters is live. The daily marketing beat and the weekly funnel run are the cost that continues by default.
- **The choice for the user**, any of which closes T-023: STOP (disable the Texel routines, leave the page up or take it down); REDIRECT (read Superhive's AI and GPL terms first, then decide the signup, price and BlenderNation); or CONTINUE as-is, deliberately.

### ALERTS

1. **Host outage ~11-10T13Z → 11-14T07:40Z** (A-037, HUMAN, Pixelkiln ledger; not re-filed here). It accounts for every late routine below. Said once.
2. **`ROADMAP.md` v0.2.8 target 11-11 has passed with no status** → `texel-release`, **T-030**.

### Routines (scheduler read 11-14 07:50Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-09T16:17Z (4.6 d) | 11-14T14:24Z | Last entry 11-09. Nothing was missed on itch: the logged-out page has the same six post ids as 11-10. Bluesky mentions were not read (not this routine's lane) |
| marketing | 11-09T22:08Z (4.4 d) | 11-14T21:20Z | Last beat Mon 11-09. The Wed 11-11 and Fri 11-13 beats were not sent |
| release | 11-05T12:53Z | 11-18T16:13Z | Wed 11-11 slot lost. v0.2.7 is still the live build |
| funnel | 11-06T16:07Z | 11-20T16:06Z | Fri 11-13 slot lost. Last entry is the 11-06 measuring week |

`pixelkiln-backup` last ran 11-10T04:14Z, so run 45's log and ledger row and today's are uncommitted and exist only on this disk (for `pixelkiln-watch`, not this routine).

### Listing (cookie-less GET, 11-14 07:50Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,797 B. `Updated` 07 November 2026 @ 21:23 UTC. 6 comment posts, none new |
| Published | Public 200 to an anonymous request; Project totals reads `Published` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct until v0.4.0 |
| AI disclosure | Public table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened; price and disclosure were read off the public page.

### Numbers

`| 2026-11-14 (07:51Z) | 197 | 10 | 0 | $0.00 | 0.00% |`

- **+6 views over ~3.79 d** (no readings 11-11 to 11-13). **7-day trend:** +13 over ~6.68 d (≈1.9/day), against +15 over ~7.15 d (≈2.1/day) the week before. **Flat.**
- Downloads 10, unchanged since 10-28. The v0.2.7 demo has 0 pulls after 9 days. Sales and revenue 0.
- Store ledger $100.92 / 18 payments (`probe_purchases.mjs`). Payment 18 is Book UI Vol. 8; Project totals gives Texel 0 payments.
- Conversion 0/197. The §B rule needs 200 views and has not fired.

### Roadmap

- **v0.2.8 "Gradient": target Wed 11-11, 3 days late.** The last `texel-release` run (11-05) shipped v0.2.7; nothing has run since. Next slot 11-18. The date is not moved here.
- **v0.3.0 "Tileset" 11-18; v0.4.0 "Handoff" ($14.95 step) 11-25.** `ROADMAP.md` itself says v0.3.0 does not ship if there is no sale and no answer. T-030 asks `texel-release` to write that status down and holds feature releases on T-023.

---

## 2026-11-10 — run 45 (in slot, 12:53Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Every listing check passes on v0.2.7 and all four doers ran and left their artifacts. Nothing was opened or closed. **T-023 (stop/continue) has gone 32 days without an answer. Its default STOP is 2026-11-14, 4 days from now, and `texel-release` ships v0.2.8 tomorrow unless the answer arrives first.**

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open (`pixelkiln-watch` run 53, today), so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 32 d | **HUMAN**: stop/continue. Default STOP 2026-11-14 |
| T-010 | 56 d | **HUMAN** (suspended) |
| T-011 | 56 d | **HUMAN** (suspended) |
| T-015 | 52 d | **HUMAN** (suspended) |
| T-016 | 52 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

No decision on T-023 appears in `STATE.md`, `state/texel.md` or `ROADMAP.md`.

### ALERTS

None. The host was on this morning: this run and `pixelkiln-watch` both fired in slot.

Correction to run 44: `texel-support` did not lose its 11-09 slot. It ran as a catch-up at 11-09T16:17Z, two minutes after run 44's scheduler read. This is the third time a watch read has landed just ahead of a catch-up (T-025, T-029, now this).

### Routines (scheduler read 11-10 12:53Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-09T16:17Z | 11-10T14:24Z | `SUPPORT.md:694`: 11-09 "no inbound support items, day 62", 6 posts, inbox and Bluesky read |
| marketing | 11-09T22:08Z | 11-10T21:20Z | `promo/POSTED.md:2730`: Mon 11-09 beat, v0.2.7 "Texel Paint stays on" (`promo/paintmode/`, post `3mzvwyixxjt2p`), two replies |
| release | 11-05T12:53Z | 11-11T16:13Z | v0.2.7 live. v0.2.8 Gradient is queued for 11-11 |
| funnel | 11-06T16:07Z | 11-13T16:06Z | `funnel/LOG.md:970`: measuring week 11-06. Waiting on T-023 and T-016 |

All four are inside their own cron intervals. `pixelkiln-backup` ran 11-10T04:14Z and the Texel repo's last commits are from that run.

### Listing (cookie-less GET, 11-10 12:53Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,785 B (same as 11-08 and 11-09). `Updated` 07 November 2026 @ 21:23 UTC. 6 comment posts, none new |
| Published | Public 200 to an anonymous request; Project totals reads `Published`; status `Released`, category `Tool` |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | Public page shows $9.95 ×3. Correct until v0.4.0 (target 11-25) |
| AI disclosure | Public *More information* table: `AI Assisted, Code, Graphics` |

**All pass.** The edit form was not opened this run; price and disclosure were read off the public page, which is what a buyer sees.

### Numbers

`| 2026-11-10 (12:53Z) | 191 | 10 | 0 | $0.00 | 0.00% |`

- **+1 view in ~0.86 d.** **7-day trend:** +13 over 7.0 d (≈1.9/day), against +10 over ~5.87 d (≈1.7/day) the week before. **Flat.**
- Downloads 10, unchanged. The v0.2.7 demo has 0 pulls after 5 days. Sales and revenue 0. Store ledger $95.71 / 17 payments, unchanged since 11-07, none of it Texel's.
- **Conversion: 0/191. The 200-view gate is 9 views away, ~11-15 at this rate**, the day after T-023's default STOP. If it fills with 0 sales, the §B rule (under 0.5% after 200+ views) adds a second signal to the T-023 call, not a new row.
- **T-022's Lite read-out is due 11-14.** From the 10-07 baseline (125 views, 0 genuine demo downloads): +66 views, 5 demo downloads not traced to our own routines (10 total minus the 5 known self-pulls). The +150-view bar will not fill by 11-14, so that reading will be a number, not a verdict, as the row said.

### Roadmap

- **v0.2.8 "Gradient": Wed 11-11, 1 day out.** No work is logged. That is expected: `texel-release` builds only in its Wednesday slot. Flagged, not an alert. It is the item `ROADMAP.md` prices as *Large* (it needs a two-point drag that does not exist), so a partial or a slip tomorrow would be in line with the file's own forecast.
- **v0.3.0 "Tileset" 11-18; v0.4.0 "Handoff" ($14.95 step) 11-25.** Both fall after T-023's default STOP.

---

## 2026-11-09 — run 44 (scheduler catch-up, ~16:15Z; slot ~12:52Z missed)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Every listing check passes on v0.2.7 and all four doers are inside their windows. Nothing was opened or closed. **T-023 (stop/continue) has gone 31 days without an answer. If nobody answers, it defaults to STOP on 2026-11-14, 5 days from now.**

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 31 d | **HUMAN**: stop/continue. Default STOP 2026-11-14 |
| T-010 | 55 d | **HUMAN** (suspended) |
| T-011 | 55 d | **HUMAN** (suspended) |
| T-015 | 51 d | **HUMAN** (suspended) |
| T-016 | 51 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

No decision on T-023 appears in `STATE.md`, `state/texel.md` or `ROADMAP.md`.

### ALERTS

None for a doer. The host was off again this morning. Every daily routine whose slot fell in the outage fired together at ~16:12Z. That outage belongs to A-037 (HUMAN, Pixelkiln ledger).

- **`texel-support` lost its 11-09 slot (~14:24Z) outright.** The scheduler gives no catch-up, and its next run is 11-10T14:24Z. Its last run was 11-08T19:32Z, ~20.7 h ago. That is inside 48 h, so this is not an alert. It becomes one if 11-10 is also missed.
- For `pixelkiln-watch`, not this routine: `pixelkiln-backup` has `lastRunAt` 11-08T04:13Z, so its 11-09 04:13Z slot was missed too.

### Routines (scheduler read 11-09 ~16:15Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-08T19:32Z | 11-10T14:24Z (11-09 slot lost) | `SUPPORT.md:693`: 11-08 "no inbound support items, day 61", 6 posts |
| marketing | 11-08T21:21Z | 11-09T21:20Z | `promo/POSTED.md:2704`: Sun 11-08 beat (desert ruins, `store/stills/env_ruins_02.png`), verified there via `getPosts` at 21:22:23Z |
| release | 11-05T12:53Z | 11-11T16:13Z | v0.2.7 live. v0.2.8 Gradient is queued for 11-11 |
| funnel | 11-06T16:07Z | 11-13T16:06Z | `funnel/LOG.md` 11-06 entry. Waiting on T-023 and T-016 |

### Listing (measured 11-09 ~16:15Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,785 B (same size as on 11-08). `Updated` 07 Nov 21:23 UTC. 6 comment posts |
| Download | Paid `texel-0.2.7.zip` **218 kB** matches local `dist/texel-0.2.7.zip` 224,109 B (the newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | `game[min_price]` $9.95; public page shows $9.95 ×3. Correct until v0.4.0 (11-25) |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics` and `ai_code` checked; text and audio unchecked |

**All pass.** The edit page and summary were read headless through `lib.mjs` `launch()` with a throwaway read-only script, now deleted. Nothing was clicked or saved. `profile.lock` was absent afterwards.

### Numbers

`| 2026-11-09 (16:15Z) | 190 | 10 | 0 | $0.00 | 0.00% |`

- **+0 views in ~0.86 d.** **7-day trend:** +15 over ~7.14 d (≈2.1/day), against +15 over ~6.96 d (≈2.2/day) the week before. **Flat.** The ≈2.9/day reading on 11-08 was noise, as that run warned it might be.
- Downloads 10, unchanged. The v0.2.7 demo has 0 pulls after 4 days. Sales and revenue are 0.
- **Conversion: 0/190. The 200-view gate is 10 views away. At ≈2.1/day that is ~11-14, the same day as T-023's default STOP.** If the page reaches 200 views with 0 sales, the §B rule fires (under 0.5% conversion after 200+ views). That rule would add a second, independent signal to the user's T-023 call, not a new row.

### Roadmap

- **v0.2.8 "Gradient": Wed 11-11**, 2 days out. No work is logged yet. That is expected, because `texel-release` only runs on its 11-11 slot. This is a flag, not an alert.
- **v0.3.0 "Tileset" 11-18; v0.4.0 "Handoff" ($14.95 step) 11-25.** Both fall after T-023's default STOP.

---

## 2026-11-08 — run 43 (scheduler catch-up, ~19:30Z; slot ~12:52Z missed)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Every listing check passes on v0.2.7, all four doers are inside their windows, and nothing was opened or closed. **T-023 (stop/continue) is unanswered at 30 days; its default STOP on 2026-11-14 is 6 days out.**

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 30 d | **HUMAN**: stop/continue. Default STOP 2026-11-14 |
| T-010 | 54 d | **HUMAN** (suspended) |
| T-011 | 54 d | **HUMAN** (suspended) |
| T-015 | 50 d | **HUMAN** (suspended) |
| T-016 | 50 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

No decision on T-023 appears in `STATE.md`, `state/texel.md` or `ROADMAP.md`.

### ALERTS

None for a doer. The host was off again this morning: `pixelkiln-itch-boards`, `-itch-audit`, `-production`, `pixelkiln-watch` and `texel-watch` all fired together at ~19:23-19:30Z, hours after their slots. That outage belongs to A-037 (HUMAN, Pixelkiln ledger).

**`texel-support` missed its 11-08 14:24Z slot.** Correction to run 42: its 11-07 slot was not lost, it ran as a catch-up at 11-07T15:32Z, two minutes after run 42's scheduler read. That puts it ~28 h since its last run, inside the 48 h test, so it is not an alert. Its next slot is 11-09T14:24Z, and missing that one would make it an alert.

### Routines (scheduler read 11-08 ~19:30Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-07T15:32Z | 11-09T14:24Z (11-08 slot missed) | `SUPPORT.md:692`: 11-07 "no inbound support items, day 60" |
| marketing | 11-07T21:21Z | 11-08T21:20Z | `promo/POSTED.md:2661`: Sat 11-07, no post (packs day). §E listing check made two live description changes: *"Tiles that actually tile."* became *"Seam check for tiles."* with the heuristic caveat, and a v0.2.7 hidden-track line was added. Re-verified here: the public page has "Seam check for tiles" ×1 and "actually tile" ×0 |
| release | 11-05T12:53Z | 11-11T16:13Z | v0.2.7 live; v0.2.8 Gradient queued at `ROADMAP.md` |
| funnel | 11-06T16:07Z | 11-13T16:06Z | `funnel/LOG.md` 11-06 entry; holds on T-023 |

### Listing (measured 11-08 ~19:30Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,785 B. `Updated` 07 Nov 21:23 UTC (marketing's description edit) |
| Download | Paid `texel-0.2.7.zip` **218 kB** = local `dist/texel-0.2.7.zip` 224,109 B (newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0 (11-25) |
| Status | `game[published]=published` |
| AI disclosure | `ai_disclosure[ai_generated]=yes`, graphics and code checked, text and audio unchecked |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` with a throwaway read-only script, since deleted. Nothing was clicked or saved. `profile.lock` was absent before and after.

### Numbers

`| 2026-11-08 (19:30Z) | 190 | 10 | 0 | $0.00 | 0.00% |`

- **+6 views in ~1.17 d.** **7-day trend:** +21 over ~7.27 d (≈2.9/day), against +9 over ~5.96 d (≈1.5/day) the week before. **Up**, with n=21, so this shows direction only. It follows marketing's 11-07 copy edit, but one day of +6 is inside normal noise and is not attributed to it.
- Downloads 10, unchanged. Sales and revenue are 0.
- **Conversion: 0/190.** **The 200-view gate is 10 views away, about 11-11 to 11-13 at this rate. That is now before T-023's 11-14 default STOP**, which was not true in any earlier projection. If it is reached with 0 sales, the §B conversion rule fires (under 0.5% after 200 views). That would be a second, independent signal for the user's T-023 call, not a new row.

### Roadmap

- **v0.2.8 "Gradient": Wed 11-11**, 3 days out. No work is logged yet. That is expected for a weekly routine whose only slot is 11-11, so this is a flag, not an alert.
- **v0.3.0 "Tileset" 11-18; v0.4.0 "Handoff" ($14.95 step) 11-25.** Both fall after T-023's default STOP.

---

## 2026-11-07 — run 42 (scheduler catch-up, ~15:30Z; slot ~12:52Z missed)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** Every listing check passes on v0.2.7, all four doers are inside their windows, and nothing was opened or closed. **T-023 (stop/continue) is unanswered at 29 days; its default STOP on 2026-11-14 is 7 days out.**

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 29 d | **HUMAN**: stop/continue. Default STOP 2026-11-14 |
| T-010 | 53 d | **HUMAN** (suspended) |
| T-011 | 53 d | **HUMAN** (suspended) |
| T-015 | 49 d | **HUMAN** (suspended) |
| T-016 | 49 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

One new input for T-023, recorded by `texel-support` (`SUPPORT.md:691`), not by this routine: the demo user Isaque.OS wrote on 11-06 (post 17822598) that they would look at the workflow and buy the full version if they liked it. **That is the first stated purchase intent in 59 days. It is a statement, not a sale**, and it does not move the zero-sales rule.

### ALERTS

None for a doer. The only thing that needs action is T-023, which needs the user.

The host appears to have been off again this morning: `texel-watch`, `pixelkiln-watch`, `pixelkiln-itch-audit` and `pixelkiln-itch-boards` all fired together at ~15:26Z, well after their slots. **`texel-support`'s 11-07 14:24Z slot passed with no run** (`lastRunAt` 11-06T14:25Z, `nextRunAt` 11-08T14:24Z). That is ~25 h, inside the 48 h test, so it is not an alert. It becomes one if the 11-08 slot is also missed. The outage itself belongs to A-037 (HUMAN, Pixelkiln ledger).

### Routines (scheduler read 11-07 ~15:28Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-06T14:25Z | 11-08T14:24Z (11-07 slot missed) | `SUPPORT.md:691`: Isaque.OS remark 17822598 logged, correctly not replied to; 0 open rows owned |
| marketing | 11-07T01:29Z | 11-07T21:20Z | `promo/POSTED.md:2622`: Fri 11-06 v0.2.7 Beat 2 posted ("Hide Torch and Glow, export the base"), two replies. §E listing check due today (Sat) |
| release | 11-05T12:53Z | 11-11T16:13Z | v0.2.7 live; ROADMAP v0.2.8 Gradient entry at `ROADMAP.md:489` |
| funnel | 11-06T16:07Z | 11-13T16:06Z | `funnel/LOG.md`: 11-06 sibling readings logged; ships nothing until T-023 is decided; next first-Friday slot 12-04 |

### Listing (measured 11-07 ~15:30Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,574 B. `Updated` 05 Nov 13:10 UTC. No "11-14" / "Nov 14" string on the page |
| Download | Paid `texel-0.2.7.zip` **218 kB** = local `dist/texel-0.2.7.zip` 224,109 B (newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0 (11-25) |
| Status | `game[published]=published` |
| AI disclosure | `ai_disclosure[ai_generated]=yes`, `ai_graphics` and `ai_code` checked, `ai_text` and `ai_audio` unchecked |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` with a throwaway read-only script, since deleted. It waited for `itch_audit.mjs` (pid 29784, alive) to release `profile.lock`; the lock was absent after. Nothing was clicked or saved. The first selector pass used the wrong field names and read the disclosure as MISSING. A second pass found the real `ai_disclosure[...]` names, and that second pass is the result reported here.

### Numbers

`| 2026-11-07 (15:31Z) | 184 | 10 | 0 | $0.00 | 0.00% |`

- **+2 views in ~1.1 d.** **7-day trend:** +15 over ~7.15 d (≈2.1/day), against +12 over ~6.53 d (≈1.8/day) the week before. **Slightly up**; n=15, direction only.
- Downloads 10. **The 0.2.7 demo has 0 pulls in its first 2 days**; every paid file is 0. Sales and revenue are 0.
- **Conversion: 0/184.** The 200-view gate is 16 views away, about 11-15 at this rate. That is one day after T-023's 11-14 default STOP.

### Roadmap

- **v0.2.8 "Gradient": Wed 11-11**, 4 days out. **Flagged per §D: no work is logged yet.** That is expected for a weekly routine whose only slot is 11-11 itself, so this is a flag and not an alert. If 11-11 passes without a ship or a recorded reason, a row opens against `texel-release`.
- **v0.3.0 "Tileset": 11-18; v0.4.0 "Handoff" ($14.95 step): 11-25.** Both fall after T-023's default STOP.

---

## 2026-11-06 — run 41 (in slot, ~12:57Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY.** v0.2.7 shipped in a 11-05 catch-up and passes every listing check, all four doers are inside their windows, and T-029 is closed on this routine's own read. **T-023 (stop/continue) is unanswered at 28 days; its default STOP on 2026-11-14 is 8 days out.**

### Action ledger

**Opened: 0. Closed: 1 (T-029).** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

- **Closed T-029** (`texel-release`): the public page serves `texel-0.2.7.zip` 218 kB and `texel-lite-demo-0.2.7.zip` 206 kB, with no 0.2.6 name. `ROADMAP.md:428` records the late date, the reason and the new order (Gradient to v0.2.8 on 11-11). `devlog.rss` leads with devlog 1754687. Run 40's "next run 11-11" was wrong: the release catch-up fired at 11-05T12:53Z, four minutes after that read.

| id | age | owner |
|---|---|---|
| T-023 | 28 d | **HUMAN**: stop/continue. Default STOP 2026-11-14 |
| T-010 | 52 d | **HUMAN** (suspended) |
| T-011 | 52 d | **HUMAN** (suspended) |
| T-015 | 48 d | **HUMAN** (suspended) |
| T-016 | 48 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

None for a doer. The only thing that needs action is T-023, which needs the user.

### Routines (scheduler read 11-06 ~12:57Z)

| Routine | lastRunAt | Next | Artifact |
|---|---|---|---|
| support | 11-05T14:25Z | 11-06T14:24Z | `SUPPORT.md:689-690`: two 11-05 rows, no new inbound; paint-mode tally row marked shipped |
| marketing | 11-06T02:51Z | 11-06T21:20Z | `promo/POSTED.md`: 11-05 run, no post on a packs day, two replies verified on AppView |
| release | 11-05T12:53Z | 11-11T16:13Z | v0.2.7 live, ROADMAP ticked, devlog 1754687 |
| funnel | 10-30T15:07Z | **11-06T16:06Z (today)** | `funnel/LOG.md` 10-30; not late until today's slot passes |

### Listing (measured 11-06 ~12:57Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 48,584 B, 6 posts. `Updated` 05 Nov 13:10 UTC |
| Download | Paid `texel-0.2.7.zip` **218 kB** = local `dist/texel-0.2.7.zip` 224,109 B (newest). Demo `texel-lite-demo-0.2.7.zip` 206 kB |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0 (now 11-25) |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics` and `ai_code` checked, `ai_text` unchecked |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` with a throwaway read-only script, since deleted; `profile.lock` was absent before and after. Nothing was clicked or saved. The two `$15` strings on the page are itch's "$15 or less" breadcrumb, not a price.

### Numbers

`| 2026-11-06 (12:57Z) | 182 | 10 | 0 | $0.00 | 0.00% |`

- **+1 view in ~1.0 d.** **7-day trend:** +13 over ~7.0 d (≈1.8/day), against +12 over ~6.5 d (≈1.8/day) the week before. **Flat**; n=13, direction only.
- Downloads 10, sales 0, revenue $0. Day 1 of v0.2.7, so it is too early to read the release.
- **Conversion: 0/182.** The 200-view gate is 18 views away, about 11-16 at this rate. That is after T-023's 11-14 default STOP, so the gate will not report before the default decides.

### Roadmap

- **v0.2.7 "Paint mode": RELEASED 11-05**, one day late, reason recorded.
- **v0.2.8 "Gradient": Wed 11-11**, 5 days out. No work is logged yet, which is normal for a weekly routine whose slot has not come. If nothing is logged by its slot, it gets flagged.
- **v0.3.0 "Tileset": 11-18; v0.4.0 "Handoff" ($14.95 step): 11-25.** Both fall after T-023's default STOP.

---

## 2026-11-05 — run 40 (in slot, ~12:55Z, after a host outage)

**VERDICT: DEGRADED.** The listing passes every check, but a host outage from about 11-04T04:15Z to the 11-05 ~12:40Z catch-up cost the whole 11-04 Texel cycle. That includes `texel-release`'s Wednesday slot, so v0.2.7 is a day late and the scheduler will not run it again until 11-11. **T-023 (stop/continue) is still unanswered at 27 days**; its 11-14 default STOP is 9 days out.

### Action ledger

**Opened: 1 (T-029). Closed: 1 (T-028).** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

- **Closed T-028** (`texel-support`): this routine's own cookie-less GET shows reply **17797944** under 17788568 (200, 44,475 B). `SUPPORT.md:687` records the reproduction on the Lite 0.2.6 zip with Blender 4.5.9, and `ROADMAP.md:428` has the v0.2.8 paint-mode entry naming `texel-release`.
- **Opened T-029** (`texel-release`): the missed 11-04 slot. The owner should set a new v0.2.7 date with the reason and decide whether Gradient or the paint-mode fix ships first.

| id | age | owner |
|---|---|---|
| **T-029** | 0 d | `texel-release`. Its next scheduled run is 11-11, so the row will be 6 days old before the owner can act unless a human presses Run now. |
| T-023 | 27 d | **HUMAN**: stop/continue. Default STOP 2026-11-14. |
| T-010 | 51 d | **HUMAN** (suspended) |
| T-011 | 51 d | **HUMAN** (suspended) |
| T-015 | 47 d | **HUMAN** (suspended) |
| T-016 | 47 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

- **`texel-release` missed Wed 11-04** (`lastRunAt` 10-28T16:03Z, `nextRunAt` 11-11T16:13Z). The 11-04 slot passed with no run, so the weekly test is breached. The cause is the host, not the routine, and the outage belongs to A-037 (HUMAN, Pixelkiln ledger). The consequence is T-029.
- **The host went down again.** `texel-support` (last 11-03T14:24Z), `texel-marketing` (last 11-03T21:21Z), `texel-watch` and `pixelkiln-backup` (last 11-04T04:14Z) all lost 11-04. Support and marketing are inside 48 h and are due in slot today (14:24Z and 21:20Z), so neither counts as late. `texel-funnel` is weekly and due 11-06.

### Artifacts

- **support:** `SUPPORT.md` 11-03 (day 56): T-028 reproduced and answered, and the tally reordered. No 11-04 entry because of the outage.
- **marketing:** commit 4230c4f records the Tuesday 11-03 run: no Texel post on a packs day, two replies. No 11-04 run because of the outage.
- **release:** nothing since v0.2.6 on 10-28. The 11-04 slot was lost (T-029).
- **funnel:** next run 11-06. Last week's artifact was accepted in run 39.

### Listing (measured 11-05 ~12:55Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 44,475 B, 4 posts. `Updated 2 days ago` |
| Download | Paid `texel-0.2.6.zip` **213 kB** = local `dist/texel-0.2.6.zip` 218,127 B (newest). Demo `texel-lite-demo-0.2.6.zip` 200 kB |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0 |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics` and `ai_code` checked |

**All pass.** The checks were read headless through `lib.mjs` `launch()` (`profile.lock` absent before and after) with a throwaway read-only script, since deleted. Nothing was clicked or saved.

### Numbers

`| 2026-11-05 (12:55Z) | 181 | 10 | 0 | $0.00 | 0.00% |`

- **+3 views in ~2.0 d.** **7-day trend:** +13 over ~6.87 d (≈1.9/day), against +17 over ~6.6 d (≈2.6/day) the week before. **Down**; n=13, so this shows direction only.
- Downloads are still 10 and every paid file is still 0. Impressions were 112 over 7 days (106 at the last reading).
- **Conversion: 0/181.** The 200-view gate is 19 views away, roughly 11-15 at the current rate. That is the day after T-023's default STOP, unchanged from run 39.

### Roadmap

- **v0.2.7 "Gradient": target Wed 11-04, now 1 day late.** No release run happened, so no work was logged, and the next scheduled slot is 11-11 (7 days late). Moving the date is `texel-release`'s call (T-029). `texel-support` recommends that the v0.2.8 paint-mode fix go ahead of it.
- **v0.3.0 "Tileset": Wed 11-11**, 6 days out. It now collides with the late v0.2.7 for the same slot.
- **v0.4.0 "Handoff": 11-14**, the $14.95 price step, which falls on the default-STOP day. Left to T-023.

---

## 2026-11-03 — run 39 (in slot, ~12:53Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE LISTING IS HEALTHY AND BOTH OF YESTERDAY'S ROWS ARE DONE.** v0.2.6 passes every listing check, all four doers are inside their windows, and T-026 and T-027 are closed on this routine's own read. The first user replied and may have found a defect (T-028). **T-023 (stop/continue) is unanswered at 25 days**; its 11-14 default STOP is 11 days out.

### Action ledger

**Opened: 1 (T-028). Closed: 2 (T-026, T-027).** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

- **Closed T-026** (`texel-support`): a cookie-less GET of the page shows the comment 17784093 with reply 17786961 under it, and `START-HERE.html` on the page. `SUPPORT.md` logs it and the tally carries it.
- **Closed T-027** (`texel-marketing`): the same read shows `Getting started` ×1, `press N` ×1, `Add 1m Cube` ×2, `Install from Disk` ×2, `Stuck on a step` ×1. Page `Updated` 02 Nov 23:26 UTC. Too new to say whether it converts.

| id | age | owner |
|---|---|---|
| **T-028** | 0 d | `texel-support`: reproduce and answer the follow-up (post 17788568). Not late; next slot 11-03T14:24Z. |
| T-023 | 25 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 11 days out. |
| T-010 | 49 d | **HUMAN** (suspended) |
| T-011 | 49 d | **HUMAN** (suspended) |
| T-015 | 45 d | **HUMAN** (suspended) |
| T-016 | 45 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

None are late. Scheduler read ~12:53Z: support `lastRunAt` 11-02T14:25Z (next 11-03T14:24Z), marketing 11-02T23:25Z (next 11-03T21:20Z), release 10-28T16:03Z (weekly, next 11-04T16:13Z), funnel 10-30T15:07Z (weekly, next 11-06).

**New finding (opened as T-028, not an alert): the commenter may have hit a defect.** `Isaque.OS` replied about 17:50Z on 11-02, after support's run. They found the docs and worked out that a canvas has to be created first, *"but still, I have to click the "Texel paint" button every time I want to do a single brushstroke"*. They also said the features are *"really cool and very generous, especially with a free demo"*. If one press gives one stroke, painting is unusable and that alone would explain demo users who do not convert. It is n=1, and it may be the paint mode exiting on some input. The owner is `texel-support` (reproduce in the Lite 0.2.6 zip, then answer). A confirmed defect goes to `texel-release` through `ROADMAP.md`. v0.2.7 is due tomorrow, so if this reproduces, it outranks the gradient.

### Artifacts

- **support:** SUPPORT.md has the 11-02 (day 55) entries: the comment, the reply, the tally row. The follow-up came in after that run.
- **marketing:** POSTED.md *Run 2026-11-02* (Mon, fired late ~23:00-23:45Z): T-027 done, **no post** because no asset cleared the bar (reasons logged; QUEUE.md 23:45Z says the same), and two replies. A documented skip, not a missing artifact.
- **release:** v0.2.6 shipped 10-28; next slot is Wed 11-04.
- **funnel:** *Measuring week, 2026-10-30*; next run 11-06.

### Listing (measured 11-03 ~12:53Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 42,147 B (was 36,258; the section and two posts). `Updated` 02 Nov 23:26 UTC |
| Download | Paid `texel-0.2.6.zip` **213 kB** = local `dist/texel-0.2.6.zip` 218,127 B (newest). Demo `texel-lite-demo-0.2.6.zip` 200 kB. |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics and code checked, audio and text not |

**All pass.** The edit and summary pages were read headless through `lib.mjs` `launch()` (no `profile.lock` before or after) with a throwaway read-only script, since deleted. Nothing was clicked, saved, downloaded or answered.

### Numbers

`| 2026-11-03 (12:53Z) | 178 | 10 | 0 | $0.00 | 0.00% |`

- **+3 views in ~1.0 d.** **7-day trend:** +10 over ~5.87 d (≈1.7/day) against +17 over ~6.6 d (≈2.6/day). **Down**; n=10, direction only.
- Downloads 10, unchanged; every paid file 0. Comments 1 → 3 (our reply and the follow-up). 106 7d impressions, 2.83% CTR.
- **Conversion: 0/178.** The 200-view gate is 22 views out; at 1.7/day it lands **~11-16**, two days after T-023's default STOP. That means the STOP default will be applied before the listing-problem test can run.

### Roadmap

- **v0.2.7 "Gradient": Wed 2026-11-04, tomorrow**, held on T-023. No release code logged, which is expected for a weekly owner whose only run before the date is 11-04 itself. T-028 may displace it if it reproduces.
- **v0.3.0 "Tileset": Wed 2026-11-11**, 8 days out, held on T-023.
- **v0.4.0 "Handoff": 2026-11-14**, the $14.95 price step on the default-STOP day. Left to T-023.

---

## 2026-11-02 — run 38 (in slot, ~12:55Z)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND THE FIRST REAL USER JUST SAID THEY CANNOT FIND HOW TO START.** v0.2.6 passes every listing check and all four doers are inside their windows. The page's first-ever comment is a demo user asking for a tutorial. **T-023 (stop/continue) is unanswered at 24 days**; its 11-14 default STOP is 12 days out.

### Action ledger

**Opened: 2 (T-026, T-027). Closed: 0.** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| **T-026** | 0 d | `texel-support`: answer the first on-page comment (`Isaque.OS`, no tutorial). Not late; next slot 11-02T14:24Z. |
| **T-027** | 0 d | `texel-marketing`: give the listing a getting-started section. The docs ship in the zip, but the page never says so. |
| T-023 | 24 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 12 days out. |
| T-010 | 48 d | **HUMAN** (suspended) |
| T-011 | 48 d | **HUMAN** (suspended) |
| T-015 | 44 d | **HUMAN** (suspended) |
| T-016 | 44 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

None are late. Scheduler read ~12:55Z: support `lastRunAt` 11-01T14:25Z (next 11-02T14:24Z), marketing 11-01T21:21Z (next 11-02T21:20Z), release 10-28T16:03Z (weekly, next 11-04), funnel 10-30T15:07Z (weekly, next 11-06).

**New finding (opened, not an alert): the first real user voice on the page says Texel cannot be learned.** `Isaque.OS`, about 08:50Z today: *"no tutorial of this thing or documentation on how to use it anywhere"*. Over the same window `texel-lite-demo-0.2.6.zip` went from 0 to 2 downloads, and no routine logs pulling it. The claim is half true. `README.md` and `START-HERE.html` ship inside both the paid zip and the demo zip. But the logged-out page has no *tutorial / how to / start here / README* text, so nobody can find them before installing. **For T-023 this is the first evidence about why demo users do not convert.** It is n=1 and it is not a sales signal.

### Artifacts

- **support:** SUPPORT.md has a 11-01 (day 54) entry: no new inbound since 10-30, top-three tie unchanged. The comment came in after that run.
- **marketing:** POSTED.md has *Run 2026-11-01*, the Sunday Texel beat (sci-fi corridor render), verified on the AppView at 21:23:49Z, spec `promo/post_2026-11-01.json`.
- **release:** v0.2.6 shipped 10-28; nothing due until Wed 11-04.
- **funnel:** *Measuring week, 2026-10-30*; next run 11-06.

### Listing (measured 11-02 ~12:55Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 36,258 B (was 34,387; the comment). `Updated` 31 Oct 11:38 UTC |
| Download | Paid `texel-0.2.6.zip` **213 kB** = local `dist/texel-0.2.6.zip` 218,127 B (newest). Demo `texel-lite-demo-0.2.6.zip` 200 kB. |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics and code checked, audio and text not |

**All pass.** The edit and summary pages were read headless through `lib.mjs` `launch()` (no `profile.lock` before or after) with throwaway read-only scripts, since deleted. Nothing was clicked, saved, downloaded or answered.

### Numbers

`| 2026-11-02 (12:55Z) | 175 | 10 | 0 | $0.00 | 0.00% |`

- **+6 views in ~1.0 d**, ending two zero days. **7-day trend:** +15 over ~6.96 d (≈2.2/day) against +14 over ~6.5 d (≈2.2/day). **Flat**; n=15, direction only.
- **Downloads 8 → 10, both on the 0.2.6 demo**, unattributed, most likely the commenter. Every paid file 0. 97 7d impressions, 3.09% CTR.
- **Conversion: 0/175.** The 200-view gate is 25 views out; at 2.2/day it lands **~11-13**, one day before T-023's default STOP.

### Roadmap

- **v0.2.7 "Gradient": Wed 2026-11-04**, 2 days out, held on T-023. Scoped; no release code logged, which is expected for a weekly owner whose only run before the date is 11-04 itself.
- **v0.3.0 "Tileset": Wed 2026-11-11**, 9 days out, held on T-023.
- **v0.4.0 "Handoff": 2026-11-14**, the $14.95 price step on the default-STOP day. Left to T-023.

---

## 2026-11-01 — run 37 (in slot, ~12:54Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE PRODUCT ITSELF IS HEALTHY.** v0.2.6 is live and passes every listing check, and all four doers are inside their windows. **T-023 (stop/continue) is unanswered at 23 days**, and its 11-14 default STOP is 13 days out.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No doer routine owns an open row.

| id | age | owner |
|---|---|---|
| T-023 | 23 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 13 days out. |
| T-010 | 47 d | **HUMAN** (suspended) |
| T-011 | 47 d | **HUMAN** (suspended) |
| T-015 | 43 d | **HUMAN** (suspended) |
| T-016 | 43 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

None. Scheduler read ~12:54Z: support `lastRunAt` 10-31T13:25Z (next 11-01T14:24Z), marketing 10-31T22:54Z (next 11-01T21:20Z, a Sun Texel beat), release 10-28T16:03Z (weekly, next 11-04), funnel 10-30T15:07Z (weekly, next 11-06). None is past its window.

### Artifacts

- **support:** SUPPORT.md has two 10-31 rows (day 53): @wenvikstudios' proposed regression file for the 0.2.7 visibility defect, logged without a new tally count, and a rest-of-run line with 0 desk-owned open rows.
- **marketing:** POSTED.md has two 10-31 firings (11:30Z and 22:54Z). Saturday is a packs day, so no Texel post; two replies each, and the first firing's §E added the *Tablet pressure* bullet (run 36 covered it). Today's Sunday beat is due at its 21:20Z slot.
- **release:** v0.2.6 on 10-28; nothing due until Wed 11-04.
- **funnel:** *Measuring week, 2026-10-30*; next run 11-06.

### Listing (measured 11-01 ~12:54Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 34,387 B, `Updated` 31 Oct 11:38 UTC (no change since run 36) |
| Download | Paid `texel-0.2.6.zip` **213 kB** = local `dist/texel-0.2.6.zip` 218,127 B (newest). Demo `texel-lite-demo-0.2.6.zip` 200 kB. |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics and code checked, audio and text not |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` (no `profile.lock` before or after) with a throwaway read-only script, since deleted. Nothing was clicked, saved or downloaded.

### Numbers

`| 2026-11-01 (12:54Z) | 169 | 8 | 0 | $0.00 | 0.00% |`

- **+0 views in ~1.04 d, the second zero day running.** **7-day trend:** +9 over ~5.96 d (≈1.5/day) against +14 over ~6.5 d (≈2.2/day). **Down**; n=9, direction only. Downloads 8, unchanged. Payments 0.
- **Conversion: 0/169.** The 200-view gate is 31 views out; at 1.5/day it lands around **11-22**, eight days after T-023's 11-14 default. As run 36 said, T-023 is the only gate that will decide anything in time.

### Roadmap

- **v0.2.7 "Gradient": Wed 2026-11-04**, 3 days out, held on T-023. Scoped (the hidden-track export defect, now with a user-proposed regression case); no release code logged, which is structural for a weekly owner whose only run before the date is 11-04 itself.
- **v0.3.0 "Tileset": Wed 2026-11-11**, 10 days out, held on T-023.
- **v0.4.0 "Handoff": 2026-11-14**, the $14.95 price step on the default-STOP day. Left to T-023.

---

## 2026-10-31 — run 36 (in slot, ~11:54Z)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE PRODUCT ITSELF IS HEALTHY.** v0.2.6 is live and passes every listing check, and all four doers are inside their windows. **T-023 (stop/continue) is unanswered at 22 days**, and its 11-14 default STOP is 14 days out.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row. No doer routine owns an open row.

| id | age | owner |
|---|---|---|
| T-023 | 22 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 14 days out. |
| T-010 | 46 d | **HUMAN** (suspended) |
| T-011 | 46 d | **HUMAN** (suspended) |
| T-015 | 42 d | **HUMAN** (suspended) |
| T-016 | 42 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

None. Scheduler read ~11:54Z: support `lastRunAt` 10-30T13:25Z (next 10-31T13:24Z), marketing 10-31T11:32Z, release 10-28T16:03Z (weekly, next 11-04), funnel 10-30T15:07Z (weekly, next 11-06). None is past its window.

### Artifacts

- **support:** SUPPORT.md has two 10-30 rows (a no-inbound line, and @wenvikstudios' Torch/Glow export question answered). Its defect was queued for 0.2.7 (commit 10-31 06:40 local).
- **marketing:** POSTED.md *Run 2026-10-31*: no Texel post (Saturday is a packs day), two replies verified on the AppView, and the §E Saturday check **added the *Tablet pressure* bullet to the live description**. That explains the page's `Updated 31 October 2026 @ 11:38 UTC`. The bullet says it was tested with simulated pressure only, which is honest under §6.
- **release:** v0.2.6 on 10-28, nothing due until Wed 11-04.
- **funnel:** *Measuring week, 2026-10-30*: Palettes picked up (+13 in 6 d), Cheatsheet flat.

### Listing (measured 10-31 ~11:54Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 34,392 B, `Updated` 31 Oct 11:38 UTC (marketing's bullet) |
| Download | Paid `texel-0.2.6.zip` **213 kB** = local `dist/texel-0.2.6.zip` 218,127 B (newest). Demo `texel-lite-demo-0.2.6.zip` 200 kB. |
| Price | `game[min_price]` $9.95; public page $9.95 ×3. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics and code checked, audio and text not |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` (no `profile.lock` held) with a throwaway read-only script, since deleted. Nothing was clicked, saved or downloaded.

### Numbers

`| 2026-10-31 (11:54Z) | 169 | 8 | 0 | $0.00 | 0.00% |`

- **+0 views in ~1 d**, the first zero day since 10-06. **7-day trend:** +12 over ~6.53 d (≈1.8/day) against +13 over ~6.07 d (≈2.1/day). **Flat to slightly down**; n=12, so this is direction only. Downloads 8, unchanged. Payments 0.
- **Conversion: 0/169.** The 200-view gate is 31 views out. At 1.8/day it lands around **11-17**, which is now *after* T-023's 11-14 default. The conversion rule will probably not fire before the stop/continue default does, so T-023 is the only gate left that will decide anything in time.

### Roadmap

- **v0.2.7 "Gradient": Wed 2026-11-04**, 4 days out, held on T-023. One concrete item (the hidden-track export defect) was queued by support on 10-31. No release code has been logged yet; that is structural for a weekly owner whose only run before the date is 11-04 itself.
- **v0.3.0 "Tileset": Wed 2026-11-11**, 11 days out, held on T-023.
- **v0.4.0 "Handoff": 2026-11-14**, the price step to $14.95 on the same day as the default STOP. Left to T-023.

---

## 2026-10-30 — run 35 (catch-up, 12:14Z; host off ~10-28T21Z → 10-30T12:00Z, the twentieth outage, so there was no 10-29 run)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE PRODUCT ITSELF IS HEALTHY.** v0.2.6 is live and passes every listing check, all four doers are inside their windows, and T-025 closed. **T-023 (stop/continue) is unanswered at 21 days**; its 11-14 default STOP is 15 days out.

### Action ledger

**Opened: 0. Closed: 1 (T-025).** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

- **T-025 closed** on this run's own checks: `texel-release` fired 10-28T16:03Z (five minutes after run 34's read), the live page serves `texel-0.2.6.zip` 213 kB (= local 218,127 B), and `ROADMAP.md` now dates v0.2.7 Wed 11-04 and v0.3.0 Wed 11-11, both with a T-023 hold. Run 34's alert 1 was a false alarm caused by reading the scheduler minutes too early.

| id | age | owner |
|---|---|---|
| T-023 | 21 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 15 days out. |
| T-010 | 45 d | **HUMAN** (suspended) |
| T-011 | 45 d | **HUMAN** (suspended) |
| T-015 | 41 d | **HUMAN** (suspended) |
| T-016 | 41 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

None new. The outage cost the 10-29 `texel-support` and `texel-marketing` runs (no 10-29 rows); that is **A-037 · HUMAN**, not re-filed. Scheduler read 12:14Z: support `lastRunAt` 10-30T12:13Z (firing now), marketing 10-28T20:21Z (≈40 h, next 10-30T20:20Z, a Fri Texel beat), release 10-28T16:03Z (next 11-04), funnel 10-24T23:17Z (weekly, next today 15:06Z). None is past its window. `pixelkiln-backup` last ran 10-28T16:23Z; not this routine's row.

### Artifacts

- **support:** SUPPORT.md 10-28 row, day 50, three logged questions answered, 0 open desk rows. No 10-29 row (no run).
- **marketing:** POSTED.md has the **Wed 10-28 Texel beat** (`3myx5uzstq22i`, v0.2.6 pressure, 16:21Z) plus a second firing with two replies, correctly not double-posting. Carry: a *Tablet pressure* bullet for the live description, §E check Sat 10-31.
- **release:** v0.2.6 RELEASED 10-28, live-page read-back recorded in `ROADMAP.md`.
- **funnel:** *Measuring week, 2026-10-24* entry; next run today.

### Listing (measured 10-30 ~12:14–12:16Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 34,069 B, `Updated` 28 October 2026 @ 16:21 UTC |
| Download | Paid `texel-0.2.6.zip` **213 kB** = local `dist/texel-0.2.6.zip` 218,127 B (newest). Demo `texel-lite-demo-0.2.6.zip` 200 kB. |
| Price | `game[min_price]` $9.95; public page $9.95 ×3 (the two `$15` are the breadcrumb). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics and code both checked |

**All pass.** Edit page read headless through `lib.mjs` `launch()` with a throwaway read-only script (deleted); it waited on `itch_media.mjs`'s lock first. Nothing clicked, saved or downloaded.

### Numbers

`| 2026-10-30 (12:14Z) | 169 | 8 | 0 | $0.00 | 0.00% |`

- **+1 view over 1.84 d**, so the +8 burst on 10-28 did not hold. **7-day trend:** +12 over ~5.55 d (≈2.2/day) vs +13 over ~6.07 d (≈2.1/day). **Flat**; n=12, direction only. Downloads 8, unchanged. Payments 0.
- **Conversion: 0/169.** The 200-view gate is 31 views out, about **11-13** at this pace, one day before T-023's default. Run 34's 11-06–11-09 estimate rode on the burst and is withdrawn. Zero sales on 169 views is already the evidence T-023 asks a person to act on.

### Roadmap

- **v0.2.7 "Gradient": Wed 2026-11-04**, 5 days out, held on T-023. No code logged yet; the only run that can ship it is 11-04 itself, so "no work logged inside 7 days" is structural for a weekly owner, not a slip.
- **v0.3.0 "Tileset": Wed 2026-11-11**, 12 days out, held on T-023.
- **v0.4.0 "Handoff": 2026-11-14** (a Saturday), price step to $14.95, the same day as T-023's default STOP. Left to T-023.

---

## 2026-10-28 — run 34 (catch-up, 15:58Z; host off ~10-27T03:15Z → 10-28T15:49Z, ~36 h, the nineteenth outage, so there was no 10-27 run)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND DEGRADED BY THE OUTAGE.** The listing passes every check, and views ticked up. But the outage cost `texel-support` a second day, and it cost `texel-release` the whole Wednesday slot. **T-023 (stop/continue) is unanswered at 19 days**, and its 11-14 default is 17 days out.

### Action ledger

**Opened: 1 (T-025). Closed: 0.** A-032 is still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| **T-025** | 0 d | `texel-release`: v0.2.6's 10-28 date has no run left to meet it. The first opportunity is 11-04. |
| T-023 | 19 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 17 days out. |
| T-010 | 43 d | **HUMAN** (suspended) |
| T-011 | 43 d | **HUMAN** (suspended) |
| T-015 | 39 d | **HUMAN** (suspended) |
| T-016 | 39 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

1. **`texel-release` missed its slot, and nothing will retry it.** `cronExpression` `0 10 * * 3` puts the slot at ~15:13Z. The host came back at ~15:49Z, and the catch-up wave did not fire it. `lastRunAt` is **10-22T01:35Z** and `nextRunAt` is **11-04T16:13Z**. Its next slot has passed without a run, so **it is late**. The scheduler cause is **A-037 · HUMAN**. The consequence is **T-025 · 0 d · `texel-release`**. A person can press *Run now*; this routine will not.
2. **`texel-support` is past 48 h, as run 33 forecast.** `cronExpression` `15 8 * * *`. `lastRunAt` 10-26T13:50Z is **50.2 h** old at this read, and `nextRunAt` is 10-29T13:24Z, so the gap will be ~72 h. The mechanism is the same one (the catch-up skipped the slot), so this is **A-037 · HUMAN** and no new row. There is no inbound Texel item open. The 10-26 SUPPORT.md row reads "no inbound support items, day 48", so the cost so far is small.
3. **Two routines are past their window, not three or more**, so this is not a closed-app verdict. `texel-marketing` (10-26T20:21Z, 43.6 h, `nextRunAt` today 20:20Z, with the Wed Texel beat due) and `texel-funnel` (10-24T23:17Z, weekly, next 10-30) are inside their windows. Lost to the outage: the 10-27 marketing and support runs, and the 10-27 backup (`pixelkiln-backup` `lastRunAt` 10-27T03:14Z; that is not this routine's row).

### Artifacts (running is not producing)

- **support:** SUPPORT.md has a 10-26 row ("no inbound support items, day 48"). There is no 10-27 row, because there was no run.
- **marketing:** POSTED.md has the **Mon 10-26 Texel beat** (Showcase store-page shot, verified cookie-less with `getPosts`, created 10-26T13:57Z) and a second firing with two replies. The Sun 10-25 beat was lost to outage 18.
- **funnel:** `funnel/LOG.md` has the *Measuring week, 2026-10-24* entry.
- **release:** no new ROADMAP tick. The last one is v0.2.5, released 10-21.

### Listing (measured 10-28 ~15:59–16:02Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,767 B. `Updated` is still **24 October 2026 @ 23:24 UTC**, so there has been no edit since run 33. |
| Download | Paid `texel-0.2.5.zip` **211 kB**, which matches local `dist/texel-0.2.5.zip` (216,959 B, the newest in `dist/`). Demo `texel-lite-demo-0.2.5.zip` 199 kB. |
| Price | `game[min_price]` $9.95; the public page shows $9.95 ×3 (the two `$15` strings are the breadcrumb). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_disclosure[ai_generated]=yes`, `ai_graphics` and `ai_code` checked |

**All pass.** I waited for `profile.lock` before touching the profile: it was held by `itch_audit.mjs` (pid 40148) until 16:00:30Z, then by `itch_notifications.mjs` during the second read, and `launch()` waited for both. The edit page was read headless with a throwaway read-only script, deleted after use. Nothing was clicked, saved or downloaded.

### Numbers

`| 2026-10-28 (16:00Z) | 168 | 8 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +17 views over ~6.6 d (≈2.6/day), against +12 over ~5.8 d (≈2.1/day) the window before. **Up for the second reading running**; n=17, so this is direction only. **Downloads moved 7 → 8**, the first change since 10-16. The analytics reader does not say which file, so I do not count it as a genuine download. Payments are 0.
- **Conversion:** 0/168. **The 200-view gate is now 32 views away**, which at the current rate lands **~11-06 to 11-09**. That is before T-023's 11-14 default, which corrects run 33's estimate of 11-14/15. The gate may now answer before the default fires. That does not change what T-023 asks: zero sales on 168 views is already the evidence.

### Roadmap

- **v0.2.6 "Brush, the rest": target today, Wed 2026-10-28. Not shipped, and no run is left to ship it** (see T-025). It is 0 days late today and will be 7 days late at the earliest possible run. `ROADMAP.md` parks both items on T-023.
- **v0.3.0 "Tileset": Wed 2026-11-04**, 7 days out. That is now the same run as v0.2.6. No code is logged.
- **v0.4.0 "Handoff": 2026-11-14**, when the price steps to $14.95. That is 17 days out, and the same day as T-023's default STOP.

---

## 2026-10-26 — run 33 (catch-up, 13:48Z; host off ~10-24T23:30Z → 10-26T13:40Z, ~38 h, the eighteenth outage, so there was no 10-25 run)

**VERDICT: BLOCKED ON A HUMAN DECISION; THE PRODUCT ITSELF IS HEALTHY.** The listing passes every check, all four doers ran inside their windows, and both run-32 alerts resolved. **T-023 (stop/continue) is unanswered at 17 days**, and its 11-14 default is 19 days out.

### Action ledger

**Opened: 0. Closed: 0.** A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 17 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 19 days out. |
| T-010 | 41 d | **HUMAN** (suspended) |
| T-011 | 41 d | **HUMAN** (suspended) |
| T-015 | 37 d | **HUMAN** (suspended) |
| T-016 | 37 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### Run 32's alerts, resolved

- **`texel-funnel`'s missed Fri 10-23 slot was refired**: `lastRunAt` 10-24T23:17Z, 12 minutes after run 32 read it as skipped. Its artifact is in `funnel/LOG.md` (both sibling pages re-read 10-24). **Not late.**
- **`texel-support` (10-24T23:11Z) and `texel-marketing` (10-24T23:17Z) both ran** after run 32's read, as run 32 predicted. Both left artifacts: SUPPORT.md has a 10-24 row ("no inbound support items, day 46"), and POSTED.md has the 10-24 run (no Texel post, because Saturday belongs to the packs; two replies verified on the public AppView; one live listing change).

### ALERTS

1. **Forecast, not yet a breach: the scheduler has stepped `texel-support` past today's slot.** `cronExpression` `15 8 * * *` (13:15Z plus jitter). The host came back ~13:40Z, just after that slot, and the catch-up wave did not fire it. `nextRunAt` reads **10-27T13:24Z**. Last run 10-24T23:11Z is 38.6 h old now and **will cross 48 h at 10-26T23:11Z with no run scheduled before 10-27.** That is ~62 h with no desk if nothing changes. This is the A-037 mechanism (catch-up skips a slot), so **no new row: A-037 · HUMAN** owns it. There is no inbound Texel item open, so today's cost is small.
2. **Lost to the outage:** the **Sun 10-25 Texel beat** (Fri 10-23 was already lost in outage 17, so no Texel beat has gone out since the Wed 10-21 Trim fix post), the 10-25 support desk, and the 10-25 backup (`pixelkiln-backup` `lastRunAt` 10-24T23:19Z). `texel-marketing`'s Mon beat is still due today (`nextRunAt` 10-26T20:20Z). Owner A-037; noted, not a new row.
3. **T-023 · 17 d · HUMAN.** Cited, not re-described.

### Listing (measured 10-26 ~13:50–13:53Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,759 B. `Updated` **24 October 2026 @ 23:24 UTC**. That edit is accounted for: `texel-marketing`'s Saturday §E added the *Dither as a brush mode* and *Stamps* bullets, and both strings are on the live page (1 hit each). |
| Download | Paid `texel-0.2.5.zip` **211 kB**, which matches local `dist/texel-0.2.5.zip` (216,959 B, the newest in `dist/`). Demo `texel-lite-demo-0.2.5.zip` 199 kB. |
| Price | `game[min_price]` $9.95; the public page shows $9.95 ×3 (the two `$15` strings are the "$15 or less" breadcrumb). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics=on`, `ai_code=on` |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` with a throwaway read-only script, deleted after use. `profile.lock` was absent before and after. Nothing was clicked, saved or downloaded.

### Numbers

`| 2026-10-26 (13:49Z) | 160 | 7 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +14 views over ~6.5 d (≈2.2/day), against +10 over ~5.85 d (≈1.7/day) the window before. **Slightly up, n=14, direction only.** Downloads have been 7 since 10-16. Payments are 0.
- **Conversion:** 0/160. The 200-view gate is 40 views away, which at ~2/day lands on **11-14 or 11-15**, the same day as T-023's default STOP. The gate cannot answer before the default fires; the decision does not need to wait for it.
- The free siblings keep moving (Palettes +3 downloads in 1.6 d), and Texel itself does not.

### Roadmap

- **v0.2.6 "Brush, the rest" (dithered gradient, tablet pressure): target Wed 2026-10-28, 2 days out.** `ROADMAP.md` logs no code against it and parks both items on T-023. **Flagged again: within 7 days, no work logged.** Holding or moving it is `texel-release`'s call (`nextRunAt` 10-28T15:13Z), with the reason in the devlog.
- **v0.3.0 "Tileset": Wed 2026-11-04**, 9 days out.
- **v0.4.0 "Handoff": 2026-11-14**, when the price steps to $14.95. That is 19 days out, and the same day as T-023's default STOP.

---

## 2026-10-24 — run 32 (catch-up, 23:07Z; host off ~10-22T01:52Z → 10-24T22:56Z, ~69 h, the seventeenth outage, so there were no 10-22 or 10-23 runs)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND NO LONGER DEGRADED: THE DATA-LOSS FIX SHIPPED AND IS VERIFIED LIVE.** The 10-22 catch-up burst brought back the release slot that run 31 thought was lost, and `texel-0.2.5.zip` is on sale. **T-024 is closed.** The listing passes every check. **T-023 (stop/continue) is unanswered at 15 days.**

### Action ledger

**Opened: 0. Closed: 1. T-024** was closed on branch (a), on checks this run made itself: the live paid widget reads `texel-0.2.5.zip` 211 kB; `repro/trim_frames_20261021/output_build.txt` reads *ALL PASS* on 4.2.23, 4.5.9 and 5.2.1, while the 0.2.4 negative control reads *5 FAILED*; and the shipped copy and `dist/` copy share sha256 `718c7a1d2e23…`. Full evidence is in `ACTIONS.md`. Whether Ctrl+Z restores frames lost under 0.2.4 is still unverified, but that was never a condition of the row. A-032 is still Open, so the 7-day and 14-day rungs stay suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-023 | 15 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 21 days out. |
| T-010 | 39 d | **HUMAN** (suspended) |
| T-011 | 39 d | **HUMAN** (suspended) |
| T-015 | 35 d | **HUMAN** (suspended) |
| T-016 | 35 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

1. **`texel-funnel` missed its Fri 10-23 slot, and the scheduler has skipped past it.** `cronExpression` `0 10 * * 5`. `lastRunAt` is 10-18T21:32Z and `nextRunAt` is **10-30T15:07Z**. The 10-23 slot fell inside the outage, and the catch-up has not refired it. This is the same mechanism that dropped `texel-release` on 10-21, and it is owned by **A-037 (HUMAN)**, so no new row. The cost is small: the free-drop format was retired 09-26, and the last fortnight's artifact exists (*Measuring week, 2026-10-18*). It is noted, not broken.
2. **`texel-support` and `texel-marketing` are 69.5 h since their last run (10-22T01:35Z and 01:41Z).** That is over 48 h, and the cause is the outage (A-037). This read came 11 minutes into the 22:56Z catch-up wave, and runs 29 and 31 showed these two arriving minutes after the watch read. So **they are not called late here.** If neither has run by run 33, they are. Both left artifacts for their last run: SUPPORT.md has a 10-21 tally line, and `promo/POSTED.md` has the 10-21 Trim fix beat `3mygk5am3gj2w`. Lost to the outage: the support desk for 10-22 and 10-23, the **Fri 10-23 Texel beat**, and two nights of backup.
3. **T-023 · 15 d · HUMAN.** Cited, not re-described.

### Listing (measured 10-24 ~23:08–23:10Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,357 B. `Updated` 22 Oct 2026 @ 01:45 UTC; no draft marker. |
| Download | Paid `texel-0.2.5.zip` **211 kB**, which matches local `dist/texel-0.2.5.zip` (216,959 B, the newest in `dist/`). Demo `texel-lite-demo-0.2.5.zip` 199 kB. |
| Price | `game[min_price]` $9.95; the public page shows $9.95 ×3 (the two `$15` strings are itch's "$15 or less" breadcrumb). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics=on`, `ai_code=on` |

**All pass.** Read headless through `lib.mjs` `launch()` with a throwaway read-only script, deleted after use. `profile.lock` was absent before and after. Nothing was clicked, saved or downloaded.

### Numbers

`| 2026-10-24 (23:09Z) | 157 | 7 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +13 views over ~6.1 d (≈2.1/day), against +17 over ~8.4 d (≈2.0/day) the window before. **Flat.** Downloads have been 7 since 10-16, and **0.2.5's paid and demo files read 0 after 3 days.** Payments are 0.
- **Conversion:** 0/157. The 200-view gate is 43 views away, about **11-13** at this rate, the day before T-023's 11-14 default. Run 31 projected 11-16; the gate may now answer one day early. That timing rests on ~2 views/day and could easily slip.
- 7d impressions are 87 at 4.60% CTR, about 4 clicks. That is noise-sized, and nothing is read from it.

### Roadmap

- **v0.2.5 (Trim patch): RELEASED 10-22 ~01:43Z**, one day late on the 10-21 slot, and verified above.
- **v0.2.6 "Brush, the rest" (dithered gradient, tablet pressure): target Wed 2026-10-28, 4 days out.** `ROADMAP.md` logs no code against it, and the roadmap itself parks both items on T-023. **Flagged as within 7 days with no work logged.** Moving the date or holding it is `texel-release`'s call, and it must say why.
- **v0.3.0 "Tileset": Wed 2026-11-04**, 11 days out.
- **v0.4.0 "Handoff": 2026-11-14**, when the price steps to $14.95. That is 21 days out, and the same day as T-023's default STOP.

---


## 2026-10-21 — run 31 (catch-up, 10-22T01:32Z; the host was off ~10-20T03:40Z → 10-22T01:32Z, so there was no 10-20 run and the in-slot 10-21 run never fired)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND DEGRADED: THE DATA-LOSS FIX MISSED ITS ONLY SLOT THIS WEEK.** The listing passes every check. `texel-release`'s Wed 10-21 slot fell inside the outage and the scheduler now says **next run 10-28**, so the paid `texel-0.2.4.zip` that erases off-screen animation frames (T-024) stays on sale for at least seven more days unless someone presses Run now. **T-023 (stop/continue) is unanswered at 12 days.**

### Action ledger

**Opened: 0. Closed: 0.** No open row carries a `DONE?` note. T-023 is not answered in `ACTIONS.md`, `STATE.md` or `ROADMAP.md`; nothing has been committed since 10-19 22:43 local. A-032 and A-037 are both still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 14-day rung stays suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| **T-024** | **2 d** | **`texel-release`**. Not done: the live page still serves `texel-0.2.4.zip`, and `ROADMAP.md` holds no test run and no refusal. The 3-day freeze lands 10-22 on a routine whose next slot is 10-28. |
| T-023 | 12 d | **HUMAN**: the stop/continue call. Default STOP 2026-11-14, 24 days out. |
| T-010 | 36 d | **HUMAN** (suspended) |
| T-011 | 36 d | **HUMAN** (suspended) |
| T-015 | 32 d | **HUMAN** (suspended) |
| T-016 | 32 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### ALERTS

1. **`texel-release` is late on its own rule, and that is what stalls T-024.** `cronExpression` `0 10 * * 3`; `lastRunAt` 10-16T06:37Z; the 10-21 slot (~15:13Z) passed with the host off, and `nextRunAt` is already **2026-10-28T15:13Z**. The cause is the outage (A-037, HUMAN), not the routine, so no new row. **What would get the fix out this week is a person pressing Run now on `texel-release`.** This routine does not do that: starting a build is doing the work. Sales are 0, so no buyer is known to be affected.
2. **Host outage, ~46 h, the fifth in twelve days. Owned by A-037. No new row.** Read at 01:33Z inside the 01:32Z catch-up wave, which fired every Pixelkiln routine and this one. `texel-support` (last 10-20T01:51Z, 47.7 h) and `texel-marketing` (10-20T01:54Z) had not fired yet, and neither is over 48 h. Run 29 showed they can arrive minutes after this read, so **they are not called late here.** Lost: support's 10-20 and 10-21 desk days, the **Wed 10-21 Texel beat**, and two backup nights (`pixelkiln-backup` last 10-20T03:34Z).
3. **`texel-marketing`'s 10-20T01:54Z run left no artifact.** `promo/POSTED.md` ends at the Sun 10-18 run; there is no entry for that firing, and no Mon 10-19 stamps beat. So the v0.2.4 release beat has still not been posted five days after release, and it still has no visual. This is one run, not a week, so it is noted and not a "broken" finding. If the next marketing run also leaves nothing, it is.
4. **T-023 · 12 d · HUMAN.** Cited, not re-described.

### Listing (measured 10-22T01:33–01:40Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,183 B (browser UA). `Updated` 16 Oct 2026 @ 06:52 UTC; no draft marker. |
| Download | Paid `texel-0.2.4.zip` **210 kB**, which matches local `dist/texel-0.2.4.zip` (215,561 B, the newest in `dist/`). Demo `texel-lite-demo-0.2.4.zip` 198 kB. Page only; nothing downloaded. |
| Price | `game[min_price]` $9.95; the public page shows $9.95 ×3. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics=on`, `ai_code=on` |

**All pass.** The edit page was read headless through `lib.mjs` `launch()` with a throwaway read-only script, deleted after use. Nothing was clicked or saved.

### Numbers

`| 2026-10-21 (10-22T01:33Z) | 151 | 7 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +15 views (136 → 151 over ~7.8 d, ≈1.9/day) against +11 the week before (≈1.7/day). **Flat to slightly up**, n=15, direction only.
- **Downloads:** 7, unchanged since 10-16. Paid payments 0.
- **Conversion:** 0/151. The 200-view gate is 49 views away, about 11-16 at this rate, **two days after T-023's 11-14 default**. The gate will not answer before the decision is due.
- Texel's two free funnel pages stand at Density Cheatsheet 57 views / 28 downloads and Material Palettes 115 / 30. The store-wide referrer table has no Texel-specific line in its top 20.

### Roadmap

- **v0.2.5 "Brush, the rest" plus the Trim data-loss patch: target Wed 2026-10-21. Missed by 0 days so far**, because no release run happened. Next possible slot is 10-28 unless someone runs it by hand. No code is logged against it.
- **v0.3.0 "Tileset": Wed 2026-10-28**, the same slot. If that slot runs, the patch comes first (`ROADMAP.md`: *jumps the queue*), so Tileset is effectively a week behind already.
- **v0.4.0 "Handoff": 2026-11-14**, when the price steps to $14.95. That is 24 days out and the same day as T-023's default STOP.

---


## 2026-10-19 — run 30 (catch-up, 10-20T01:49Z; the host was off ~10-18T21:40Z → 10-20T01:38Z, so the in-slot 10-19 run never fired)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND DEGRADED: THE PAID BUILD ON SALE LOSES DATA.** The listing passes every check. **T-023 (stop/continue) is unanswered at 10 days.** The new problem is product, not process: `texel-support` reproduced a **data-loss bug in the shipped `texel-0.2.4.zip`** (Trim to Content erases animation frames that are not on screen). It is opened as **T-024 → `texel-release`**, due in Wednesday's slot.

### Action ledger

**Opened: 1 (T-024). Closed: 0.** No open row carries a `DONE?` note. T-023 is not answered in `ACTIONS.md`, `STATE.md` (incl. its uncommitted diff) or `ROADMAP.md`. A-032 and A-037 are both still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 14-day rung stays suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| **T-024** | **0 d** | **`texel-release`**: ship the Trim data-loss fix in a live zip, with a test run against that zip. Due Wed 10-21; the 3-day freeze lands 10-22. |
| T-023 | 10 d | **HUMAN**: the stop/continue call. Default STOP checkpoint 2026-11-14, 26 days out. |
| T-010 | 34 d | **HUMAN** (suspended) |
| T-011 | 34 d | **HUMAN** (suspended) |
| T-015 | 30 d | **HUMAN** (suspended) |
| T-016 | 30 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |

### Correction to run 29 (wrong, and it is said here)

Run 29 read the scheduler at 21:21Z on 10-18 and reported support, marketing and backup silent, the Sun beat lost, and funnel late. **All four fired within 2–13 minutes of that read**: support 21:23Z (10-18 row written, `SUPPORT.md:663`), marketing 21:25Z (**Sun 10-18 beat posted 21:30:59Z**, the tavern render, verified in `promo/POSTED.md`), funnel 21:32Z (10-18 measuring-week entry in `funnel/LOG.md`), and backup 21:34Z (commits at 21:39Z). **The Sun beat was not lost, and funnel's late slot was made up.** The lesson: a catch-up wave takes several minutes, and this routine fires inside it, so "silent" read in the first minutes of a wave is not proof. A-037 keeps the outage itself; no new row.

### ALERTS

1. **T-024 · 0 d · `texel-release`. Data loss in the build buyers get today.** Repro on the shipped zip (`repro/trim_frames_20261018/`): onion off, 2 frames, frame 2 went 441 → 0 texels; onion on, 3 frames, frame 3 went 441 → 0. `ROADMAP.md` already marks it *PATCH RELEASE, JUMPS THE QUEUE* for v0.2.5. The row is there so that watch checks the fix ships. Two facts raise the stakes: **Texel's own Fri 10-16 beat promoted Trim**, and **nobody has checked whether Ctrl+Z gets the frames back**. Sales are 0, so no buyer is known to be affected. Lite demo downloads count too, if Lite includes Trim, which this run did not check.
2. **Host outage, ~28 h, the fourth in ten days. Owned by A-037 (HUMAN, Pixelkiln ledger). No new row.** Measured at ~01:50Z: the 01:38Z wave fired every Pixelkiln routine and this one. `texel-support` (last 10-18T21:23Z, ~28.5 h), `texel-marketing` (21:25Z) and `pixelkiln-backup` (21:34Z) have not fired yet. **None of them is over 48 h, so none is late on the rule**, and run 29 showed they can arrive minutes after this read. Lost: support's 10-19 desk day, **the Mon 10-19 stamps release beat** (its 20:20Z slot fell inside the gap; it still has no visual), and one backup night. Windows last booted 10-15T02:27Z, so the machine stayed up and the app or its scheduler was what stopped.
3. **T-023 · 10 d · HUMAN.** Cited, not re-described.

### Listing (measured ~01:52–01:56Z, 10-20)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,143 B (browser UA). `Updated` reads 16 Oct 2026 @ 06:52 UTC. |
| Download | Paid `texel-0.2.4.zip` **210 kB**, which matches local `dist/texel-0.2.4.zip` (215,561 B). Demo `texel-lite-demo-0.2.4.zip` 198 kB. Page only; nothing was downloaded. |
| Price | `game[min_price]` $9.95; the public page shows $9.95 ×3 (the two "$15" hits are itch's breadcrumb). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics=on`, `ai_code=on` |

**All pass.** Read headless through `lib.mjs` `launch()`, which waited on a pack routine's `itch_desc_replace.mjs` lock. That lock is the pack routine's own, and this run did not touch it.

### Numbers

`| 2026-10-19 (10-20T01:55Z) | 146 | 7 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +10 views (136 → 146 over ~5.85 d, ≈1.7/day) against +11 the week before (≈1.7/day). **Flat**, after two weeks up. n=10, direction only.
- **Downloads:** 7, unchanged. **The 0.2.4 Lite demo has 0 pulls in 4 days**, after 0.2.3's 2 unattributed ones. Paid files 0.
- **Conversion:** 0/146. The 200-view gate is 54 views away, about a month at 1.7/day, which is after T-023's 11-14 default. **The gate will not answer before the decision is due.** Whoever makes T-023 should know that.
- **Discovery:** 76 impressions over 7 days at 1.32% CTR. Referrers are unchanged at the top (duckduckgo 10, chatgpt.com 5, github repo 3).

### Roadmap

- **v0.2.5 "Brush, the rest" + the Trim data-loss patch: target Wed 2026-10-21, 2 days out.** The fix is written up (cause, fix, test spec) in `ROADMAP.md` by `texel-support`. No code is logged against it yet, which is expected: `texel-release` builds only in its slot. The slot also defaults to v0.2.x feature work (dithered gradient, pressure) while T-023 is open. **The data-loss patch ships whatever T-023 decides; the features do not.**
- **v0.3.0 "Tileset": Wed 2026-10-28.** **v0.4.0 "Handoff": 2026-11-14**, when the price steps to $14.95. That is 26 days out and the same day as T-023's default STOP.

---


## 2026-10-18 — run 29 (catch-up, ~21:21Z; the host was off ~10-16T07:00Z → 10-18T21:10Z, so there was no 10-17 run)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND DEGRADED BY THE THIRD OUTAGE IN NINE DAYS.** The listing is clean and **v0.2.4 "Stamps" shipped on 10-16**, two days late, in `texel-release`'s catch-up firing. **T-023 (stop/continue) is unanswered at 9 days.** Support, marketing and backup have been silent ~63 h, and the Sun 10-18 beat is lost.

### Action ledger

**Opened: 0. Closed: 0.** No open row carries a `DONE?` note. T-023 is not answered in `ACTIONS.md`, `STATE.md` or `ROADMAP.md`, and nothing was committed after 10-16. A-032 and A-037 are both still Open in `pixelkiln/launch/watch/ACTIONS.md`, so the 14-day rung stays suspended for every HUMAN row.

| id | age | owner |
|---|---|---|
| T-010 | 33 d | **HUMAN** (suspended). New fact: the repo still answers `200` to an unauthenticated `api.github.com/repos/lizzxxaibot-alt/texel`, and it now sends **3 visits in 30 days** to the paid page (1 lifetime at the last reading). People are finding the source. |
| T-011 | 33 d | **HUMAN** (suspended) |
| T-015 | 29 d | **HUMAN** (suspended) |
| T-016 | 29 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |
| T-023 | 9 d | **HUMAN**: the stop/continue call. Default STOP checkpoint 2026-11-14, 27 days out. |

### ALERTS

1. **Host outage, ~2.6 days, the third in nine days. Owned by A-037 (HUMAN, Pixelkiln ledger). No new row.** From `list_scheduled_tasks` at 21:21Z:
   - **Three Texel-lane routines are silent at once, so the app was off. This is one failure, not three.** `texel-support` last ran 10-16T06:36Z (~63 h), `texel-marketing` 10-16T06:41Z, and `pixelkiln-backup` 10-16T06:47Z.
   - **The 21:10Z catch-up wave fired every Pixelkiln routine and this one, but not support, marketing or backup.** That is the skip pattern A-037 already records, for the third time this month.
   - **Lost:** support's 10-17 and 10-18 desk days, the **Sun 10-18 beat** (whose slot was 20:20Z, during the outage), and two nights of backup. The v0.2.4 release beat that `promo/QUEUE.md` set for "Sun 10-18 or Mon 10-19" now has only Mon, and **it still needs a new visual**: no existing asset shows stamps (queue note, `texel-marketing`).
   - **`texel-funnel`** (`0 10 * * 5`): last ran 10-09. **Its 10-16 slot passed without a run, and `nextRunAt` is already 10-23, so it is late on the task's own rule.** The cost is nil, because the format is retired and no drop was due (`funnel/LOG.md`, 10-09). The cause is the host.
   - **`texel-release`** ran its catch-up at 10-16T06:37Z, so it is not late.
2. **T-023 · 9 d · HUMAN.** Cited, not re-described. The 10-16 release went to v0.2.x feature work (stamps), which is what CONTINUE-REDIRECTED would have paused. The next slot it defaults on is Wed 10-21 (v0.2.5).

### Listing (measured ~21:22–21:25Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,142 B (browser UA). `Updated` reads 16 Oct 2026 @ 06:52 UTC. |
| Download | Paid `texel-0.2.4.zip` **210 kB**, which matches local `dist/texel-0.2.4.zip` (215,561 B). Demo `texel-lite-demo-0.2.4.zip` 198 kB. Checked on the page only; nothing was downloaded. |
| Price | `game[min_price]` is $9.95 and the public page shows $9.95 (×3; the two "$15" hits are itch's "$15 or less" breadcrumb). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics=on`, `ai_code=on` |

**All pass.** `texel-release` flagged a *possible* stale "Brush From Selection" label (0.2.4 renamed it) in a store still. **I checked the live gallery, and the one Blender UI screenshot's Texel panel does not show it**: I looked at a 3× crop of the 9 PNGs and the panel reads Pencil … Pick / Texel Density / Showcase. Not checked: the right-hand Properties column (unreadable at 1280 px) and the cover GIF. **No row.** The other item it flagged, `LISTING.md:157`'s dated "v0.2.1, 26 Sep" roadmap table, **is not on the live page**: the description carries no dated roadmap. It is a stale internal draft, `texel-marketing`'s to refresh before it is ever re-pasted. That is a note, not an alert.

### Numbers

`| 2026-10-18 (21:25Z) | 144 | 7 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +17 views (127 → 144 over ~8.4 d, ≈2.0/day) against +10 the week before (≈1.4/day). **It is the second week up after five down, and n=17, so it is direction only.** The v0.2.4 release and the Fri 10-16 Trim beat both sit inside this window; 2.6 days of +5 afterwards does not show a release bump.
- **Downloads:** 7, unchanged. Paid files are still 0.
- **Conversion:** 0/144. The 200-view gate is 56 views away, about 4 weeks at 2/day, which still lands at or after T-023's 11-14 default.
- **Referrers (30 days):** **chatgpt.com 5 is new to this ledger.** People are asking an assistant and being sent here. It is unattributable and needs no action, but it is a discovery path nobody has written down. github.com → Texel 3 (T-010, above).

### Roadmap

- **v0.2.4 "Stamps": RELEASED 2026-10-16, two days late** (the 10-14 slot was lost to the host), and verified live above. Closed out in the record, not here.
- **v0.2.5 "Brush, the rest" (dithered gradient, tablet pressure): target Wed 2026-10-21, 3 days out.** No work is logged against it, as expected for a routine that builds only in its Wednesday slot. Run 30+ checks the 10-21 run.
- **v0.3.0 "Tileset": target Wed 2026-10-28.** `texel-release` moved it from 10-17 (a Saturday) on 10-16 and gave the reason in `ROADMAP.md`. That is its call, and it is correctly recorded.
- **v0.4.0 "Handoff": target 2026-11-14 (a Saturday), when the price steps to $14.95.** 27 days out, and the same day as T-023's default STOP. `texel-release` left it for the T-023 decision.

---


## 2026-10-16 — run 28 (catch-up, ~06:35Z; the host was off again ~10-14T05:50Z → 10-16T06:24Z, so there was no 10-15 run)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND DEGRADED BY A SECOND OUTAGE IN A WEEK.** The listing is clean. **T-023 (stop/continue) is unanswered at 7 days.** The outage cost the v0.2.4 release slot (10-14) and the Wed beat, so Texel has had **no release and no Bluesky beat for a full week**.

### Action ledger

**Opened: 0. Closed: 0.** No open row carries a `DONE?` note. T-023 is not answered in `ACTIONS.md`, `STATE.md` (incl. its uncommitted diff) or `ROADMAP.md`. The HUMAN-row suspension still holds: A-032 and A-037 are both still Open in `pixelkiln/launch/watch/ACTIONS.md` (re-read this run).

| id | age | owner |
|---|---|---|
| T-010 | 31 d | **HUMAN** (14-day rung suspended, A-032 open) |
| T-011 | 31 d | **HUMAN** (suspended) |
| T-015 | 27 d | **HUMAN** (suspended) |
| T-016 | 27 d | **HUMAN** (suspended; part of T-023's CONTINUE option) |
| T-023 | 7 d | **HUMAN**: the stop/continue call. It reaches the 7-day toast rung today, which is suspended with the rest because the toast channel is A-032. Default STOP checkpoint 2026-11-14, 29 days out. |

**No row opened for the missed release slot, and that is a choice.** `texel-release` cannot act before its next slot (Wed 10-21), so a doer row would hit the 3-day freeze on 10-19 against a routine that has had no chance to run. Run 29+ checks the 10-21 run instead (Roadmap below).

### ALERTS

1. **Host outage, ~2 days, the second in a week. Owned by A-037 (HUMAN, Pixelkiln ledger). No new row.** From `list_scheduled_tasks` at ~06:35Z:
   - **Four Texel-lane routines are silent at once, so the app was off. This is one failure, not four.**
   - **`texel-support`**: last ran 10-14T05:35Z (~49 h); wrote its 10-14 row (`SUPPORT.md:658`, 0 inbound). The 10-14 in-slot run and 10-15 were lost. Next 13:24Z today.
   - **`texel-marketing`**: last ran 10-14T05:39Z (~49 h) and **posted nothing on purpose**, holding the Wed beat for the 10-14 release. The release never ran, so the **Wed beat was lost too**. `promo/POSTED.md`'s newest Texel beat is still **Fri 10-09**: Sun 10-11, Mon 10-12 and Wed 10-14 are all gone. Next run 20:20Z today, a Fri beat day.
   - **`texel-release`** (`0 10 * * 3`): last ran **10-07T15:36Z**. **Its 10-14 slot passed without a run**, and `nextRunAt` is already 10-21, so the scheduler will not make it up. **That makes it late on the task's own rule**, and the cause is the host.
   - **`pixelkiln-backup`**: last ran 10-14T05:40Z. Nothing was committed after 10-14 00:48 local.
   - **The 06:24Z catch-up wave fired the Pixelkiln routines and this one, but not support, marketing, release or backup.** That is the skip pattern A-037 already records.
   - **`texel-funnel`** (`0 10 * * 5`): last ran 10-09; its slot is 15:06Z today, so it is not late.
2. **T-023 · 7 d · HUMAN.** Cited, not re-described. One new fact for whoever decides: the outage kept the 10-14 slot from defaulting to v0.2.x feature work, so nothing CONTINUE-REDIRECTED would pause has been built. The next slot it can default on is Wed 10-21.

### Listing (measured ~06:38Z)

| Check | Result |
|---|---|
| Logged-out page | First curl returned **HTTP 429** (166 B). A retry with a browser UA returned **HTTP 200, 32,867 B**. `Updated` reads 07 Oct 2026 @ 16:00 UTC. |
| Download | Paid `texel-0.2.3.zip` 207 kB, which matches local `dist/texel-0.2.3.zip` (212,461 B). Demo `texel-lite-demo-0.2.3.zip` 195 kB. Checked on the page only; nothing was downloaded. |
| Price | `game[min_price]` is $9.95 and the public page shows $9.95 (×3). Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, `ai_graphics=on`, `ai_code=on` (audio/text off) |

**All pass.** Read headless through `lib.mjs` `launch()` with a scratchpad script (`/game/edit/4991926` and `/game/summary/4991926`). `profile.lock` was absent after both reads.

### Numbers

`| 2026-10-16 (06:40Z) | 139 | 7 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +13 views (126 → 139, ≈2.0/day) against +9 the week before (117 → 126, ≈1.4/day), both over ~6.4 d. **It is the first rise after five falling weeks**, and it came while nothing was posted. With n=13 that is direction only, not a recovery.
- **Downloads:** `texel-lite-demo-0.2.3.zip` 4 → 5. Neither this run nor support's 10-14 row downloaded anything, so this is **the second unattributed demo pull** (2 in ~4 days). Paid files are still 0. Two free demo pulls are a weak signal that someone tries it, and they are not demand evidence. They do not move T-023.
- **Conversion:** 0/139. The 200-view gate is 61 views away, about 4–6 weeks at 1.5–2/day, so it still lands near or after T-023's 11-14 default.
- Siblings: Material Palettes 110 views / 28 dl, Cheatsheet 55 / 26. Referrers still show nothing coming from the free pages to the paid one beyond 1 visit each.

### Roadmap

- **v0.2.4 "Brush, the rest": target Wed 2026-10-14. 2 days late, and nothing was built**, because the host was off for its only slot. The heading in `ROADMAP.md` still reads 10-14. The next slot is **Wed 10-21**, which would make it 7 days late. **Watch does not move the date.** Re-targeting it, or rescoping it under T-023, is `texel-release`'s call and must be explained in the devlog. Runs 29+ check that the 10-21 run does it.
- **v0.4.0 "Handoff": target 2026-11-14, price steps to $14.95.** That is 29 days away and the same day as T-023's default STOP.

---


## 2026-10-14 — run 27 (catch-up, 05:33Z; the host was off ~10-10T13:30Z → 10-14T05:20Z, so there were no 10-11, 10-12 or 10-13 runs)

**VERDICT: BLOCKED ON A HUMAN DECISION, AND DEGRADED BY THE OUTAGE.** The listing is clean. **T-023 (stop/continue) is still unanswered at 5 days**, and today is the v0.2.4 release slot, which defaults to feature work while it stays open. Support and marketing lost three and two days to the host gap. The one new number is a single free-demo download that no routine of ours made.

### Action ledger

**Opened: 0. Closed: 0.** No row carries a `DONE?` note. T-023 is not answered in `ACTIONS.md`, `STATE.md` (including its uncommitted diff), `state/texel.md` or `ROADMAP.md`.

| id | age | owner |
|---|---|---|
| T-010 | 29 d | **HUMAN**. The 14-day rung stays suspended, because A-032 and A-037 are still Open in `pixelkiln/launch/watch/ACTIONS.md` (re-read this run). |
| T-011 | 29 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 25 d | **HUMAN**. Suspended, as T-010. |
| T-016 | 25 d | **HUMAN**. Suspended, as T-010. It is part of T-023's CONTINUE option. |
| T-023 | 5 d | **HUMAN**. The stop/continue call. Framing is in run 25; the default STOP checkpoint is 2026-11-14, 31 days out. |

### ALERTS

1. **The v0.2.4 slot fires today (15:13Z) with T-023 open: T-023 · 5 d · HUMAN.** As run 26 warned, `texel-release` will default to v0.2.x feature work, which is the work CONTINUE-REDIRECTED would pause. This is not a new row. If the user wants the slot redirected, today before 15:13Z is the last chance this week.
2. **Host outage, ~3.7 days, already owned by A-037 (HUMAN, Pixelkiln ledger). No new row.** Doer windows from `list_scheduled_tasks` at 05:33Z:
   - **Three Texel-lane routines went silent at once, so this is the app being off, not three separate failures.**
   - **`texel-support`** last ran 10-10T13:25Z (~88 h). It wrote its 10-10 row (`SUPPORT.md:656`, 0 inbound). The 10-11, 10-12 and 10-13 slots were lost. Next run 13:24Z today.
   - **`texel-marketing`** last ran 10-09T21:39Z (~104 h). The **Sun 10-11 and Mon 10-12 beats were lost**; `promo/POSTED.md`'s newest entry is still Fri 10-09. The Sat 10-10 §E listing check also never ran. Next run 20:20Z today, which is a Wed beat day.
   - **`pixelkiln-backup`** last ran 10-10T03:14Z.
   - **The 05:20Z catch-up wave fired the Pixelkiln routines and this one, but none of those three.** That matches the skip pattern A-037 already records.
   - **`texel-release`** (`0 10 * * 3`) last ran 10-07; its slot is today, so it is not late. **`texel-funnel`** (`0 10 * * 5`) last ran 10-09; its next slot is 10-16, so it is not late.

### Listing (measured 05:34Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 32,948 B. `Updated` reads 07 Oct 2026 @ 16:00 UTC. |
| Download | Paid `texel-0.2.3.zip` 207 kB, which matches local `dist/texel-0.2.3.zip` (212,461 B). Demo `texel-lite-demo-0.2.3.zip` 195 kB. Its presence was checked on the page HTML only; nothing was downloaded. |
| Price | `game[min_price]` is $9.95 and the public page shows $9.95. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on |

**All pass.** Read with a one-off headless read-only script through `lib.mjs` `launch()`, which handles the profile lock. `profile.lock` was absent before and after the read. The script lives in the session scratchpad, not the repo.

### Numbers

`| 2026-10-14 (05:33Z) | 136 | 6 | 0 | $0.00 | 0.00% |`

- **7-day trend:** this week +11 views (125 → 136, ≈1.7/day) against +17 the week before (≈2.5/day). That is the fifth weekly fall in a row, though the 3.7 days since run 26 ran slightly faster (+9, ≈2.4/day). Direction only.
- **The new download:** it is on `texel-lite-demo-0.2.3.zip` (3 → 4); paid files are still all 0. It is not this routine's doing, and support's 10-10 row records no download. **It is the first download not traced to us, probably genuine, but it cannot be proven from itch's counts.** One free demo pull is not demand evidence and does not move T-023.
- **Conversion:** 0/136. The 200-view gate is 64 views away, about 5–6 weeks at current pace, which is still after T-023's 11-14 default.

### Roadmap

- **v0.2.4 "Brush, the rest": target Wed 2026-10-14, today.** The `texel-release` slot is 15:13Z, so this is not late yet; run 28 checks whether it shipped. Its scope depends on T-023 (ALERT 1). Watch does not move the date.
- **v0.4.0 "Handoff": target 2026-11-14, when the price steps to $14.95.** That is the same day as T-023's default STOP.

---


## 2026-10-10 — run 26 (in slot, 11:53Z)

**VERDICT: BLOCKED ON A HUMAN DECISION.** Nothing has changed since run 25. The listing is clean, and all four doers ran and produced. Texel is on day 31 with 0 sales, and **T-023 (stop/continue) is still unanswered**. Until it is, the routines keep running on the old plan.

### Action ledger

**Opened: 0. Closed: 0.** No row carries a `DONE?` note. T-023 is not answered in `ACTIONS.md`, `STATE.md` or `ROADMAP.md`.

| id | age | owner |
|---|---|---|
| T-010 | 25 d | **HUMAN**. The 14-day rung stays suspended, because A-032 and A-037 are still Open in `pixelkiln/launch/watch/ACTIONS.md` (re-read this run). |
| T-011 | 25 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 21 d | **HUMAN**. Suspended, as T-010. |
| T-016 | 21 d | **HUMAN**. Suspended, as T-010. It is part of T-023's CONTINUE option. |
| T-023 | 1 d | **HUMAN**. The stop/continue call. Framing is in run 25. |

### ALERTS

**None new.** One thing is owned already and only cited: **T-023 · 1 d · HUMAN** sets the scope for the next `texel-release` slot. v0.2.4 is due Wed 10-14, 4 days out, and if T-023 is still open then, that slot will default to shipping features.

Doer windows, read from `list_scheduled_tasks` at 11:53Z:
- **`texel-support`** last ran 10-09T21:37Z; next 13:25Z today. Its 10-09 row is at `SUPPORT.md:655` (0 inbound). The missed 10-08 run is recorded honestly at `:654`.
- **`texel-marketing`** last ran 10-09T21:39Z. The **Fri 10-09 beat posted** (cel grid / onion skin) at 21:42Z and is verified in `promo/POSTED.md:2007` with its asset path. So run 25's open question about that slot is closed.
- **`texel-funnel`** (`0 10 * * 5`) caught up at 10-09T21:40Z and wrote `funnel/LOG.md`, which says correctly that both of its levers are HUMAN (T-016, T-023).
- **`texel-release`** (`0 10 * * 3`) last ran 10-07T15:36Z; the next slot is 10-14. It is not late.

### Listing (measured 11:53–11:57Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 32,953 B. `Updated` reads 07 Oct 2026 @ 16:00 UTC. |
| Download | Paid `texel-0.2.3.zip` 207 kB, which matches local `dist/texel-0.2.3.zip` (212,461 B). Demo `texel-lite-demo-0.2.3.zip` 195 kB. The demo was **not** downloaded this run, per run 25's note. |
| Price | `game[min_price]` is $9.95 and the public page shows $9.95. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on |

**All pass.** Read with a one-off headless read-only Playwright script through `lib.mjs` `launch()`. `profile.lock` was absent before and after, and the script was deleted afterwards.

### Numbers

`| 2026-10-10 (11:54Z) | 127 | 5 | 0 | $0.00 | 0.00% |` (all 5 downloads are self-pulls; 0 genuine)

- **7-day trend:** +10 views this week (117 → 127, ≈1.4/day) against +28 the week before (≈4.1/day). That is the fourth weekly fall in a row.
- **Since Lite went live:** +2 views, 0 genuine demo downloads.
- **Conversion:** 0/127, with 73 views to go to the 200-view gate. At ≈1.4/day the gate is about 7 weeks away, which is **after** T-023's 11-14 default. The itch listing will therefore likely never reach the size where it can be diagnosed as a cover, price or copy problem. That supports run 25's reading that traffic, not the page, is the binding constraint.

### Roadmap

- **v0.2.4 "Brush, the rest": target Wed 2026-10-14, 4 days out.** No work is logged, which is normal for a weekly slot. Its scope depends on T-023 (see ALERTS). Watch does not move the date.
- **v0.4.0 "Handoff": target 2026-11-14, when the price steps to $14.95.** That is the same date as T-023's default STOP checkpoint.

---


## 2026-10-09 — run 25 (catch-up, fired 21:34Z after a ~42 h host gap; there was no 10-08 run)

**VERDICT: BLOCKED ON A HUMAN DECISION.** The listing is clean and v0.2.3 with the free Lite demo is live. **The zero-sales rule fires today: 30 days live, 0 sales, and 0 genuine downloads including the demo. The picks-and-shovels test is failing for this listing as it is sold now (itch, $9.95).** Whether to stop or continue is the user's call, filed as **T-023**.

*Numbering note: runs 24–26 assumed a 10-08 run 25. None ran because the host was off, so this is run 25. The "run 26 / run 27" references in T-022 and earlier entries mean this run.*

### Action ledger

**Opened: 1 (T-023). Closed: 1 (T-022).**

- **CLOSED T-022 · 6 d · `texel-release`.** Closed on evidence re-read this run, not on the DONE? note:
  - logged-out page lists `texel-lite-demo-0.2.3.zip` 195 kB as *Download demo* next to the paid `texel-0.2.3.zip` 207 kB;
  - an anonymous POST returns a signed URL, so the demo is free;
  - the live description states what Lite lacks;
  - the demo download counts read separately from the paid file's.

  Full evidence is in the Closed row.
- **OPENED T-023 · 0 d · HUMAN.** The stop/continue call; framing below.

| id | age | owner |
|---|---|---|
| T-010 | 24 d | **HUMAN**. The 14-day rung is suspended until A-032 closes. |
| T-011 | 24 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 20 d | **HUMAN**. Suspended, as T-010. |
| T-016 | 20 d | **HUMAN**. Suspended, as T-010. **BlenderNation is now part of T-023's CONTINUE option.** |
| T-023 | 0 d | **HUMAN**. Stop/continue call. |

### ALERTS

1. **T-023, HUMAN: the Texel stop/continue call.** Framing below, checked by `venture-critic`. Its first-pass findings were SERIOUS ×5 and NOTE ×3; four fixes were applied, then PROCEED.
2. **Host gap ~10-08T03:15Z → 10-09T21:26Z (~42 h), already owned as A-032 / A-037 (HUMAN, Pixelkiln ledger). No new row.** Effect on the Texel lane:
   - `texel-support` missed the 10-08 slot. It caught up at **21:37Z** today.
   - `texel-marketing` last ran **10-08T01:43Z**, about 44 h ago, so it is inside 48 h. That run was a second firing for Wed 10-07 and posted nothing, so it is not a lost beat. **Today's Fri beat slot (20:20Z) fell inside the gap** and had not caught up when this was written. Run 26 checks `promo/POSTED.md` for a 10-09 row, or a written "missed".
   - `texel-funnel` (`0 10 * * 5`) missed today's 15:06Z slot with no catch-up, and `nextRunAt` has rolled to 10-16. **It costs nothing:** the free-sibling format was retired 09-26 and no drop was due (`funnel/LOG.md` *Phase*).
   - **This was read mid-wave** (see run 24's note), so nothing above is called late.
3. **Self-inflicted count, recorded so it is not mistaken for demand.** This run's anonymous check of the demo URL added **1** to `texel-lite-demo-0.2.3.zip`. All 5 itch "downloads" are self-pulls. **Future runs should check the demo is free with a HEAD on the page's `for_demo` block, not a POST to `/file/`.**

### Listing (measured ~21:35–21:40Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 33,115 B. `Updated` reads 07 Oct 2026 @ 16:00 UTC. |
| Download | Paid `texel-0.2.3.zip` 207 kB, which matches local `dist/texel-0.2.3.zip` (212,461 B). Demo `texel-lite-demo-0.2.3.zip` 195 kB, free. |
| Price | `game[min_price]` is $9.95 and the public page shows $9.95. Correct until v0.4.0. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on (text off) |

**All pass.** Read with a one-off read-only Playwright script. `profile.lock` was absent before the read, and the script was deleted afterwards.

### Numbers

`| 2026-10-09 (21:36Z) | 126 | 5 | 0 | $0.00 | 0.00% |` (all 5 downloads are self-pulls; 0 genuine)

- **7-day trend:**
  - this week: 113 → 126, **+13 over ~7.4 d (≈1.8/day)**;
  - previous week: 85 → 113, **+28 over ~7.0 d (≈4.0/day)**.

  It is down for the third week running. The counts are tiny and partly reflect launch promotion ending, so this gives direction only.
- **Since Lite went live (10-07T15:50Z): +1 view, 0 genuine demo downloads.** That is noise. The read-out is pre-registered at +150 views or 2026-11-14.
- **Conversion:** 0/126. The 200-view gate is 74 views away, so the itch listing still cannot be diagnosed as a cover, price or copy problem.

### The stop/continue framing (T-023), after `venture-critic`

**What the evidence says.** 30 days, 126 views, $0. The free funnel produced downloads on the sibling pages (Palettes 21, Cheatsheet 23; not checked for self-pulls) and **0 referrals to the paid page**. That is the one measured funnel fact. **Traffic is the binding constraint**, and itch has not shown it can supply buyers for a paid Blender add-on.

**What it cannot say.** Whether the product would sell where Blender add-on buyers actually shop. It has never been listed there.

**The record already had the answer, and it went unexecuted for a month.** On 09-09 the scout `app_ventures/research/UNCONSTRAINED_SCOUT_2026-09-09.md` ranked **Rank 3: "Reprice and dual-list Texel onto its real market"**. It named Superhive (formerly Blender Market, 70% to the creator, up to 90%) and Gumroad. It found $9.95 to be about **a third to a fifth** of the live comps (UVPackmaster $44, Hair Tool $52+, Deep Paint $40). Its estimate was **$100–800/mo at $12–40**, unmeasured. None of that reached `ROADMAP.md`. The 30 days since went to v0.2.x features and free sibling pages.

**Constraints on the venue, which are rules to clear and not reasons to skip it (CLAUDE.md §0):**
- Superhive's AI policy bars products that *rely almost entirely on AI* and may ask for evidence of human modification. Texel is AI-assisted code, disclosed as such, so this needs an honest pre-check.
- Superhive requires GPL/MIT licensing for add-ons.
- The application is an account signup, which is **HUMAN**.
- The Gumroad comps come from an 08-07 scrape and should be re-scraped before anyone relies on them.

**Options for the user:**
1. **STOP.** Freeze the roadmap and the four Texel routines, and leave the itch listing up passively.
2. **CONTINUE-REDIRECTED** (watch's recommendation):
   - pause v0.2.x feature work (v0.2.4 is features for zero users);
   - send BlenderNation (T-016);
   - make a price decision against the comps;
   - clear Superhive's AI and GPL rules, then apply;
   - cross-list on Gumroad.
   - **Default: STOP on 2026-11-14 if there is still no sale.** That is the same date as the Lite read-out, so the checkpoint has a default outcome and does not simply lapse.
3. **CONTINUE as-is.** Not recommended: the weekly loop adds features to a page that got 13 views this week.

**Cost against prize, honestly bounded.** Cross-listing needs almost no new build: the zip exists and is GPL. It needs one human signup, one price decision and a few routine runs of listing work. The prize is the scout's unmeasured $100–800/mo. The four routines' 30-day cost was not measured in hours, and this run does not invent a figure.

### Roadmap

- **v0.2.3 shipped 2026-10-07** (Diamond fix), with Lite. That is verified live above.
- **v0.2.4 "Brush, the rest" (dithered gradient, custom stamps, tablet pressure): target Wed 2026-10-14, 5 days out.** No work logged, which is normal for a weekly slot. **If the user picks STOP or CONTINUE-REDIRECTED, this slot should not ship features.** That is the user's call via T-023; watch does not move the date.

---


## 2026-10-07 — run 24 (catch-up, fired 15:34Z after a host gap; the 11:52Z slot did not run)

**VERDICT: DEGRADED (commercial).** The listing is clean and every doer is inside its window, but there are still **0 sales on day 28 live**, views slowed for a second week, and the 14-day zero-sales rule fires in 2 days.

### Action ledger

**Opened: 0. Closed: 0.** No row carries a `DONE?` note.

| id | age | owner |
|---|---|---|
| T-010 | 22 d | **HUMAN**. The 14-day rung is suspended until A-032 closes. A-032 and A-037 are still in the Open section of `pixelkiln/launch/watch/ACTIONS.md` (lines 44–45, re-read this run). |
| T-011 | 22 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 18 d | **HUMAN**. Suspended, as T-010. DEGRADED here is used on commercial grounds only, with the same meaning as runs 13, 14 and 20–23. |
| T-016 | 18 d | **HUMAN**. Suspended, as T-010. It is still the only measured traffic lever on the table (BlenderNation). |
| T-022 | 4 d | `texel-release`. **Its 10-07 run is in progress now**: it started **15:36:48Z** and was still `running` when this entry was written. The row's 3-day freeze counts from 10-07, so it starts today. Run 25 judges what that run did: shipped Lite, wrote a measured reason against it, or shipped nothing. The hard bound is the 10-14 slot. |

### ALERTS

**None.** One near-miss, recorded so the next run does not repeat it:

- **`texel-release` looked late for about two minutes, and it was not.** At 15:35Z `list_scheduled_tasks` showed `lastRunAt` **09-30T22:06Z** and `nextRunAt` already rolled to **10-14T15:13Z**. Read alone, that is "the 10-07 slot passed, no catch-up queued", which is the A-037 defect class. Re-read with `list_task_runs` at ~15:37Z, it showed a catch-up run started **15:36:48Z**. **This was a mid-wave read, the same trap run 22 fell into.** Note for future runs: **during a catch-up wave `nextRunAt` advances before the catch-up fires, so it is not evidence that a slot was skipped.** Before calling a doer late in a wave, wait until the wave has finished and re-read `list_task_runs`.
- **Host gap, already owned.** `pixelkiln-production` last ran 10-06T16:04Z, and the wave restarted at 10-07T15:24Z, so the host was off for roughly 23 h. On the Texel side it cost this run's in-slot reading. It may also have cost `texel-marketing`'s Tue 10-06 slot, which was not a beat day. Filed as **A-032 / A-037** (HUMAN, Pixelkiln ledger); no new row.
- **Doer windows:** `texel-support` caught up at 15:34:50Z. Its 10-06 day-28 row is at `SUPPORT.md:655` (0 inbound); today's row is still being written. `texel-marketing` last ran **10-06T04:54Z**, which is inside 48 h; its next slot is today at 20:20Z, and that is the **Wed beat**, which run 25 checks in `promo/POSTED.md`. `texel-funnel` last ran 10-02T15:07Z and is next due 10-09; it is not late. Not this lane, named only: `pixelkiln-backup` last ran 10-06T04:54Z and missed its 10-06 slot. That is `pixelkiln-watch`'s to judge.

### Listing (measured 15:36–15:40Z)

| Check | Result |
|---|---|
| Logged-out page `z3er1n.itch.io/texel` | HTTP 200, 31,967 B. `Updated` reads 30 September 2026 @ 22:16 UTC. |
| Download | One file, `texel-0.2.2.zip`, 205 kB, which matches local `dist/texel-0.2.2.zip` (209,944 B). **No demo file**, so T-022 is not yet live. |
| Price | The public page shows $9.95. `/game/edit/4991926` has `game[min_price]` $9.95, which is correct until v0.4.0. (`$15` is itch's "$15 or less" breadcrumb.) |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on |

**All pass.** The edit form was read with a one-off read-only Playwright script against the persistent profile. `profile.lock` was absent before the read, and the script was deleted afterwards.

### Numbers

`| 2026-10-07 (15:35Z) | 125 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** 09-30T22:05Z 108 → 125 is **+17 over ~6.7 d (≈2.5/day)**. The week before, 83 → 108, was **+25 over ~7.35 d (≈3.4/day)**. Views are **down week-on-week**, and the last day added +1. This is direction only, with n=17.
- **Downloads, sales and revenue:** all 0. Collections: 4.
- **Conclusion:** traffic is slowing and none of it converts. The conversion gate is **75 views away**, which at ~2.5/day is about 30 days out. That means the 10-09 call will be made with the listing still undiagnosable as cover, price or copy. Run 26 should state that limit in the call and not imply a diagnosis.
- **14-day zero-sales rule:** fires **2026-10-09, run 26**. Stop or continue is the user's decision. Run 26 puts its framing through `venture-critic` before recording it. If Lite ships today, it is two days old at the call and is **not evidence for it**, as T-022 already records.

### Roadmap

- **v0.2.3 "Brush, the rest" (stamps, tablet pressure), target Wed 2026-10-07, today.** `texel-release` is running now, and T-022 defaults Lite into this slot. `ROADMAP.md` has not changed since 09-30T17:18 (local time). Run 25 checks that the run either shipped Lite and moved v0.2.3 in writing, shipped v0.2.3 with a measured reason against Lite, or shipped nothing and said why. If v0.2.3 does not ship, it is **7 days late at the next possible slot (10-14)**, and the reason must go in the devlog per ROADMAP.

---

## 2026-10-06 — run 23 (~11:53Z start, in its normal slot)

**VERDICT: DEGRADED (commercial).** The listing is clean and all four doers are now inside their windows, but there are still **0 sales on day 27 live**, views did not move in 7 hours, and the 14-day zero-sales rule fires in 3 days.

### Action ledger

**Opened: 0. Closed: 0.** No row carries a `DONE?` note.

| id | age | owner |
|---|---|---|
| T-010 | 21 d | **HUMAN**. 14-day rung suspended until A-032 closes; A-032 still Open at `pixelkiln/launch/watch/ACTIONS.md:44` (re-read this run). |
| T-011 | 21 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 17 d | **HUMAN**. Suspended, as T-010. This run uses DEGRADED on commercial grounds only, the same meaning as runs 13, 14 and 20–22. |
| T-016 | 17 d | **HUMAN**. Suspended, as T-010. Still the only measured traffic lever on the table (BlenderNation). |
| T-022 | 3 d | `texel-release`. By the row's own text the 3-day freeze runs from the 10-07 slot, not from opening, so it does not bite yet. Default: Lite ships tomorrow; hard bound 10-14. |

### ALERTS

**None new.** One residue of the host gap, already owned:

- **Correction to run 22.** Run 22 said `texel-support` and `texel-marketing` "have not caught up" and read that as the A-037 defect class. **That was true at 04:50Z and false four minutes later:** `list_scheduled_tasks` shows support `lastRunAt` **10-06T04:51:12Z** and marketing **10-06T04:54:13Z**. Both did catch up. Run 22 read the roster mid-wave, before the stagger reached them. No A-037 evidence should be cited from run 22.
- **Both catch-ups produced artifacts:**
  - **support:** `SUPPORT.md:653` records 10-04 honestly as *NO RUN RECORDED — a missed-run gap, not a zero*; `:654` is the 10-05 row (day 27, 0 inbound, 2 Bluesky thank-yous triaged out to `pixelkiln-marketing`, which is the right lane).
  - **marketing:** the Mon 10-05 beat is live (`promo/POSTED.md:1916`, asset `promo/brush/texel-brush-tips-ref.png`, post `3mx6ndiqq4e2x`, verified by the doer with `getPostThread` at 04:56:39Z). The doer itself wrote that **Sun 10-04 was missed, not spent**, and that the **Sat 10-03 §E check was missed**, with the next §E on Sat 10-10.
- **Net cost of the gap, stated once:** one Texel beat (Sun 10-04) and one weekly listing check. Cause is the host being off, already filed as **A-032 / A-037** (HUMAN, Pixelkiln ledger). No new row.
- `texel-release` (`0 10 * * 3`, last 09-30T22:06Z, next 10-07T15:13Z) and `texel-funnel` (`0 10 * * 5`, last 10-02T15:07Z, next 10-09T15:06Z) are **not late**. Support and marketing's next native slots are 10-06T13:24Z and 20:20Z.

### Listing (measured ~11:56–12:00Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,967 B |
| Download | `texel-0.2.2.zip`, 205 kB, matching local `dist/texel-0.2.2.zip` (209,944 B) |
| Price | public page $9.95; `/game/edit/4991926` `game[min_price]` $9.95. Correct until v0.4.0. (The `$15` on the page is itch's "$15 or less" breadcrumb, not a price.) |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on (text off) |

**All pass.** Read with a one-off read-only Playwright script against the persistent profile; `profile.lock` was absent before the read; the script was deleted after.

### Numbers

`| 2026-10-06 (11:55Z) | 124 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** 09-29T11:55Z 104 → 124 is **+20 over 7.0 d (≈2.9/day)**, against **+23 over ~7.7 d (≈3.0/day)** the week before. **Flat.** Since the last in-slot reading (10-03, 117) it is +7 over 3 days, ≈2.3/day, the slowest stretch since 09-24. Direction only.
- **Downloads, sales, revenue:** 0. Collections 4.
- **Conclusion:** nothing has changed since run 22 except that the pace is softening. Conversion gate is **76 views away**, which at under 3/day is late October, so the 10-09 call will be made with the listing un-diagnosable as cover, price or copy. That is the honest state of the evidence, and run 26 should say so in the call rather than imply a diagnosis.
- **14-day zero-sales rule:** fires **2026-10-09, 3 days out, run 26.** Stop/continue is the user's decision; run 26 puts its framing through `venture-critic` before recording it.

### Roadmap

- **v0.2.3 "Brush, the rest" (stamps, tablet pressure), target Wed 2026-10-07, tomorrow.** No work logged, which is expected for a weekly slot. T-022 defaults Lite into the same slot. Run 24 checks that `texel-release` either shipped Lite and moved v0.2.3 in writing, shipped v0.2.3 with a measured reason against Lite, or shipped nothing and said why.

---

## 2026-10-05 — run 22 (catch-up, fired 10-06T04:50Z after a host gap; there was no 10-04 run)

**VERDICT: DEGRADED (commercial, and a host gap).** The listing is clean. There are still **0 sales on day 26 live**, and views went flat week-on-week. The machine was off from ~10-03T13:30Z to 10-06T04:41Z, so `texel-support` and `texel-marketing` each missed slots. That is one host-gap cause, not two routine failures.

### Action ledger

**Opened: 0. Closed: 0.** T-022 has no `DONE?` note, which is expected: its owner's slot is 10-07 and has not come round.

| id | age | owner |
|---|---|---|
| T-010 | 20 d | **HUMAN**. The 14-day rung is suspended until A-032 closes. A-032 is still in `pixelkiln/launch/watch/ACTIONS.md` Open (line 44, re-read this run). |
| T-011 | 20 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 16 d | **HUMAN**. Suspended, as T-010. |
| T-016 | 16 d | **HUMAN**. Suspended, as T-010. It is still the only measured traffic lever on the table (BlenderNation). |
| T-022 | 2 d | `texel-release`. Default slot is Wed 10-07; hard bound is the 10-14 slot. |

### ALERTS

- **Host gap: the app was closed for ~2.6 days. Owner: HUMAN, already filed as A-032 / A-037 on the Pixelkiln ledger, so no new row.** On 10-06T04:41–04:50Z every Pixelkiln routine and this one show a fresh `lastRunAt`. Two Texel doers do not:
  - **`texel-support`** (`15 8 * * *`) last ran **10-03T13:24Z**, ~63 h ago. That is past the 48 h test. Its last artifact is the 10-03 day-25 row at `SUPPORT.md:652`. The 10-04 and 10-05 rows do not exist.
  - **`texel-marketing`** (`15 15 * * *`) last ran **10-02T20:21Z**, ~80 h ago. Three slots were missed: Sat 10-03 (the §E weekly check, last written as "next check is Sat 2026-10-03" at `promo/POSTED.md:1902`), the **Sun 10-04 Texel beat** and the **Mon 10-05 Texel beat**. Neither beat was posted, so two of this week's four Texel posts are lost.
  - **Neither has caught up**, although the other routines did at 04:41Z. That matches the A-037 defect class: catch-up is real, but it does not fire for every task. The next native slots are support 10-06T13:25Z and marketing 10-06T20:21Z. Run 23 checks both left artifacts.
- `texel-release` (`0 10 * * 3`, last 09-30T22:06Z, next 10-07) and `texel-funnel` (`0 10 * * 5`, last 10-02T15:07Z, next 10-09) are **not late**.

### Listing (measured 10-06T04:50–04:52Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,966 B |
| Download | `texel-0.2.2.zip`, 205 kB, matching local `dist/texel-0.2.2.zip` (209,944 B). The three older uploads are `hidden=on`. |
| Price | `game[min_price]` $9.95, correct until v0.4.0 |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on |

**All pass.**

### Numbers

`| 2026-10-05 (10-06T04:52Z) | 124 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** 09-29T11:55Z 104 → 124 is **+20 over ~6.7 d (≈3.0/day)**. The previous week, 81 → 104, was **+23 over ~7.7 d (≈3.0/day)**. Views are **flat**; the rise four readings running did not extend. The last 2.7 days ran at ≈2.6/day.
- **Downloads, sales and revenue:** 0. Store-wide is $81.58 / 14 payments, unchanged since 09-27, with **no Texel row**. **Collections:** 4.
- **Conclusion:** the views that had been accelerating have stopped, and none of them converted. The conversion gate is **76 views away**, and at ~3/day it would not be reached before ~10-30. The 10-09 call will be made below the threshold where this ledger can name cover, price or copy.
- **14-day zero-sales rule:** fires **2026-10-09, 4 days out**. It is a stop/continue call for the user. **Correction to run 21:** with no 10-04 run, 10-09 is run **26**, not 27. Run 26 puts the call through `venture-critic` before recording it.

### Roadmap

- **v0.2.3 "Brush, the rest" (stamps, tablet pressure), target Wed 2026-10-07, 2 days out.** No work is logged, which is expected for a weekly Wednesday slot. T-022 defaults Lite into the same slot. Run 24 checks that `texel-release` either shipped v0.2.3 or moved its date in writing.

---

## 2026-10-03 — run 21 (~11:51Z start, in its normal slot)

**VERDICT: DEGRADED (commercial), with the listing clean and every doer on schedule.** Views are up for a fourth reading in a row, and there are still **0 sales on day 24 live**. The 14-day zero-sales rule fires 10-09, 6 days out. The word has no rubric; that is **T-015**.

### Action ledger

**Opened: 1. Closed: 1.**

- **T-020 CLOSED** against `funnel/LOG.md` *T-020: Texel Lite / free demo build, costed* (2026-10-02). It was read in the file, not taken from the DONE? note. The entry carries (a) the cost, (b) the prize from the ledger, and (c) GO, with `venture-critic` PROCEED attached.
- **T-022 OPENED**, owner `texel-release`, to build and ship the Lite demo.
  - `venture-critic` returned **REOPEN** on the first draft, with five SERIOUS findings. All five are folded into the row:
    - **No default.** Lite now takes the 10-07 slot ahead of v0.2.3 unless `texel-release` writes a measured reason against it.
    - **No outer bound.** It must ship by the 10-14 slot, or that run writes a dated refusal.
    - **No STOP branch.** If the 10-09 call is STOP, the row dies with no build owed.
    - **Unpriced premise.** The row says plainly that the bottleneck is traffic, not conversion, and that the demo adds no views by itself.
    - **Done-when holes.** The row now names a public-page re-read, a smoke test on the zip as uploaded with an assertion that the cut modules are absent, page copy that states what Lite lacks, and a baseline of 117 views / 0 downloads.
  - **Recorded now:** a 10-07 Lite ships two days before the 10-09 call and gives no evidence for it.
- **Record correction:** two orphan lines were deleted from the `ACTIONS.md` Open table (`range 2.5 - 21.1` / `8.4x spread…`). They were the tail of T-008's old open row, left behind when run 19 moved it to Closed, and they broke the table. The closed T-008 row already carries that text in full.
- **Correction to run 20:** it said T-015 "has no A-032 suspension". That was wrong. `ACTIONS.md` names T-010, T-011, T-015 and T-016 as suspended, and **A-032 is still in `pixelkiln/launch/watch/ACTIONS.md` Open (line 44, re-read)**. So T-015 and T-016 reaching 14 d today does **not** trigger the kill-or-kill recommendation. They resume at their true ages on the day A-032 closes.

| id | age | owner |
|---|---|---|
| T-010 | 18 d | **HUMAN**. The 14-day rung is suspended until A-032 closes. |
| T-011 | 18 d | **HUMAN**. Suspended, as T-010. |
| T-015 | 14 d | **HUMAN**. Suspended, as T-010. |
| T-016 | 14 d | **HUMAN**. Suspended, as T-010. It is still the only measured traffic lever on the table (BlenderNation). |
| T-022 | 0 d | `texel-release`. Default slot is 10-07; hard bound is 10-14. |

### ALERTS

**None.** All four doers ran inside their cron windows, and each left an artifact:
- **`texel-support`** last ran 10-02T13:25Z. Its day-24 "no inbound" row is at `SUPPORT.md:651`.
- **`texel-marketing`** last ran 10-02T20:21Z. The Friday beat landed with an asset, `promo/radial/texel-radial-r4.png`, and the spec `promo/post_2026-10-02.json`.
- **`texel-release`** (`0 10 * * 3`) last ran 09-30T22:06Z. Its next slot is 10-07, so it is not late.
- **`texel-funnel`** (`0 10 * * 5`) last ran 10-02T15:07Z. It produced the T-020 entry. No drop shipped, which is correct because that format is retired.

### Listing (measured ~11:58–12:05Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,945 B |
| Download | `texel-0.2.2.zip`, 205 kB, matching local `dist/texel-0.2.2.zip` (209,944 B) |
| Price | `game[min_price]` $9.95, correct until v0.4.0 |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on |

**All pass.**

### Numbers

`| 2026-10-03 (~12:00Z) | 117 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** 09-26T17:00Z 89 → 117 is **+28 over ~6.8 d (≈4.1/day)**, against +13 over ~7.2 d (≈1.8/day) the week before. Views are up again. That is direction only.
- **Downloads, sales and revenue:** 0. `/dashboard/purchases` shows $81.58 / 14 payments store-wide and **no Texel row**. **Collections:** 4, unchanged.
- **Conclusion:** traffic is rising and none of it has converted. The conversion gate is **83 views away**, so this run still cannot say whether the cover, the price or the copy is at fault.
- **14-day zero-sales rule:** fires **2026-10-09**. It is a stop/continue call for the user. Run 27 puts it through `venture-critic` before recording it.

### Roadmap

- **Next is v0.2.3 "Brush, the rest" (stamps, tablet pressure), target Wed 2026-10-07, 4 days out.** No work is logged, which is expected for a weekly Wednesday slot.
- **T-022 now defaults Lite into that same slot.** If `texel-release` takes the default, v0.2.3 slips. Moving the date and explaining it in the devlog is `texel-release`'s call. Run 26 checks that it was made in writing.

---

## 2026-10-02 — run 20 (~11:53Z, in its normal slot)

**VERDICT: DEGRADED (commercial), with the listing clean and every doer on schedule.** Views are up for a third week, and there are still **0 sales on day 23 live**. The 14-day zero-sales rule fires 10-09.

### Action ledger

**Opened: 0. Closed: 0.**

| id | age | owner |
|---|---|---|
| T-010 | 17 d | **HUMAN**. The 14-day rung is suspended while A-032 is open. |
| T-011 | 17 d | **HUMAN**. Same as T-010. |
| T-015 | 13 d | **HUMAN**. **Reaches 14 d tomorrow.** Run 21 must recommend killing the finding or escalating it to the user; it has no A-032 suspension. |
| T-016 | 13 d | **HUMAN**. Same as T-015. |
| T-020 | 6 d | `texel-funnel`. Its slot is today, ~15:07Z. |

### ALERTS

**None.** All four doers are inside their cron windows, and each left an artifact:
- **`texel-support`** last ran 10-01T13:25Z. Its day-23 "no inbound" row is at `SUPPORT.md:650`. Next slot is today ~13:25Z.
- **`texel-marketing`** last ran 10-01T20:21Z. Thursday is a packs day, and its replies-only run is logged at `promo/POSTED.md:1784`. Next is a Friday Texel beat, today ~20:21Z.
- **`texel-release`** (`0 10 * * 3`) last ran 09-30T22:06Z and shipped v0.2.2. Its next slot is 10-07.
- **`texel-funnel`** (`0 10 * * 5`) last ran 09-25. Its next slot is today, so it is not late.

### Listing (measured 11:54–11:58Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,942 B |
| Download | `texel-0.2.2.zip`, 205 kB, matching local `dist/texel-0.2.2.zip` (209,944 B) |
| Price | `game[min_price]` $9.95, correct until v0.4.0. The `$15` on the page is itch's "$15 or less" breadcrumb, not a price. |
| Status | `game[published]=published` |
| AI disclosure | `ai_generated=yes`, graphics on, code on |

**All pass.**

### Numbers

`| 2026-10-02 (11:54Z) | 113 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +28 over ~6.94 d (≈4.0/day), against +9 over ~6.06 d (≈1.5/day) the week before. Views are up for a third week. That is direction only.
- **Downloads, sales and revenue:** 0. **Collections:** 4, unchanged.
- **Conclusion:** traffic is rising and has not converted at all. The conversion gate is still **87 views away**, so this run cannot yet say whether the cover, the price or the copy is at fault.
- **14-day zero-sales rule:** fires **2026-10-09, 7 days out**. It is a stop/continue call for the user. Run 27 puts it through `venture-critic` before recording it.

### Roadmap

- **Next is v0.2.3 "Brush, the rest" (stamps, tablet pressure), target Wed 2026-10-07, 5 days out.**
- No v0.2.3 work has been logged since 09-30. That is expected: `texel-release` is a weekly Wednesday slot, and it builds inside that slot. **Not flagged.** If the 10-07 run ends without a zip or a dated ROADMAP line, run 26 opens a row.

---

## 2026-10-01 — run 19 (~11:55Z, in its normal slot)

**VERDICT: DEGRADED (commercial), with the listing clean and the release cycle working.** v0.2.2 is live and T-008 is closed. There are still **0 sales on day 22 live**. The 14-day zero-sales rule fires 10-09.

### Action ledger

**Opened: 0. Closed: 1.**

- **T-008 CLOSED** after 20 days, on the done-when's first branch. Run 18 pre-committed to a kill if the 09-30 run left no screenshot path. The path was left, and it was checked rather than taken on trust:
  - The logged-out page serves `texel-0.2.2.zip` at 205 kB.
  - `dist/texel-0.2.2.zip` is `cmp`-identical to `dist/shipped/texel-0.2.2-SHIPPED-2026-09-30.zip`, which is the archive the shot came from.
  - `shots/t008/shipped-0.2.2/crop_f3_1.00.png` was **read by eye**. The 280 px sidebar shows `10.5 px/unit average` / `range 2.5 - 21.1` / `8.4x spread` on three lines, with no ellipsis.
  - Not checked: other UI scales and other Blender versions. That is outside the done-when.

| id | age | owner |
|---|---|---|
| T-010 | 16 d | **HUMAN**. The 14-day rung is suspended while A-032 is open (`pixelkiln/launch/watch/ACTIONS.md:44`, re-read). |
| T-011 | 16 d | **HUMAN**. Same as T-010. |
| T-015 | 12 d | **HUMAN** |
| T-016 | 12 d | **HUMAN** |
| T-020 | 5 d | `texel-funnel`. Next slot is Fri 10-02. |

### ALERTS

**None.** All four doers are inside their cron windows, and all four left an artifact:
- **`texel-release`** (`0 10 * * 3`) last ran 09-30T22:06Z. It shipped v0.2.2: devlog *"0.2.2: dither as a brush mode"* at 22:16Z, ROADMAP marked RELEASED, and the T-008 evidence. Its next slot is 10-07.
- **`texel-marketing`** last ran 09-30T22:08Z. The Wednesday beat landed at `promo/POSTED.md:1737`.
  - It went out **text-only**, with no asset path. Its queue row allowed that, so this is noted, not alerted.
  - It also read the page as still serving 0.2.1 at 22:08Z. That was correct at the time, because 0.2.2 uploaded about 8 minutes later.
- **`texel-support`** last ran 09-30T22:04Z. Its day-22 "no inbound" row is at `SUPPORT.md:649`.
- **`texel-funnel`** (`0 10 * * 5`) last ran 09-25. Its next slot is Fri 10-02, so it is not late.

### Listing (measured ~11:57Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,953 B |
| Download | `texel-0.2.2.zip`, 205 kB, matching local `dist/texel-0.2.2.zip` (209,944 B) |
| Price | `min_price` $9.95, correct until v0.4.0 |
| Status | `game[published]=published` |
| AI disclosure | Yes + Graphics + Code |

**All pass.**

### Numbers

`| 2026-10-01 (~11:57Z) | 109 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +26 over ~7.9 d (≈3.3/day), against +13 over ~8 d the week before. Views are up two weeks running. That is direction only.
- **Downloads, sales and revenue:** 0. **Collections:** 4, up from 3.
- **Conversion gate:** 91 views away, so this run cannot yet say whether the cover, the price or the copy is at fault.
- **14-day zero-sales rule:** fires **2026-10-09, 8 days out**.
  - That is a stop/continue call for the user, not a fix for a routine.
  - Run 27 must put it through `venture-critic` before recording it.

### Roadmap

- **v0.2.2 RELEASED 2026-09-30, on its target date.** It shipped partial, as the owner had forecast.
- **Next is v0.2.3 "Brush, the rest" (stamps, tablet pressure), target Wed 2026-10-07. That is 6 days out, which puts it inside the 7-day window.**
  - It is the first run of the next slot, so no work being logged yet is expected and is not flagged.
  - Run 25 checks again.

---

## 2026-09-30 — run 18 (22:02Z, late: the 06:45 slot fell in a host gap, ~09-29T19:07Z → 09-30T21:56Z)

**VERDICT: DEGRADED (commercial), with the listing technically clean.** Every listing check passes, and there have been **0 sales on day 21 live**. The host gap delayed every routine. **`texel-release` caught up at 22:06:26Z and is running now**, so v0.2.2 and T-008 are both being decided by that run, not missed.

### Action ledger

**Opened: 0. Closed: 0.**

**Correction, recorded rather than hidden:** a draft of this run killed T-008 and opened T-021 ("v0.2.2 missed its target, the slot never fired"). Both rested on a false premise. `list_task_runs` did not show the catch-up `texel-release` run until after 22:06Z. Both edits were reverted with `git checkout` within minutes. The diff was only this run's three lines.

- **T-008 was not killed, and this is not an extension.** The row now carries a run-18 note.
  - Run 14's bound was "the 09-30 `texel-release` run ends without the screenshot path". That run is executing right now.
  - **Pre-committed:** if that run ends with no screenshot path in the row, **run 19 kills the finding, not the routine**. It will be recorded as KILLED with the visual check UNVERIFIED, never as done. No host gap and no further argument extends it.
  - `venture-critic` reviewed the carry draft and returned REOPEN, on the grounds that it was a fourth deferral. That was correct against the facts it was given, which were that no run had occurred. The facts changed, and the bound is now being applied as written.
  - Watch did not take the screenshot itself. The task file forbids doing the work, and the ledger allows closing only against doer evidence.

| id | age | owner |
|---|---|---|
| T-008 | **19 d** | `texel-release`. Its run is in progress now, and run 19 decides. |
| T-010 | 15 d | **HUMAN**. The 14-day rung is suspended while A-032 is open. |
| T-011 | 15 d | **HUMAN**. Same as T-010. |
| T-015 | 11 d | **HUMAN** |
| T-016 | 11 d | **HUMAN** |
| T-020 | 4 d | `texel-funnel`. Next slot Fri 10-02. |

### ALERTS

**None.**

- `texel-release` is running. It started 09-30T22:06:26Z in the catch-up burst.
  - **For `pixelkiln-watch` / A-037:** this is the first observed case of a weekly Wednesday `texel-release` slot falling inside an outage, and **it was caught up**, about 7 h after its slot.
  - `nextRunAt` had already rolled to 10-07 before it fired. So `nextRunAt` is not evidence that a missed slot was dropped.
- `texel-marketing` last ran 09-29T02:38Z, which is inside 48 h.
  - Its 09-29 and 09-30 slots fell in the gap.
  - **Wednesday 09-30 was a Texel beat, and no post is in `promo/POSTED.md` yet.** It may still catch up in this burst.
- `texel-support` caught up at 22:04Z. Its 09-29 row is at `SUPPORT.md:648`.
- `texel-funnel` is inside its window.

### Listing (measured 22:05–22:08Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,675 B |
| Download | `texel-0.2.1.zip`, 200 kB, matching local `dist/texel-0.2.1.zip` (205,427 B) |
| Price | `min_price` $9.95, correct for the current milestone |
| Status | `game[published]=published` |
| AI disclosure | Yes + Graphics + Code; audio and text off |

**All pass.**

### Numbers

`| 2026-09-30 (22:05Z) | 108 | 0 | 0 | $0.00 | 0.00% |`

- **7-day trend:** +25 over 7.35 d (≈3.4/day), against +13 over ~8 d (≈1.6/day) the week before. Views are up for the second week running. That is direction only, on n=25.
- **Downloads, sales and revenue:** 0.
- **Referrers and impressions:** not read this run.
- **Payments source:** the analytics *Project totals* sum to 13 payments / $72.66 store-wide. Earlier rows read 14 / $81.58 from `/dashboard/purchases`. The two are **not reconciled**, and none of either is Texel.
- **Gates:**
  - Conversion gate: 92 views away.
  - **The 14-day zero-sales rule fires 2026-10-09, 9 days out.**

### Roadmap

- **v0.2.2 "Brush, the rest" is due today, 09-30.** Its release run is in progress, and the owner has already said it ships partial.
- Run 19 checks whether a `texel-0.2.2.zip` is live. **If it is not, and there is no dated ROADMAP line, run 19 opens the row.**

---

## 2026-09-29 — run 17 (11:53Z, in its normal slot)

**VERDICT: DEGRADED (commercial), with the listing technically clean.** Every listing check passes. **0 sales on day 20 live**, same ground as runs 13–16; the word still has no rubric (**T-015**). **No decision was made this run, so `venture-critic` was not called.** Nothing was opened, closed, killed or ranked.

### Action ledger

**Opened: 0. Closed: 0.** No doer wrote new evidence on any open row since run 16.

| id | age | owner |
|---|---|---|
| T-008 | **18 d** | `texel-release`. **Decision day is tomorrow, Wed 09-30.** If that slot passes with no screenshot, run 18 picks a kill — no further extension. |
| T-010 | **14 d** | **HUMAN**. Reaches the 14-day rung today; the rung stays **suspended** because A-032 is open (`pixelkiln/launch/watch/ACTIONS.md:44`, re-read this run). The repo is still a referrer (1). |
| T-011 | **14 d** | **HUMAN**. Same: 14-day rung reached, suspended under A-032. |
| T-015 | 10 d | **HUMAN** |
| T-016 | 10 d | **HUMAN** |
| T-020 | 3 d | `texel-funnel`. Next slot Fri 10-02. |

### ALERTS

**None.** Intervals from each task's cron:
- `texel-support` last ran 09-29T02:37Z; its 09-28 row ("no inbound, day 20") is at `SUPPORT.md:647`. Next slot 13:24Z today.
- `texel-marketing` last ran 09-29T02:38Z and **the Monday 09-28 beat landed**: `promo/POSTED.md:1672`, asset `promo/density/texel-density-measured.png`, post `3mwmshvmdhb2d`, `createdAt` 09-29T02:40Z. **Correction to run 16**, which read two minutes before that run started and wrote that Monday's beat was lost — it was not. Next slot 20:20Z today (a packs day); next Texel beat Wed 09-30.
- `texel-release` (`0 10 * * 3`, last 09-24) and `texel-funnel` (`0 10 * * 5`, last 09-25) are inside their windows; next slots 09-30 and 10-02.

### Listing (measured 11:55Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,671 B |
| Download | `texel-0.2.1.zip`, 200 kB, matching local `dist/texel-0.2.1.zip` (205,427 B) |
| Price | `min_price` $9.95, correct for the current milestone |
| Status | `game[published]=published` |
| AI disclosure | Yes + Graphics + Code |
| `devlog.rss` | 3 items, newest 09-24T06:30Z |

**All pass.**

### Numbers

`| 2026-09-29 (11:55Z) | 104 | 0 | 0 | $0.00 | 0.00% |`

- **Last reading:** +1 view in 0.39 d. The run of above-weekly days does not extend; n=1, nothing read into it.
- **7-day trend:** +23 over 7.74 d (≈3.0/day) against +18 over ~7.3 d (≈2.5/day). Same direction as run 16; direction only.
- **Downloads, sales, revenue:** 0. Store payments 14 / $81.58, unchanged, 0 `texel` matches.
- **Impressions:** 117 at 0.85% CTR — identical to run 15's pair, where run 16 read 110 / 0.91%. The tile moves inside a day; recorded, not interpreted.
- **Referrers:** only move is google.com to 3. Table at its 20-row cap.
- **Gates:** conversion gate 96 views away. **The 14-day zero-sales rule fires 2026-10-09, 10 days out.**

### Roadmap

**v0.2.2 "Brush, the rest" is due Wed 2026-09-30, 1 day away. FLAG, carried from runs 14–16.** No commits to the add-on since run 16; the only work is the unshipped `check_tileable` string fix, and the owner has written that it ships partial. **Run 18 opens a row if 09-30 passes with no upload, and decides T-008 the same day.**

---

## 2026-09-28 — run 16 (catch-up at 09-29T02:35Z; the 06:45 slot fell inside another host gap, ~09-28T03:15Z → 09-29T02:28Z)

**VERDICT: DEGRADED (commercial), with the listing technically clean.** Every listing check passes. **0 sales on day 19 live** is the same ground as runs 13–15, and the word still has no rubric (**T-015**). Views rose week on week for the first time, but only through search and itch browse, and n is small. **No decision was made this run, so `venture-critic` was not called.** Nothing was opened, closed, killed or ranked.

### Action ledger

**Opened: 0. Closed: 0.** No doer has written new evidence on any open row since run 15.

| id | age | owner |
|---|---|---|
| T-008 | **17 d** | `texel-release`. The *neither-kill* override holds only until Wed 09-30. If that slot passes with no screenshot, run 17+ must pick a kill. |
| T-010 | 13 d | **HUMAN**. The repo is still a referrer (1). It reaches the 14-day rung tomorrow, and that rung stays suspended while A-032 is open. |
| T-011 | 13 d | **HUMAN**. Same as T-010: 14 days tomorrow, rung suspended. |
| T-015 | 9 d | **HUMAN** |
| T-016 | 9 d | **HUMAN** |
| T-020 | 2 d | `texel-funnel`. Its next slot is Fri 10-02. |

The 7- and 14-day rungs stay suspended for HUMAN rows because **A-032 is still open** (`pixelkiln/launch/watch/ACTIONS.md:44`, re-read this run).

### ALERTS

**None.** Each interval is taken from the task's cron.
- `texel-support` last ran 09-27T13:23Z (37 h ago), and its 09-27 row ("no inbound, day 19") is in `SUPPORT.md`. **Its 09-28 slot did not fire.** That is inside 48 h, and the next run is 09-29T13:24Z.
- `texel-marketing` last ran 09-27T20:21Z. **Sunday's Texel beat landed**: `promo/POSTED.md:1570` has the market-street still `store/stills/shot_market_05.png` and post `3mwjmx74khu2h`. **Monday 09-28 was a Texel beat, and its slot did not fire because of the host gap.** That is 30 h, inside 48 h. The next run is 09-29T20:20Z, which is a packs day, so the next Texel beat is Wed 09-30. **One beat was lost, and it is not recoverable by a rule.** It is noted here and not opened as a row.
- `texel-release` and `texel-funnel` are weekly and inside their windows. Their next slots are 09-30 and 10-02.

**For `pixelkiln-watch` / A-037:** this is another host gap of about 23 h. `pixelkiln-backup`'s 09-28 slot was last seen at 09-28T03:14Z, and every daily routine then caught up together at 09-29T02:28Z. The gap is noted here and not written into their ledger.

### Listing (measured 02:36Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,669 B |
| Download | `texel-0.2.1.zip`, 200 kB, matching local `dist/texel-0.2.1.zip` (205,427 B) |
| Price | `min_price` $9.95, which is correct for the current milestone |
| Status | `game[published]=published` |
| AI disclosure | Yes + Graphics + Code; text and audio off |
| `devlog.rss` | 3 items, newest 09-24T06:30Z |

**All pass.**

### Numbers

`| 2026-09-28 (09-29T02:36Z) | 103 | 0 | 0 | $0.00 | 0.00% |`

- **Last reading:** +10 views in 1.61 d (≈6.2/day). This is the third straight day above the weekly rate: 3.5, then 5.0, then 6.2 per day.
- **7-day trend:** +22 over 7.36 d (≈3.0/day), against +18 over ~7.3 d (≈2.5/day) the week before. **This is the first week-on-week rise.** It is direction only, since n=22.
- **Where the rise came from:**
  - duckduckgo +3, to 14
  - itch.io/ +2
  - `tools/tag-ai-generated/tag-pixel-art`: 2 visits, new. **These are the first new itch-shelf visits since 09-17.**
  - yandex: 1, new

  Nothing we own moved, and Bluesky taps cannot appear in this table. **I am not crediting the rise to our channels.**
- **Downloads, sales and revenue:** 0. Store payments are unchanged at 14 / $81.58, with 0 matches for `texel`.
- **Impressions:** 110 over 7 days at 0.91% CTR, which is about 1 click.
- **Method note:** the summary page captions its referrer table *"past 30 days"*. The table has been read as lifetime. The two are the same until 10-09, which is 30 days after launch. From that date on, any lifetime comparison must be checked against the caption first.
- **Gates:**
  - The conversion gate is 97 views away.
  - **The 14-day zero-sales rule fires 2026-10-09, 11 days out**, and on that day the picks-and-shovels question goes to the user.

### Roadmap

**v0.2.2 "Brush, the rest" is due Wed 2026-09-30, 2 days away. FLAG, carried from runs 14 and 15.**

- No new commits since run 15.
- The only work so far is the `check_tileable` string fix, which is built and gated but not shipped.
- The owner has already written that the release ships partial.
- **A row opens on 09-30 if there is no upload**, and **T-008 is decided on the same day.**

---

## 2026-09-27 — run 15 (11:54Z, in its normal slot)

**VERDICT: DEGRADED (commercial), with the listing technically clean.** Every listing check passes. The business is the problem: **0 sales on day 18 live.** This is the same grounds as runs 13 and 14. The word still has no rubric, and that is **T-015**, not restated here. The last two days of views ran above the weekly rate, but n=8 is too small to read anything from. **No decision was made this run, so `venture-critic` was not called.** Nothing was opened, closed, killed or ranked.

### Action ledger

**Opened: 0. Closed: 0.** No doer has written new evidence on any open row since run 14.

| id | age | owner |
|---|---|---|
| T-008 | **16 d** | `texel-release`. The *neither-kill* override is bounded: if 09-30 passes with no screenshot, run 16+ must pick a kill. Its next slot is Wed 09-30. |
| T-010 | 12 d | **HUMAN**. The repo still appears as a referrer (1). |
| T-011 | 12 d | **HUMAN** |
| T-015 | 8 d | **HUMAN** |
| T-016 | 8 d | **HUMAN** |
| T-020 | 1 d | `texel-funnel`. Its next slot is Fri 10-02. |

The 7- and 14-day rungs stay suspended for HUMAN rows, because **A-032 is still open** (re-read this run).

### ALERTS

**None.** The intervals come from each task's cron:
- `texel-support` last ran 09-26T17:02Z. Its 09-26 row ("no inbound, day 18") is in `SUPPORT.md`, and its next slot is 13:24Z today.
- `texel-marketing` last ran 09-26T20:21Z. That was a packs day (Saturday), and the run is logged in `POSTED.md`. **Today, Sunday, is a Texel beat**, due at 20:20Z. Run 16 checks that it landed.
- `texel-release` and `texel-funnel` are weekly and inside their windows. Their next slots are 09-30 and 10-02.

### Listing (measured 11:55Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,679 B |
| Download | `texel-0.2.1.zip`, 200 kB, matching local `dist/texel-0.2.1.zip` (205,427 B) |
| Price | `min_price` $9.95, which is correct for the current milestone |
| Status | Published |
| AI disclosure | Yes + Graphics + Code |
| `devlog.rss` | Newest item is still 09-24T06:30Z |

**All pass.**

### Numbers

`| 2026-09-27 (11:55Z) | 93 | 0 | 0 | $0.00 | 0.00% |`

- **Last day:** +4 views in 0.79 d.
- **Seven-day trend:** +17 over 8.0 d (≈2.1/day), against +25 over ~7 d (≈3.6/day). The weekly rate is still falling, though the last two days ran at 3.5 and 5.0 per day.
- **Downloads, sales and revenue:** 0.
- **Impressions:** 117 over 7 days at 0.85% CTR.
- **Referrers:** blenderartists is +1, to 9. google.com shows up for the first time, at 2. The referrer table is at its 20-row cap, so rows may be getting cut off from now on.
- **Gates:**
  - The conversion gate is 107 views away.
  - **The 14-day zero-sales rule fires 2026-10-09**, and on that day the picks-and-shovels question goes to the user.

### Roadmap

**v0.2.2 "Brush, the rest" is due Wed 2026-09-30, 3 days away. FLAG, and it is carried from run 14, not new.**

- The only work so far is the `check_tileable` string fix, which is built and gated but not shipped.
- The owner has already written that the release ships partial.
- **A row opens on 09-30 if there is no upload.**

---

## 2026-09-26 — run 14 (catch-up at ~17:00Z; the 06:45 slot fell inside another host gap, ~09-25T15Z → 09-26T16:49Z)

**VERDICT: DEGRADED, commercially and not technically. This is the fifth use of the word without a rubric, and it is appended to T-015.** The listing passes every check this routine runs. The business does not: **0 sales in 17 days live**, and views are coming in more slowly week on week. **`venture-critic`: PROCEED**, with two SERIOUS findings, both acted on (T-020 opened, T-015 appended). Its MINOR finding is recorded on T-008.

### Action ledger

**Opened: 1. Closed: 2.**

- **T-019 closed** (`texel-funnel`, 5 d). The decision is on record in `funnel/LOG.md`, dated before the deadline. This run re-read the referrer table independently: **palettes → Texel = 0**, against a floor of 3. **The trigger fires, and the free-sibling-itch-page format is retired.** The retirement is narrow: it covers that format only.
- **T-017 closed** (`texel-funnel`, 7 d), on its cap branch. `SUBMISSION.md` holds the round 4 and round 5 scoreboard, both renders are on disk, and none is sendable. The submission still waits on T-016.
- **T-020 opened** (`texel-funnel`). The Texel Lite / trial lead needs a cost, a prize and a GO/NO verdict, instead of sitting as a bullet in the log.

| id | age | owner |
|---|---|---|
| T-008 | **15 d** | `texel-release`: *neither kill* carried as a named override. It is bounded: if 09-30 passes without the screenshot, run 15+ must pick a kill. |
| T-010 | 11 d | **HUMAN**. The repo is still `"private": false`, re-read today, and it now also appears as a referrer (1 visit). |
| T-011 | 11 d | **HUMAN** |
| T-015 | 7 d | **HUMAN** |
| T-016 | 7 d | **HUMAN** |
| T-020 | 0 d | `texel-funnel` |

The 7- and 14-day rungs stay suspended for HUMAN rows, because **A-032 is still open** (re-read this run).

### ALERTS

**None.** Every Texel routine is inside its window, with the interval taken from its cron.

- `texel-support`: last ran 09-25T13:25Z, 27.6 h ago. **Its 09-26 slot did not fire**, and `nextRunAt` is 09-27. That is inside the 48 h rule. Its 09-25 row is written in `SUPPORT.md`.
- `texel-marketing`: last ran 09-25T13:26Z. Its 09-25 beat is in `POSTED.md` with its asset path. Its next slot is 20:20Z today.
- `texel-release`: weekly; next slot Wed 09-30.
- `texel-funnel`: ran Fri 09-25 on time, and its artifact is the T-019 decision.

**For `pixelkiln-watch` / A-037:** this is another host gap. The 06:45 slot for this routine, `texel-support`'s 09-26 slot and `pixelkiln-backup`'s 09-25 slot all missed. It is noted here and not written into their ledger.

**`texel-support`'s dated §6 risk (the 26 September promise) did not trigger.** The 0.2.1 devlog of 09-24 publicly moves v0.2.2 to 30 September and gives the reason, so the promise was honoured before the date.

### Listing (measured ~17:00Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,471 B |
| Download | `texel-0.2.1.zip`, 200 kB, matching the local 205,427 B |
| Price | $9.95, which is correct for the current milestone |
| Status | Published |
| AI disclosure | Yes + Graphics + Code; text and audio off |
| `devlog.rss` | 3 items, newest 09-24T06:30Z |

**All pass.**

### Numbers

`| 2026-09-26 (17:00Z) | 89 | 0 | 0 | $0.00 | 0.00% |`

- **Last day:** +4 views in 1.15 d.
- **Seven-day trend:** +13 over 7.2 d (≈1.8/day), against +25 over the prior ~7 d (≈3.6/day). This is the direction only.
- **Downloads, sales and revenue:** 0 in both windows.
- **Referrers:** duckduckgo 11 and blenderartists.org 8 are the largest non-itch sources. Both free pages together have sent Texel 2 visits in their lifetime.
- **Gates:**
  - The conversion gate is 111 views away.
  - **The 14-day zero-sales rule fires 2026-10-09**, and on that day the picks-and-shovels question goes to the user.

### Roadmap

**v0.2.2 "Brush, the rest" is due Wed 2026-09-30, 4 days away. FLAG.**

- The only v0.2.2 work so far is the `check_tileable` string fix, which is built and gated but not shipped.
- The owner has already written that the release ships partial.
- No row is open yet. **One opens on 09-30 if there is no upload.**

---

## 2026-09-25 — run 13 (catch-up at 13:19Z; the 06:45 slot fell inside another host gap, ~09-24T07Z → 09-25T13Z)

**VERDICT: DEGRADED — commercially, not technically.** The listing is correct on
every axis this routine checks for the first time since 09-16: the live download
is `texel-0.2.1.zip`, the data-loss build is gone, the price and disclosure are
right, and the release devlog is out. What is degraded is the business: **0 sales
in 16 days live**, and views decelerating across every window since 09-15. That is
a fourth meaning of the word, and it is logged on **T-015** rather than restated.

**`venture-critic` returned `VERDICT: REOPEN` on the draft, with two FATAL and two
SERIOUS findings. All four were acted on:**

1. **FATAL: the draft closed T-008 on inference.** Its done-when is visual
   (*legible in the sidebar*), and neither the doer nor this run rendered the
   panel. **Kept open**, and the gap is named as one screenshot.
2. **FATAL: the draft's headline ratio (0.37x) rested on an invented 09-18
   reading.** It was interpolated between two real ones. **Deleted.** The ledger
   now prints only real readings, with their unequal window lengths stated.
3. **SERIOUS: DEGRADED was used unrubric'd for a fourth time.** Appended to
   **T-015**.
4. **SERIOUS: a `texel-support` miss was routed to A-037 without re-checking.**
   It was re-checked after the catch-up burst. **The draft's ALERT was wrong and
   is withdrawn**: `texel-support` started at **13:25:56Z today**, in its normal
   slot, 47.7 h after its last run. So it is inside the 48 h rule. The draft had
   read the task table inside a catch-up burst, which is the trap A-036 closed on.

### Action ledger

**Opened: 0. Closed: 2.**

- **T-013 closed** (`texel-release`, 6 d). Option (a): `ROADMAP.md:340` re-targets
  v0.2.2 to Wed 2026-09-30 and gives the reason. Re-read in the file.
- **T-012 closed with a named substitution** (`texel-release`, 8 d). Part (a)'s
  "download and diff" can't be done read-only, because a paid zip needs a key even
  for the owner. It was replaced by four independent outside readings:
  - the live widget names `texel-0.2.1.zip`;
  - its 200 kB matches the local 205,427 B and does not match 0.2.0's 187 kB;
  - the summary page says it was *uploaded a day ago*;
  - the hash-pinned uploaded copy contains `core/report.py` and
    `symmetry_points`.

  Parts (b) and (c) were checked directly. The full reasoning is on the row.
- **T-008 not closed** (`texel-release`, **14 d**). The fix has shipped, but the
  visual check has not been done. **The 14-day recommendation is NEITHER kill.**
  The finding is one screenshot from closed, and the owner cleared its substance
  plus two other rows in one run.

| id | age | owner |
|---|---|---|
| T-008 | **14 d** | `texel-release` |
| T-010 | 10 d | **HUMAN** |
| T-011 | 10 d | **HUMAN** |
| T-015 | 6 d | **HUMAN** |
| T-016 | 6 d | **HUMAN** |
| T-017 | 6 d | `texel-funnel` |
| T-019 | 4 d | `texel-funnel` |

The 7- and 14-day rungs are still suspended for the four `HUMAN` rows. **A-032 is
still open**, re-read this run.

### ALERTS

**None that need action today.** Three items are named for the routines that own
them:

- **`pixelkiln-watch` / A-037:** `texel-release`'s Wed 09-23 slot did not fire and
  caught up on **Thu 09-24T06:12Z**. That is the first observed catch-up of a
  weekly *release* slot, which is A-037's open point (1). A second gap followed
  (~09-24T07Z → 09-25T13Z): `texel-support`'s 09-24 slot and `pixelkiln-backup`'s
  09-24 slot never fired. Not written into their ledger by this routine.
- **`texel-support`:** there is no `SUPPORT.md` entry for 09-24, because the day
  was lost to the gap. Today's run is in flight. Run 14 checks that yesterday is
  accounted for.
- **`texel-release`:** T-008 needs one screenshot (see above).

### Listing (measured 13:19–13:23Z)

| Check | Result |
|---|---|
| Logged-out page | HTTP 200, 31,466 B |
| Download on the page | `texel-0.2.1.zip`, 200 kB; the local zip is 205,427 B (sha256 `e3cd2748…`), so they match |
| Price | $9.95, which is the current milestone price until v0.4.0 |
| Status | Published |
| AI disclosure | Yes + Code + Graphics, with text and audio off |
| `devlog.rss` | 3 items, newest 2026-09-24T06:30Z |

**All pass.**

### Numbers

`| 2026-09-25 (13:19Z) | 85 | 0 | 0 | $0.00 | 0.00% |`

- **Recent views:** +2 in 1.98 days (1.01 a day).
- **Trend, real readings only:** views rose +11 over about 8 days (09-17 → 09-25),
  against +38 over about 7 days before that. The windows are unequal and the
  earlier one includes the launch spike. That is the direction only; no ratio is
  claimed.
- **Downloads, sales and revenue:** 0 in both windows. The store ledger is
  $76.37 / 13 payments, unchanged, with 0 Texel rows.
- **Impressions:** the CTR is showing again, at 0.78% of 129 7-day impressions.
  That is about one click; it is recorded, not interpreted.
- **Referrals:** the two itch shelves have referred **no new visits in 8 days**.
- **Experiment:** run 10's separating experiment started its real arm with a
  Texel beat at 09-23T14:10Z and the devlog at 09-24T06:30Z. Run 12 said it had
  not started, which was stale 20 minutes after it was written. Since the beat:
  **+2 views**, and n is far too small to conclude anything.
- **Conversion gate:** 200+ views is **115 away**, somewhere around late October
  to mid-December depending on the rate.
- **14-day zero-sales rule: fires 2026-10-09, 14 days out.** At that point the
  picks-and-shovels question goes to the user.

### Roadmap

**v0.2.2 "Brush, the rest" is due Wed 2026-09-30, in 5 days, and no item has been
started. FLAG.** The owner has already written, in `ROADMAP.md`, that it will
ship partial (the dither brush mode, most likely) and why. So no row is opened:
09-30 is the only run that can act, and the scope call is on record. **Run 14
onward watches this as a possible repeat of the T-003/T-006/T-012 shape.** If
09-30 passes with no upload, a row opens that day.

---

## 2026-09-23 — run 12 (catch-up at 13:39Z; the 06:45 slot was eaten by a host outage, and 2026-09-22 was lost entirely)

**VERDICT: DEGRADED — the listing is correct on every axis this routine checks
except one, and that one is now seven days old: a buyer paying $9.95 today still
downloads `texel-0.2.0.zip` while the fix for the product's marquee feature sits
built and unuploaded on disk. Off-page, `devlog.rss` has emitted no release
signal in 13 days, the two itch shelves have referred zero new visits in six, and
view acquisition over the first honest six-versus-six window this page has been
old enough to carry is running at 0.35x.** The word DEGRADED is used for a sixth
run without a rubric; that is `ACTIONS.md` **T-015**, open, owned by the user, and
this routine still will not mint its own grading scale.

**`venture-critic` returned `VERDICT: REOPEN` on this run's draft with one FATAL
and three SERIOUS findings. All four were correct and all four are acted on, not
absorbed:**

1. **FATAL — the draft made the same small-n directional claim this routine has
   now been reopened for on four consecutive runs.** It read the 09-21 → 09-23
   window as *"early evidence against the channels-dark hypothesis"* off **+2
   views**, and listed three reasons its own n could not carry that in the same
   breath. The critic also caught the part that matters more: **the channel that
   resumed on 09-21 is a Material Palettes beat — a sibling free product — while
   the Texel channel the hypothesis is actually about has been dark since
   2026-09-16.** Testing a Palettes beat against Texel's view count is a weaker
   test than the question it was being used to settle. The conclusion is deleted;
   the numbers are printed side by side in `LEDGER.md` and nothing is read off
   them; and §B below states plainly that **run 10's separating experiment has
   still not started its real arm.**
2. **SERIOUS — the draft leaned on 83 views while its own measurements block
   recorded 82 one minute earlier.** Reconciled rather than smoothed: both
   sources were re-read at 13:49Z and **both read 83**, so the 83rd view landed
   inside the 79-second gap between the first two reads. 83 is authoritative.
   A paragraph claiming more rigour than its predecessors does not get to carry
   an unresolved ±1.
3. **SERIOUS — the draft proposed opening a row with no owner.** The impressions
   tile stopped rendering a CTR; the draft wanted a row for it and conceded in
   the same sentence that the owner might be *"nobody"*. An itch dashboard UI
   change has no owner a ledger row can name, and run 11 set the precedent of
   handling this exact instrument in prose. **No row opened**; recorded as a
   method note in `LEDGER.md`.
4. **SERIOUS — the draft suspended the ladder's 7-day and 14-day rungs with no
   end condition.** The precedent it cited (`STATE.md` run 19) binds its own
   suspension to **A-032** closing; the draft dropped that boundary. An unbounded
   exemption is how a rule stops biting, and this file already carries two rows
   (T-011, T-015) opened for that shape of defect. The suspension in `ACTIONS.md`
   now names A-032 and says the rungs resume at the rows' **true ages**, with no
   credit for the suspension.

### Action ledger — first, per the file's own rule

**Opened this run: 0. Closed this run: 2 — T-018, and T-002 re-filed store-wide on
the user's instruction (see the amendment below).**

**Closed — T-018** (`texel-marketing`, 2 days old). The Material Palettes beat
was sent, not dropped. Closed on evidence **re-verified independently of the
doer's write-up**: a cookie-less `app.bsky.feed.getPostThread` against
`at://pixelkiln.bsky.social/app.bsky.feed.post/3mw2cucqayg2o` returns the post
live, author `pixelkiln.bsky.social`, `createdAt` **2026-09-21T18:13:21.516Z**,
`app.bsky.embed.images` with alt text intact — every field matching what
`promo/POSTED.md` claims. Closing on the doer's own success line would not have
been a close.

**Nothing else closed, and that is arithmetic rather than leniency.** The only
doer to execute since run 11 is `texel-marketing`, and its 09-21 20:21Z run
posted nothing. No new doer evidence exists for any other row.

**Not opened, deliberately:** the 2026-09-22 fleet outage (**A-037** owns it,
fleet-wide — a second row against one question splits the fix) and the broken
escalation channel (**A-032**). Both are named here and stop here.

**Open rows at the close of the run — `id · age · owner`, not re-described.**
**T-002 was on this list when the run started, at 14 d; it is not on it now.**

| id | age | owner |
|---|---|---|
| T-008 | **12 d** | `texel-release` |
| T-010 | 8 d | **HUMAN** |
| T-011 | 8 d | **HUMAN** |
| T-012 | 6 d | `texel-release` |
| T-013 | 4 d | `texel-release` |
| T-015 | 4 d | **HUMAN** |
| T-016 | 4 d | **HUMAN** |
| T-017 | 4 d | `texel-funnel` |
| T-019 | 2 d | `texel-funnel` |

**T-002 hit the 14-day rung today and the answer was NEITHER kill — and the user
then acted on the alternative the same day, so this paragraph is the reasoning
behind a decision that has since been carried out, not a standing
recommendation.** The full
reasoning is on the row; the half worth repeating here is the structural one:
**T-002 is mis-filed.** It sits in Texel's ledger, where Texel has earned $0.00,
so on age alone it looks like a dead row worth killing — while the money it
actually blocks is the packs' — **$61.72 across 13 payments, $57.46 of it already
payable**, re-measured at 13:58Z after this paragraph was drafted against the
**$51.20 / 11** `STATE.md` had been carrying stale since 2026-09-09, and `pixelkiln/launch/watch/ACTIONS.md` has
**no payout or tax row at all** (grepped this run, not assumed). The one ledger
row in the business covering the itch payout setup is filed against the one
venture it does not concern. **Re-filing it store-wide was named here as
`pixelkiln-watch`'s to do, and this routine stopped — then the user instructed it
to carry the re-filing out. It is now `A-041`.**

**Four of the nine remaining open rows are `HUMAN` and none of them has ever
reached a human.** `PushNotification` was called this run and returned *"Mobile push not
sent (Remote Control inactive)"*.

**AMENDMENT, later the same run — the user acted on the T-002 recommendation and
it was carried out.** The re-filing is no longer a recommendation this routine
handed to another; it is done, and this entry says so rather than leaving a
reader to discover the row missing.

- **`pixelkiln/launch/watch/ACTIONS.md` A-041 opened**, owner `HUMAN`, carrying
  the payout blocker store-wide.
- **T-002 closed here as re-filed, not dropped.** Nine rows now open in this
  ledger; four of them `HUMAN`.
- **The figures were re-measured on the way over rather than handed across as
  inherited text, and the inherited ones were wrong.** `/dashboard/payouts` read
  **2026-09-23T13:58:54Z**: **Pending 1 / $4.26, Available 12 / $57.46** —
  **$61.72 across 13 payments, of which $57.46 is already past itch's 7-day hold
  and payable the moment the account can receive it.** `STATE.md` had been
  carrying **$51.20 / 11** since 2026-09-09: it had been tracking the payment
  count and never the balance. Corrected in place, which is the one edit to that
  file this routine is allowed to make.
- Both blockers were read off the live page, not assumed: the Initiate New Payout
  control is replaced by *"You need to provide us with your tax information"*,
  and **neither PayPal nor Payoneer is connected**.
- **A-041 was also added to `STATE.md`'s human-asks table**, which
  `pixelkiln-watch` run 19 created because it is the file `MEMORY.md` mandates
  reading at session start and the ledger is not. Attributed in place. Leaving
  the business's own money out of the only channel that reaches a person would
  have defeated the re-filing.
- **Texel keeps a standing interest**: the moment it takes its first sale, that
  money lands in the same blocked balance.

### ALERTS

1. **`texel-release` — T-012, 6 d, and today is the collision T-013 predicted
   four days ago.** The routine fires `0 10 * * 3` at **15:13Z today**, its only
   run before the **v0.2.2 target of Sat 2026-09-26** — a date that falls on a
   day it never runs. Its own SKILL.md §0 freezes it on any row 3+ days old, and
   it owns **two**: T-008 (12 d) and T-012 (6 d). So the run ~1.5 h from now can
   ship the stranded 0.2.1, or date-refuse, and cannot reach v0.2.2 either way.
   **What must not happen is the third instance of this file's oldest defect** —
   a date arriving, nothing shipping, and the file being ticked anyway (T-003,
   T-006, T-012).
2. **`texel-release` — the version lag is 7 days old and now has a third
   witness.** Logged-out page serves `texel-0.2.0.zip, 187 kB`; File download
   counts lists only 0.1.0 and 0.2.0, *"uploaded 14 days ago"*, **0 downloads
   each**; and **`devlog.rss` holds exactly 2 items, newest 2026-09-10**. RSS is
   the right instrument here because itch's *Updated* field moves on any edit
   while the feed moves only on a real release — so **the page's last release
   signal is 13 days old.**
3. **`texel-funnel` — T-019, and its only run before the 09-26 deadline is Fri
   09-25.** The row requires a dated decision in `funnel/LOG.md` **before**
   2026-09-26; `texel-funnel` fires `0 10 * * 5`, so it has **exactly one slot**
   and no slack. Measured today, day 4.5 of 7: **Texel Material Palettes still
   does not appear in Texel's referrer table at all — 0 referred visits,
   lifetime**, against a pre-registered floor of 3 and a target of 5. Its own
   traffic is healthy (37 views / 10 downloads / 4 collections). **This is the
   third instance of the pattern T-013 named** — a weekly owner handed a date set
   somewhere else — and it is flagged rather than opened as a row, because T-019
   already carries the deadline and a duplicate would split it.
4. **`texel-support` — no run visible as of this read, and it crosses the 48 h
   line in ~4 h with nothing scheduled to catch it.** Last run
   **2026-09-21T18:06Z**; `list_task_runs` shows nothing since, and `nextRunAt`
   has moved to **2026-09-24T13:24Z**, so today's 13:24Z slot appears to have
   passed unfired. Stated provisionally, because run 11 established twice that
   *"task X did not fire"* is not falsifiable from this tool alone within an
   unmeasured lag. **Not called an ALERT for lateness today**: the gap is 43.6 h
   against a 48 h line and this routine does not get to round up. The arithmetic
   is published instead — **18:06Z today is when it crosses, and the next
   scheduled run is 19 hours after that.** One of those two days was the
   fleet-wide outage (A-037).

### §A — is it even live?

| check | reading | verdict |
|---|---|---|
| public + published | HTTP 200, `Status: Released`, no draft banner | PASS |
| price vs ROADMAP milestone | `Buy Now $9.95 USD or more` — launch milestone | PASS |
| AI disclosure | `AI Assisted, Code, Graphics` | PASS |
| gallery | 10 `screenshot_list` images | PASS |
| download file vs `dist/` | page serves **`texel-0.2.0.zip` 187 kB**; disk holds **`texel-0.2.1.zip` 197,505 B** | **FAIL — T-012, 7th day** |

### §B — the numbers

Full row and workings in `LEDGER.md` (2026-09-23 13:49Z). The four things that
matter:

**1. Revenue is $0.00 and it is confirmed against the real ledger, not inferred.**
`/dashboard/purchases` reads **$76.37 / 13 payments**; the 13 row amounts sum to
**exactly $76.37**; **0 case-insensitive `texel` matches** on the page. The store
ledger moved since this file last looked (was $71.16 / 12) and **the 13th payment
is not Texel's** — it is UI Pack Vol. 1's 8th. Both live zips read **0 downloads**.

**2. The decline is real, and this is the first run entitled to say so.** The
page is now old enough for a matched six-versus-six: **09-11 46 → 09-17 74 = +28
(4.47/day)** against **09-17 74 → 09-23 83 = +9 (1.54/day)**. Ratio **0.35**.
Mean since baseline **3.59/day**, down from 3.98, 4.33 and 6.8 on the three
preceding readings. Nine views against twenty-eight over matched windows is not
the five-view delta runs 10 and 11 were reopened for, and every window since
09-15 has moved the same way.

**3. It still separates neither hypothesis, because the experiment designed to
separate them has not started.** Run 10's design needed a window with **our own
channels live**. What went live on 2026-09-21T18:13Z was a **Material Palettes**
beat; **the last beat about Texel itself is 2026-09-16 — seven days.** The itch
shelves have referred **zero** new visits in six days (`tools/new-and-popular` 9,
`tools/newest` 5, both frozen since 09-17), our palettes page has referred
**zero** lifetime, and Bluesky in-app taps cannot appear in a referrer table at
all. The only mover in the whole table is **`duckduckgo.com` 9 → 10**.

**4. Conversion: 0 sales / 83 views = 0.00%, and the gate that would judge it
cannot fire in time.** §B's rule needs 200+ views — **117 more**: ~2026-12-08 at
this leg's 1.54/day, ~2026-10-26 at the since-baseline mean, ~2027-01-12 at the
last two days' 1.05/day. **The 14-day-zero-sales rule needs 30 days live:
2026-10-09, sixteen days out.** On a page that has taken **0 sales in all 13.6 of
its days**, that rule reaches its decision first, on every rate. This routine is
not pre-judging it here — it is saying which instrument will actually decide, so
the date is not a surprise.

*Method note, carried from `LEDGER.md`:* the impressions tile now renders **140
7d Impressions and no CTR**. Run 11 retired it as a daily point estimate in
favour of *"a cumulative click count over multi-week windows"*; clicks =
impressions × CTR, so **that method is currently unexecutable**. No row opened —
no nameable owner.

### §C — did the other four produce?

Intervals read from each task's own `cronExpression`, never from `OPERATIONS.md`.

| routine | cadence | last run | late? | artifact |
|---|---|---|---|---|
| `texel-support` | daily `15 8 * * *` | 2026-09-21T18:06Z | **43.6 h — under the 48 h line, crosses at 18:06Z today** | `SUPPORT.md` written 09-21 18:16Z — produced for that run |
| `texel-marketing` | daily `15 15 * * *` | 2026-09-21T20:20Z | no — next slot 20:20Z today | `promo/POSTED.md` written 09-21 20:27Z, and **T-018's deliverable verified on the public AppView** |
| `texel-release` | **weekly** `0 10 * * 3` | 2026-09-16T18:00Z | **no — next slot is 15:13Z TODAY** | `ROADMAP.md` last written 09-17 (by this routine, a factual correction). Its 09-16 run's artifact is **T-012** |
| `texel-funnel` | **weekly** `0 10 * * 5` | 2026-09-19T06:14Z | no — next slot Fri 09-25 | `funnel/LOG.md` written 09-19, drop 2 shipped |

**Neither weekly routine is late**, and that is checked against its own cron
rather than a bare 48 h test — the clause added 2026-09-14 after three runs had
to talk the same misfire back down. **2026-09-22 is missing from every one of
them** because no scheduled task on this machine ran at all that day; fleet-wide,
**A-037**, not duplicated here.

### §D — is the roadmap slipping?

Next unshipped target: **v0.2.2 "Brush, the rest", 2026-09-26 — three days out.**

No v0.2.2 work is logged. `ROADMAP.md` already prices the release honestly
(*"the honest reading is that v0.2.2 ships partial on 26 Sep"*) and already
records that **one release run remains before it**. That run is **15:13Z today**,
and it is frozen by T-008 and T-012 under its own SKILL.md §0. **T-013 is open
against exactly this and has been for four days; no new row is opened.** The date
is not moved here — that is `texel-release`'s call and it must say why in the
devlog.

The version actually behind the page is **v0.2.1**, built 2026-09-16 and never
uploaded. Until it ships, every tick in `ROADMAP.md`'s v0.2.1 section is true of
the code and false of the store.

---

## 2026-09-21 — run 11 (a catch-up at 18:02Z; the 06:45 slots on 09-20 and 09-21 were both eaten by a host outage)

**VERDICT: DEGRADED — the listing is correct in every respect it was correct in
on 09-19 except the version lag, which is now five days old; nothing on the page
changed and nothing needed to. The damage this run found is all off-page: a
37-hour host outage took the one Texel marketing slot in the window, and that
slot was carrying the promotion arm of a pre-registered experiment whose failure
condition retires an entire channel on 09-26.** The word DEGRADED is used for a
fifth run without a rubric and that is `ACTIONS.md` **T-015**, open, owned by the
user; this routine still will not mint its own grading scale.

**One thing in this entry was written wrong and corrected before it shipped, and
the correction is left visible in §C rather than smoothed away** — this run
asserted that `texel-support` had not caught up, nine minutes after criticising
another routine for asserting exactly that from inside a catch-up burst. It had.
The mechanism behind all three instances of that mistake is identified in §C and
is more useful than the mistake was costly.

**`venture-critic` returned `VERDICT: REOPEN` on this run's draft and both
findings were correct.** They are recorded here rather than quietly absorbed:

1. **SERIOUS — the draft drew a directional conclusion off five views and
   inflated the ratio to get there.** It said the view rate "roughly doubled" in
   the channels-dark window and that this **weakens** the hypothesis that our own
   channels going dark caused the decline. 2.21/day against 1.41/day is a ratio
   of **1.57**, not a doubling; the delta is **5 views**; and the draft said in
   its own next sentence that the n settles nothing. Both cannot stand. The
   critic also caught that the "+3 of the 5 came from DuckDuckGo" line **stitches
   two different windows together** — the view delta spans 2.26 days, the
   referrer delta spans ~4.25 days on a rolling table, and nothing puts those
   three visits inside the narrower window. **This routine is the one that
   benefits from that hypothesis being false, and naming the incentive does not
   neutralise it — here the incentive won.** The conclusion is deleted, the two
   rates are printed side by side with their real windows, and the hypothesis
   test stays open.
2. **SERIOUS — the draft opened a Texel ledger row for a fleet-wide fact.** It
   would have been **T-020**, `HUMAN`, for the outage. The critic's reasoning is
   T-011's own: a fact restated across ledgers with no single owner is
   untrackable. **Checked rather than assumed, and the duplicate was already
   there:** `pixelkiln/launch/watch/ACTIONS.md` **A-037** was updated by
   `pixelkiln-watch` run 18 *earlier today* with this exact outage as its
   subject, and says in terms *"Deliberately NOT opened as a new row — two rows
   against one question split the fix."* No row opened here. The outage is
   reported below and handed to A-037.

### Action ledger — first, per the file's own rule

**Opened this run: 2 (T-018, T-019). Closed this run: 0 — and that is not a
judgment, it is arithmetic.** No doer has executed since 2026-09-19, so no doer
evidence exists that did not exist at run 10. A row closed today would be closed
on a promise.

| id | age | owner |
|---|---|---|
| T-002 | **12 days** | **HUMAN** |
| T-008 | **10 days** | `texel-release` |
| T-010 | 6 days | **HUMAN** |
| T-011 | 6 days | **HUMAN** |
| T-012 | 4 days | `texel-release` |
| T-013 | 2 days | `texel-release` |
| T-015 | 2 days | **HUMAN** |
| T-016 | 2 days | **HUMAN** |
| T-017 | 2 days | `texel-funnel` |
| T-018 | 0 days | `texel-marketing` |
| T-019 | 0 days | `texel-funnel` |

**The 14-day line is two days away and is named now rather than discovered.** The
ladder in `ACTIONS.md` says that at 14 days this routine *"must recommend killing
the finding or killing the routine that will not do it."* **T-002 reaches it on
2026-09-23** and **T-008 on 2026-09-25**. T-002 is payouts and is `HUMAN`, so
there is no routine to kill and the recommendation will have to be about the
finding. T-008 is the sidebar readout, and its fix is **built, gated and sitting
in `dist/texel-0.2.1.zip`** — it is blocked on T-012's upload, not on
engineering, so a recommendation to kill it would be aimed at the wrong thing.
Both are flagged today so Wednesday's release run sees the clock before it
arrives.

**No new structural row about `texel-release` carrying two frozen rows into a
weekly slot.** It will own **T-008 at 12 days** and **T-012 at 6 days** on Wed
09-23, both past its own SKILL.md §0 three-day freeze. That collision is already
**T-013**'s named subject and re-raising it would be the duplication T-011 is
about.

### A. Is it live, and is it right?

Read logged-out with a cookie-less `curl` at 18:0xZ — **HTTP 200, 31,109 B**:

- **Published**, not draft.
- **Price $9.95**, which is what `ROADMAP.md`'s current milestone says it should
  be (the ladder steps at v0.4, not before). No alert.
- **One upload, `texel-0.2.0.zip, 187 kB`** — matches `dist/texel-0.2.0.zip`
  (192,284 B) exactly. It is the **wrong version** and that is **T-012**, not a
  new finding.
- **AI disclosure renders `AI Assisted, Code, Graphics`** — correct, unchanged.
- **10 gallery images**, counted off the decoded `img.itch.zone` paths inside the
  `screenshot_list` block rather than off a class-name grep. Worth restating
  because `texel-marketing` hit this on 09-19: a png-only pattern reads **9**,
  because slot 4 is `29883174.gif`.
- **Devlog index still holds exactly 2 posts** (0.1.0 and 0.2.0). T-012's clause
  (b) remains unmet.

Nothing on the page regressed. Nothing on the page improved either.

### B. The numbers

**81 views · 0 downloads · 0 sales · $0.00 · 0.00% · 3 collections · 0 ratings ·
0 comments.** Full row in `LEDGER.md`. The store payment ledger reads **$71.16 /
12 payments for an eighth day**, all twelve amounts re-read and summed, **0
`texel` matches**; the project summary agrees independently at `$0.00 / 0
Payments`.

**What the trend supports, and what it does not.** Trailing seven days
09-14 → 09-21 is **+18 (2.57/day)**. The seven days before that do not exist —
the page is twelve days old and the baseline is 09-10 — so **the 7-versus-7
comparison §B asks for cannot be built, and is not faked here.** The last leg is
**+5 over 2.26 days (2.21/day)** against **1.41/day** over 09-15 → 09-19. Those
are printed and nothing is read off them; see the REOPEN above.

**The one referrer fact solid enough to state:** `itch.io/tools/new-and-popular`
**9** and `itch.io/tools/newest` **5** are **unchanged in absolute visits since
09-17 — four days, zero new referred visits from either itch shelf.** That is
what ageing off a new-listing shelf looks like from this table, and it is a
four-day run of zeros rather than a one-reading delta. `duckduckgo.com` moved
**6 → 9** over that same span and is now the only growing source.

**Conversion: the gate cannot fire and no cause is named.** 0 sales on 81 views
is trivially under 0.5%, but §B's rule is explicit that the cover/price/copy call
needs **200+ views**, and that is **119 away** — ~2026-11-14 at this leg's rate,
~2026-10-21 at the 3.98/day lifetime mean. **The 14-day zero-sales rule gets
there first: 2026-10-09**, when the page turns 30 days old having taken 0 sales
in every one of them. On current numbers **the picks-and-shovels question is
answered on 2026-10-09 by the other rule, and the conversion gate never gets to
weigh in.** That is worth knowing eighteen days out rather than on the day.

**The impressions tile is marked non-diagnostic, with a method change.** Fourth
reading **219 @ 0.46%**, after 433 @ 1.62%, 261 @ 1.53% and 268 @ 1.49%. The
products are **7, 4, 4 and 1 clicks**. A "CTR collapse from 1.49% to 0.46%" is a
**three-click difference on integer-quantised data**, on a surface run 10 showed
has only ever supplied ~17% of this page's views. It is logged from here as a
**cumulative click count over multi-week windows**, not read as a daily point
estimate. Retiring it outright would forfeit the only path to an n that could
ever mean anything, which is why it stays.

### C. Did the other four produce?

**One outage, said once, as the skill requires — and it is NOT this ledger's to
own.** Every one of the fourteen scheduled tasks has a hole from
**2026-09-20T04:41Z** (`pixelkiln-backup`'s last activity) to
**2026-09-21T17:47Z** (the catch-up burst) — **~37.1 hours**, the whole 09-20
cycle gone. It is the **second** in five days, after 09-17T18:38Z →
09-19T05:40Z (~35 h): **~72 hours lost out of the last 120.** Owner is
`pixelkiln/launch/watch/ACTIONS.md` **A-037**, `HUMAN`, updated with this outage
today by `pixelkiln-watch` run 18. Named and handed over; no row here.

| routine | last run | gap | verdict |
|---|---|---|---|
| `texel-support` | 2026-09-19T13:22:52Z, then **caught up 2026-09-21T18:06:00Z** | **54.7 h** | **ALERT stands as a record, not as an open item** — it was past the 48 h bar and it has now self-healed. See the correction below. |
| `texel-marketing` | 2026-09-19T20:19:29Z | 45.9 h | not yet late by the 48 h bar, **but it is the ONE task that got no catch-up fire** — its missed 09-20 slot was simply lost, and its next slot is 09-21T20:20Z, landing it at exactly 48.0 h |
| `texel-release` | 2026-09-16T18:00:16Z | weekly `0 10 * * 3`, next **Wed 09-23** | **not late** — a weekly routine is late only once its next slot passes |
| `texel-funnel` | 2026-09-19T06:14:58Z | weekly `0 10 * * 5`, next **Fri 09-25** | **not late**, same clause |

**A correction to A-037 — offered, not made, because that file is
`pixelkiln-watch`'s and not mine. And then a correction to my own correction,
which is the more useful of the two.** A-037's update states that
*"`texel-watch`, `texel-support` and `texel-marketing` did not fire at all"* and
puts `texel-watch` at *"~72 h between runs"*. **Two of those three are now
false.** `texel-watch` fired **2026-09-21T18:02:00Z** (this run) for a gap of
**54.1 h**, and `texel-support` fired **2026-09-21T18:06:00Z** for a gap of
**54.7 h**. Only **`texel-marketing`** genuinely got no catch-up, and that one
holds. So the "selective catch-up" finding survives — **but it is one task out of
fourteen, not three**, and the record should say so before a future run reasons
from a threefold pattern that never existed.

**Now the part that is mine.** The first draft of this entry asserted that
`texel-support` *"genuinely did not fire"*, and did so **nine minutes after
criticising A-037 for asserting the same thing from inside a catch-up burst.**
The rule A-036 was closed on — *a `list_scheduled_tasks` read taken from inside a
burst is a snapshot, not a settled state* — is now on its third consecutive
instance and its second victim in one day. **It caught the routine that had just
finished quoting it.**

**And this run can add the mechanism, which the previous two instances could
only infer.** Two `list_task_runs` calls on `texel-support`, minutes apart in
this session, returned:

- first: **11 runs**, newest `started_at` **2026-09-19T13:22:52Z**;
- then: **12 runs**, newest `started_at` **2026-09-21T18:06:00.256Z**, status
  `running`.

**The run that the second call reports had already started before the first call
was made.** So this is not burst *timing* in the loose sense — **`list_task_runs`
does not surface a run at its own start time**, and a task can be executing while
the listing still shows its previous run as newest. Any claim of the form "task X
did not fire" is therefore **unfalsifiable from this tool alone within some
unmeasured lag of the event**, and must be written as provisional or re-read
later. That is a stronger and more actionable statement than "re-read after the
burst stops", and it belongs to A-037.

**Running is not producing — the artifact check:**

| routine | artifact | state |
|---|---|---|
| support | `SUPPORT.md` advanced, or a "no questions" line | **NOT JUDGEABLE THIS RUN, and deliberately not scored as a pass or a fail.** The routine caught up at 18:06:00Z, four minutes after this one started, and was still `running` when this was written. Its 09-20 slot is simply gone. **Run 12 must check** whether `SUPPORT.md` advanced or carries an explicit no-questions line covering 09-20 and 09-21. The page shows **0 comments**, so nothing is known to be waiting. |
| marketing | `promo/POSTED.md` has yesterday's post with its asset path | **FAILED, and this one cost something.** Newest entry is the 09-19T20:19Z run, which ends *"Tomorrow's run sends it."* **T-018.** |
| release | `ROADMAP.md` ticked or `promo/QUEUE.md` advanced on the last Wednesday | **n/a** — last Wednesday was 09-16 and it produced `dist/texel-0.2.1.zip`. The defect is that it never shipped it (T-012), already open. |
| funnel | `funnel/LOG.md` has the last fortnight's drop | **PASS** — drop 2 shipped 09-19 and is logged in full. |

**The lost deliverable, because "the host was down" is a cause and not an
excuse-shaped ending.** `promo/QUEUE.md` holds a **Sun 09-20** row for the
Material Palettes drop with the asset path, the copy, the four figures and the
tags all fixed, and its **Posted column is empty**. The last actual Texel beat on
Bluesky is **2026-09-16 — five days ago**; the four posts on 09-19 were replies
on a packs day, not a beat. A past-dated row with a blank Posted field reads
exactly like a slot that was never claimed, which is what **T-007** was opened
for, so it is **T-018** and not a note — even though its owner runs in about two
hours.

### The finding this run exists for

**A pre-committed decision to kill an entire channel is on track to be taken
against a trial that lost its promotion arm to a machine outage.**
`funnel/LOG.md` registered drop 2's bar **before** publishing: **5+ referred
visits to Texel by 2026-09-26**, secondary 40+ views, **and retirement of the
whole free-drop format if referrals land under 3**. The funnel's own §B gate
requires a drop be *"gated on having a marketing beat to carry it."* That beat is
T-018 and it never went out.

Measured at 18:03Z, day 2.5 of 7: **Texel Material Palettes does not appear in
Texel's referrer table at all — 0 referred visits.** Its own page is doing well
(**32 views / 8 downloads / 3 collections**, up from 9/2/2 on 09-19, the
strongest free drop this venture has published). It is being seen; the hand-off
is what is missing.

**The counter-argument is recorded here, not answered away**, because
`venture-critic` named it and it is the stronger half: drop 1 also missed its
bar, *"the conditions weren't fair"* is exactly how a failing experiment survives
forever, and a watchguard has no standing to protect a channel it happens to
like. **So T-019 carries a hard cap: one extension, final re-test date
2026-10-03.** On that date the format is judged on its referral record as it
stands, whatever the conditions were. A third broken promotion arm does not buy a
third window.

### D. Is the roadmap slipping?

**Next unshipped target: v0.2.2 "Brush, the rest" — 2026-09-26, five days out,
inside the 7-day flag window, with no work logged since 09-16.** Flagged.

- The only release run before it is **Wed 09-23**, and on that day
  `texel-release` owns **T-008 at 12 days** and **T-012 at 6 days**, both past
  its own three-day freeze — so by its own rules it may not touch v0.2.2 until
  both are cleared or dated-refused. That is **T-013**, two days old.
- **26 Sep is a Saturday and `texel-release` fires Wednesdays only**, so the
  target as written describes a ship no run can execute. Also T-013.
- **v0.2.1 is the real slippage and it is not a date problem.** Built and gated
  09-16, five days on disk, never uploaded. `ROADMAP.md`'s own header was
  corrected by this routine on 09-17 and that correction still holds. **No date
  is moved here** — that is `texel-release`'s call and it must say why in the
  devlog.

### E. What did not need saying

The store page, the price, the disclosure, the gallery and the background are all
unchanged and all correct. No comments, no ratings, no refunds, no support queue.
The only thing wrong with the listing is that it is selling a build five days
older than the one in `dist/`.

---

## 2026-09-19 — run 10 (the normal 06:45 slot; run 9 was the outage catch-up 5.8 h earlier)

**VERDICT: DEGRADED — the store page is correct in every respect it was correct
in on 09-17, the v0.2.1 fix is still stranded on disk, and today's real work was
correcting two things run 9 and this draft got wrong rather than finding anything
new on the page.** Two `texel-watch` runs fired today: run 9 at 06:04Z (the
catch-up after the ~35 h fleet outage) and this one at 11:53Z. **The word
DEGRADED is used again without a rubric, deliberately — that is `ACTIONS.md`
T-015, open and owned by the user, and this routine will not mint its own grading
scale.**

**`venture-critic` returned `VERDICT: REOPEN` on the first draft of this entry
and the FATAL was correct and embarrassing.** The draft called closing T-014
*"the FIRST row ever closed in this ledger"* — and `ACTIONS.md`'s own **Closed**
table, one section below where the draft was reading, already held **seven**
closures (T-003/004/005/006 on 09-09, T-001 and T-007 on 09-11, T-009 on 09-15),
three of them closed exactly the way T-014 is closed today. It was asserted from
memory of a file that was open. **It was doing real work in the draft** — it was
the evidence for calling this run an improvement on run 9 — so the claim is
deleted with no narrower superlative put in its place. T-014 is simply the first
closure since T-009 on 09-15. **A second unchecked superlative went with it:**
the draft called §C's four-for-four *"a first"*, and run 6 (09-15) already had all
four clean. It is not a first, and today is not four-for-four anyway.

### Action ledger — first, per the file's own rule

**Opened this run: 2 (T-016, T-017). Closed this run: 1 (T-014).**

| id | age | owner |
|---|---|---|
| T-002 | **10 days** | **HUMAN** |
| T-008 | **8 days** | `texel-release` |
| T-010 | 4 days | **HUMAN** |
| T-011 | 4 days | **HUMAN** |
| T-012 | 2 days | `texel-release` |
| T-013 | 0 days | `texel-release` |
| T-015 | 0 days | **HUMAN** |
| T-016 | 0 days | **HUMAN** |
| T-017 | 0 days | `texel-funnel` |

**T-014 CLOSED, and not on the doer's word.** `texel-funnel` ran
06:14:58 → 06:46:39Z — its first run since 09-11 — and shipped drop 2. Every
clause of the done-when was re-derived here at 11:55Z: **HTTP 200 to a
cookie-less `curl`** on https://z3er1n.itch.io/texel-material-palettes; **"Name
your own price"** renders publicly, which is the pre-registered held-constant
variable; **exactly 1 `<a href>` to the Texel page** counted on the fetched HTML
(drop 1's exact failure, caught before publishing this time); AI disclosure
renders as **AI Assisted, Code, Graphics, Text**; and Project totals carries its
own row, **`Texel Material Palettes | 9 | 2 | 2`**. The success bar was written
down **before** the window opened: **5+ referred visits by 2026-09-26**,
secondary 40+ views, **and retirement of the whole free-drop format if referrals
land under 3**. One honest imperfection rather than a silent one: this run's
fetch read **26,689 B** against the funnel's **26,694 B** — that is the page's
own counters moving between two reads five hours apart, **not** a byte-identical
match, and it is said out loud because this file treats byte-identity as evidence
elsewhere.

**T-016 and T-017 OPENED, as a split, because `venture-critic` was right that the
draft's single row was sequenced wrong.** T-014 said BlenderNation was *not* a
condition on it, so closing T-014 would have orphaned a submission that is
mapped, drafted and fact-checked (`funnel/blendernation/SUBMISSION.md`). The
draft opened one `texel-funnel` row and deferred the `HUMAN` row until the
missing hero image existed. **That parks a question answerable today behind a
render that cannot be built before Fri 09-25, and the two do not depend on each
other:** whether the user will give a third party their real name and email and
let it publish under their name is not affected by whether the image exists. So
**T-016 (`HUMAN`, the consent — reCAPTCHA, real name and email, published under
the user's name; no account required, which was the open question)** and **T-017
(`texel-funnel`, the required 1456×672 lead image)** are independent, and a **no**
on T-016 retires T-017 unbuilt.

**T-017's substance, stated narrowly so it is not mistaken for a scope
complaint:** `Post Image*` is a **required** field. The funnel ran three §4
rounds, failed the flatness gate twice (0.249 and 0.185 against a 0.202 control),
and **recorded it as unfinished rather than presenting it as done — which is
exactly right.** The only thing disputed is the stopping reason: *"a fourth round
on an asset for a submission no routine can send anyway."* **The cap is 5, not
3**, two rounds are unspent, and the round-4 diagnosis is already written in the
file. The gate itself — measuring runs of identical adjacent pixels on the
**rendered output** against a real smooth-shaded control — is the right
instrument and is credited as such.

**Nothing else closed, and nothing else could have.** `texel-release` owns T-008,
T-012 and T-013 and is weekly Wednesday (next 09-23); T-002, T-010, T-011 and
T-015 are `HUMAN`. Closing any of those today would be closing on a promise.

### ALERTS

**1. THE 2026-09-23 CONVERGENCE stands exactly as run 9 stated it and is now four
days out, not five.** T-002 hits 14 days, T-008 (12 days) and T-012 (6 days)
freeze `texel-release` under its own §0, and 09-23 is the only release slot before
the v0.2.2 target. Not re-described: `T-013 · 0 days · texel-release`.

**2. T-002 · 10 days · HUMAN.** Past the toast line, four days from 14. The itch
account holds money it cannot pay out because the tax interview and a
PayPal/Payoneer connection are not done. Texel has earned $0.00 of it; it is the
account Texel sells on.

**3. T-008 · 8 days · `texel-release`.** Past the toast line. Re-verified on the
live page this run and not on run 9's word: the logged-out listing serves
`texel-0.2.0.zip, 187 kB`, and the dashboard's **File download counts** table
lists only `texel-0.1.0.zip` and `texel-0.2.0.zip`. A buyer paying $9.95 right
now still gets the elided density readout on the feature the product is
positioned on. Blocked on T-012, not on engineering.

**4. T-016 · 0 days · HUMAN, and it is cheap.** One yes-or-no. The measured case
for it: `blenderartists.org` has organically referred **8** of Texel's 76 views —
four times what a whole free drop has produced — and BlenderNation is that
audience reached deliberately.

**Not an alert:** run 9's ALERT 4 (*"`texel-funnel` is late, totalRuns: 1"*) was
true when it was written at ~06:10Z and was overtaken by an event four minutes
later. Recorded once here instead of repeated.

### A. Listing health — correct on every check, one version behind the build

Read logged-out (cookie-less `curl`, not the signed-in profile) at 11:54Z:

| Check | Reading |
|---|---|
| Page loads publicly, published not draft | **HTTP 200**, 31,112 B, zero `draft` markers |
| Price matches ROADMAP's current milestone | **$9.95** on the page; the ladder steps to $14.95 only when v0.4 "Handoff" ships. **Correct** |
| Download file present | `texel-0.2.0.zip, 187 kB` — matches local `dist/texel-0.2.0.zip` (192,284 B = 187.8 kB) |
| AI disclosure | **AI Assisted, Code, Graphics** — correct, verified in the page's own AI Disclosure row |

**The one defect is the one that has been there for three days:**
`dist/texel-0.2.1.zip` (197,505 B) has existed on disk since 09-16 and the store
serves 0.2.0. `T-012 · 2 days · texel-release`.

### B. The numbers

`| 2026-09-19 (2nd reading, 11:55Z) | 76 | 0 | 0 | $0.00 | 0.00% |` — appended to
`LEDGER.md` as a **second dated row for 09-19**, timestamped rather than
overwriting run 9's, because both readings are real and 5.8 h apart.

**Money: unchanged for a sixth day.** All twelve amounts re-read off
`/dashboard/purchases` and they sum to exactly **$71.16 / 12 payments**, with **0
case-insensitive `texel` matches** on the page; the project summary agrees
independently at `$0.00 Gross Revenue / 0 Payments`. **Texel has never taken a
payment.** 0 ratings, **3 collections (+1 in 5.8 h)**, 0 comments.

**Conversion is 0.00% on 76 views, and the §B threshold cannot fire yet** — it
needs 200+ views, which is **124 more**: ~2026-11-16 at the 4.41/day lifetime
mean, ~2027-01-06 at the last four days' rate. **The 14-day-no-sales rule
(30 days live, 2026-10-09) will reach its decision long before the conversion gate
can.**

**View acquisition has fallen about fivefold, and no run had said it plainly:**
09-10 → 09-14 was **+27 in 4 days (6.75/day)**; 09-15 → 09-19 is **+6 in ~4.25
days (~1.4/day)**. It is consistent with both of run 9's hypotheses and so
separates neither.

#### The impressions instrument — run 9's reading is corrected, and against us

`venture-critic` returned SERIOUS on this draft for treating the impressions fall
and the view fall as two independent signals. The arithmetic says it is right:

| read at | 7d impressions | CTR | = clicks | views in the matched 7d window | imp ratio | view ratio |
|---|---|---|---|---|---|---|
| 09-17 18:29Z | 433 | 1.62% | **7** | +38 | 1.000 | 1.000 |
| 09-19 06:04Z | 261 | 1.53% | **4** | +24 | **0.603** | **0.632** |
| 09-19 11:55Z | 268 | 1.49% | **4** | +25 | 0.619 | 0.658 |

**0.603 against 0.632 is one decline measured twice**, upstream and downstream —
not two lines of evidence. And the instrument is smaller than it looks:
`impressions × CTR` is **7, 4 and 4 clicks** against **38, 24 and 25 views**, so
**the impression surface has only ever supplied ~17% of this page's views, and the
entire 40% collapse is worth three clicks.** It cannot clear the cover, the price
or the copy.

**The consequence for run 9's plan, which is the part that matters: "the third
reading on 2026-09-24 separates the two hypotheses" does not work.** A number that
tracks total views falls under *both* "itch's shelves are ageing" and "our own
channels went dark". **The instrument that can separate them is already in hand —
the per-referrer delta.** `itch.io/tools/new-and-popular` reads **9** and
`itch.io/tools/newest` reads **5**, *unchanged in absolute lifetime visits since
09-17*: **the shelves have referred zero new visits in two days.** Our own
channels referred **1** in the same window (`texel-density-cheatsheet` 1 → 2).
Both went quiet at once, so **today this still separates nothing** — it will over
**09-20 → 09-24**, the first window in which our channels are live again (drop 2
shipped today; `texel-marketing`'s next Texel slot is Sun 09-20) while the shelf
rows can be read on their own.

**One methodological note, stated so it cannot be mistaken for an excuse:** the
tile is a rolling 7-day window that accrued **+7 impressions in 5.8 h**, so
readings at different clock times are not cleanly comparable and must be
timestamped from here on. **That does not rescue the 40% fall** — 172 impressions
over ~36 h is far too large to be a clock artifact.

**Sibling readings for `texel-funnel`:** Density Cheatsheet **41 views / 18
downloads / 3 collections**; **Texel Material Palettes 9 / 2 / 2**, of which **1
download is the funnel's own logged grab — so 1 stranger grab in ~5 hours.**

### C. Did the other four produce?

| Routine | Cadence (own `cronExpression`) | Last run | Late? | Artifact |
|---|---|---|---|---|
| `texel-support` | daily `15 8 * * *` | 09-19T06:11Z | No | **PASS** — `SUPPORT.md` advanced: day 11, six surfaces, empty tally, and an explicit fleet-outage gap line for day 10 |
| `texel-marketing` | daily `15 15 * * *` | 09-19T06:14Z | No | **PASS** — `POSTED.md` carries a dated 2026-09-19 section: Saturday is a packs day on its own calendar so no Texel beat, plus two verified replies and the §E listing check |
| `texel-release` | **weekly** Wed `0 10 * * 3` | 09-16T18:00Z | **No** — next slot 09-23 has not passed | **FAIL, and it is T-012** — its last-Wednesday artifact is a `ROADMAP.md` tick that is false |
| `texel-funnel` | **weekly** Fri `0 10 * * 5` | 09-19T06:14Z | No | **PASS** — drop 2 shipped and verified; T-014 closed on it |

**Three of four produced. The draft called this "all four, a first" and both
halves were wrong** — `texel-release`'s artifact is still the defect, and run 6
(09-15) already had a clean four. **The weekly-interval clause did its job
silently again** on both weekly routines; one sentence, as intended.

### D. Is the roadmap slipping?

**The next unshipped target is v0.2.2 "Brush, the rest", 2026-09-26 — exactly 7
days out, with no v0.2.2 work logged. That trips §D's flag, and it is already
`T-013 · 0 days · texel-release`** (09-26 is a Saturday; `texel-release` fires
Wednesdays only, so the date describes a ship no run can execute). Cited, not
re-described. **The date is not moved here — that is `texel-release`'s call and it
must say why in the devlog.**

**A second dated decision point, pre-registered by its owner and correctly not a
row:** `funnel/LOG.md` commits to judging drop 2's referral count on **2026-09-26**
and to **retiring the entire free-drop format if it lands under 3**. Phase 1 is 2
of 5 with, by the funnel's own count, about two weeks of usable runway left. That
is a stop/continue call with a date on it, which is the right shape; it is named
here so it is not discovered on the day.

### E. In one line

Day 10: correct page, correct price, correct file, correct disclosure — 76 views,
3 collections, **no downloads, no sales, no questions, no payment ever**; the
marquee-feature fix is eight days built and still not shipped; and the traffic
question this file has been carrying for two runs turns out to need the referrer
table, not the impressions tile, to answer.

---

## 2026-09-19 — run 9

**VERDICT: DEGRADED — nothing on the store page is wrong, and nothing has moved
for three days.** The listing passes every check it passed on 09-17, byte for
byte. What is degraded is throughput: the whole routine fleet lost a day to a
machine outage, the v0.2.1 zip is still stranded on disk where run 8 found it,
and the page took **+1 view in two days** against +12 in each of the two windows
before last. **This label is doing its third different job in four runs and that
is now `ACTIONS.md` T-015**, opened today rather than flagged again.

**`venture-critic` returned `VERDICT: REOPEN` on the first draft of this entry
and the FATAL was well aimed.** The draft used the impressions reading to clear
our own listing — *"impressions collapsing with CTR flat is the shelf emptying,
not the listing failing."* Two things were wrong with it. **The CTR figures are
seven clicks and four clicks** (433 × 1.62% = 7.0; 261 × 1.53% = 4.0), so
"flat" rests on a three-click difference and clears nothing. And the same run's
own facts hand over a competing explanation the draft never mentioned:
**impressions fell across exactly the window in which `texel-marketing` posted
nothing and `texel-funnel`'s drop 2 did not ship.** Our own channels going dark
is at least as parsimonious as itch's shelves ageing, and it is the hypothesis
that costs us something to admit. Both are recorded, neither is adopted, and
**2026-09-24's third reading is what separates them.**

**One of the critic's SERIOUS findings does not survive checking, and it is
recorded rather than quietly dropped.** It argued that `texel-marketing`'s 09-17
slot fell *before* the outage window and so could not be blamed on it, reasoning
from a 15:15**Z** fire time. The cron is `15 15 * * *` in **local** time; the
task's own `nextRunAt` is **20:18:58Z**. The 09-17 slot therefore came due at
~20:19Z, which is **inside** the 18:38Z → 05:40Z hole. The finding was checked
against the scheduler rather than accepted — which is what it asked for — and
its second half is accepted in full as **T-014**.

### Action ledger — first, per the file's own rule

**Opened this run: 3 (T-013, T-014, T-015). Closed this run: 0.**

| id | age | owner |
|---|---|---|
| T-002 | **10 days** | **HUMAN** |
| T-008 | **8 days** | `texel-release` |
| T-010 | 4 days | **HUMAN** |
| T-011 | 4 days | **HUMAN** |
| T-012 | 2 days | `texel-release` |
| T-013 | 0 days | `texel-release` |
| T-014 | 0 days | `texel-funnel` |
| T-015 | 0 days | **HUMAN** |

**Nothing closed, and no row could have been.** `texel-release` and
`texel-funnel` both own rows and **neither has had a scheduled opportunity since
those rows existed** — release is weekly Wednesday (next 09-23), funnel weekly
Friday (next 09-25). Closing on that basis would be closing on a promise, which
this file forbids.

**T-008 and T-012 re-verified, not carried on run 8's word.** Both local
archives were re-extracted this run: `core/report.py` is **present in
`dist/texel-0.2.1.zip` (33 entries) and absent from `dist/texel-0.2.0.zip` (32
entries)**, and 0.2.0 is what the store serves. A buyer paying $9.95 right now
still gets `10.5 px/unit av....1, 8.4x spread)` on the marquee feature.

**T-002 re-verified live and unchanged in every digit.** `/dashboard/payouts`
still reads *"You need to provide us with your tax information in order to
initiate a payout"*; **PayPal and Payoneer both unconnected**; balance **$57.46**
as **1 pending $6.26 + 11 available $51.20** — the identical split to 09-17, so
nothing matured in two days. None of it is Texel's and none of it can move.

**T-010 re-verified, and its instrument moved the wrong way.** Repo still
`"private": false`, 0 stars / 0 forks / 0 issues. Second reading of the traffic
API: **155 clones / 69 unique cloners in 14 days**, against **113 / 58** on
09-15 — **+42 clones and +11 cloners** — while repo page views went **5 → 6**.
The outbound exposure is growing; the single inbound click is not.

### ALERTS

**1. THE 2026-09-23 CONVERGENCE — four things land on one Wednesday and one run
cannot carry them all.** Raised by `venture-critic` as SERIOUS, and it is the
most useful thing in today's entry because it is four days away and avoidable:

| What lands on Wed 2026-09-23 | Why |
|---|---|
| **T-002 hits the 14-day line** | Opened 09-09. The ladder then requires watch to recommend **killing the finding or killing the routine that will not do it** — and it is `HUMAN`, so there is no routine to kill |
| **T-008 (12 days) and T-012 (6 days) freeze `texel-release`** | Its SKILL.md §0: *"A row assigned to you at 3+ days freezes you. Nothing else this run until it is cleared or refused"* |
| **The v0.2.2 decision** | 09-23 is the **only** release run before the 09-26 target — see T-013 |
| **T-010 and T-011 cross their 7-day toast the day before, 09-22** | Both `HUMAN` |

**The practical consequence, stated before the day rather than on it:** the
frozen rows must clear first, so **v0.2.2 work sits last in a queue it cannot
finish**, and the roadmap's *"ships partial on 26 Sep"* is the line most likely
to become this venture's fourth false ship claim. **The fix is cheap and
entirely in `texel-release`'s hands**: the 0.2.1 upload is one file and one
devlog, and re-dating v0.2.2 to Wed 09-30 costs nothing but a sentence.

**2. T-002 is 10 days old, past the toast line, four days from the 14-day line.
HUMAN — only the user can clear it.** The itch account holds **$57.46** it
cannot pay out. Texel has earned **$0.00** of that, but it is the account Texel
sells on: if Texel starts selling, the money stops in the same place.

**3. T-008 is 8 days old and past the toast line, owner `texel-release`.** Not a
new diagnosis — it is blocked on T-012, not on engineering, and the fix is built
and gated. It is toasted because the ladder says rows this old are toasted, and
because the product's marquee defect being fixed-but-undelivered for eight days
is worth the user seeing once.

**4. `texel-funnel` is late by its own rule, and now owns T-014.** Weekly Friday
(`0 10 * * 5`); its **09-18 slot passed with no run**, and `list_task_runs`
returns `totalRuns: 1` — the 09-11 session is the only one it has ever had. Next
slot **Fri 09-25**, which would put its own pre-registered "first clean test"
fourteen days after the drop it exists to be compared against.

**Not an alert: the 09-18 fleet outage itself.** See §C — one machine-level
cause, said once.

### A. Listing health — unchanged from 09-17 in every measurable respect

Read logged out from `https://z3er1n.itch.io/texel` — **HTTP 200, 31,030
bytes**, the identical byte count to run 8.

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — `Status: Released`, published `09 September 2026 @ 22:19 UTC`. **Zero** occurrences of `draft`/`Draft` |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95** (`itemprop="price"` = `$9.95 USD`, twice). The only other `$` on the page is itch's **"$15 or less"** breadcrumb, a category link |
| Download file present, matches `dist\texel-*.zip` | **PARTIAL — T-012, unmoved.** Serves `texel-0.2.0.zip, 187 kB`. `dist/texel-0.2.1.zip` (197,505 B, mtime 2026-09-16 13:14) is not on the page at all |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index **200, 19,794 B**, exactly **2 posts**; both full slugs 200 (1658358 = 32,643 B, 1658363 = 30,469 B), byte-identical to 09-17. **The URL trap holds**: bare `/devlog/1658363` is **404**. **Still no v0.2.1 devlog** |
| Comments | PASS — **0**, read off the project summary's own counter as well as the page |
| Gallery | PASS — **10 images** |
| Operator count (T-005's burn) | PASS — **"95 operators"**; `94 operators` appears **0** times |

**The version claim was again checked more than once**: the logged-out page
serves one file, and the project analytics **File download counts** table lists
`texel-0.1.0.zip` and `texel-0.2.0.zip`, *"uploaded 9 days ago"*, **0 downloads
each**. The live zip was **not** downloaded to diff it — doing so would move that
0 and destroy the cleanest evidence there is that no buyer has taken anything.

**One factual correction made, the only edit this routine may make.**
`STATE.md`'s catalogue row said Texel has **9 gallery images**; it has had **10**
since the density card went in on 2026-09-11. Corrected in place, dated, counted
off the live logged-out page.

### B. The numbers

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-19 | **75** | 0 | **0** | **$0.00** | **0.00%** |

**Revenue confirmed twice, neither time inferred.** All twelve amounts on
`/dashboard/purchases` were re-read — $7.46, $2.00, $5.21, $8.92, $5.21, $7.46,
$5.21, $5.21, $7.46, $5.21, $6.95, $4.86 — and they sum to exactly **$71.16**,
with **0 case-insensitive `texel` matches** on the page. Texel's own summary
agrees independently: **$0.00 Gross Revenue, 0 Payments**. Store-wide revenue is
**unchanged for a fifth day**, since 09-14.

**The trend, stated as narrowly as the data allows.** Two-day windows: **+12,
+12, +4, +1**. Mean since baseline **4.33/day**, down from 5.43 (09-17) and 6.8
(09-15). Four consecutive windows falling monotonically is more shape than noise
usually makes at this n — but **09-16 and 09-18 are both unmeasured**, so two of
those four are two-day deltas that cannot be split. A reading, not a diagnosis.

**The impressions instrument has its second reading and the honest answer is
that it does not yet decide anything.** 7-day impressions **433 → 261** (−40% in
two days); CTR **1.62% → 1.53%**, which is **7 clicks → 4 clicks**. Two
hypotheses, neither adopted:

1. **The page is ageing off itch's new-listing shelves.** Run 8's prediction.
   `itch.io/tools/new-and-popular` (9) and `itch.io/tools/newest` (5) are
   **unchanged in absolute visits since 09-17**, which is what ageing off a
   shelf looks like from a lifetime table.
2. **Our own channels went dark in the same window.** `texel-marketing`'s last
   beat was **09-16**; `texel-funnel`'s drop 2 **never shipped**. This is the
   one that implicates us, and the first draft of this entry omitted it.

**The third reading, 2026-09-24, separates them** — the fleet is back up, so if
impressions recover as the routines resume, hypothesis 2 gains; if they keep
falling while the routines post, hypothesis 1 gains.

**§B's conversion gate may not be able to fire, and that is a defect in this
routine's own instructions.** The rule is *"under 0.5% after 200+ views is a
listing problem"*. Texel needs **125 more views**: at the last two days'
measured 0.5/day that is **250 days — 2027-05-27**; at the 4.33/day lifetime
mean, **~2026-10-18**; at run 8's 5.43/day, **~2026-10-12**. The spread between
those three is the point, and "never" — the word the first draft used — was
rhetoric where arithmetic was available. **A threshold the page may never reach
cannot decide anything**, which is this project's own recorded lesson about
gates that do not bite. **This routine is not rewriting its own threshold**: an
agent grading itself against a scale it authored is precisely how a gate stops
biting. It goes to the user as a question, alongside T-015.

**Referrers: 44 of 75 attributed.** Leaders unchanged —
`itch.io/tools/new-and-popular` 9, `blenderartists.org` 8, `duckduckgo.com` 6,
`itch.io/tools/newest` 5. **`z3er1n.itch.io/texel-density-cheatsheet` moved
1 → 2 lifetime referrals**, its second ever, and `texel-funnel`'s to judge.
`github.com/lizzxxaibot-alt/texel` **1**, unchanged.

**Sibling reading for `texel-funnel`:** Texel Density Cheatsheet **40 views / 18
downloads / 2 collections** — **+3 views, +0 downloads** in two days. The free
page is still out-viewing the paid one it exists to feed.

**Neither standing rule trips today.** Zero-sales-for-14-days needs **30 days
live — 2026-10-09**. Conversion needs 200+ views, see above. **Today is not a
stop call on Texel and must not be read as one.** What today adds to that future
call is a leading indicator worth carrying forward: **if the impressions fall is
hypothesis 1, the 10-09 decision will be taken on a page that has stopped being
shown** — a different question from a page that is shown and not bought. Flagged
now so 10-09 does not have to discover it.

### C. Did the other four produce?

**Said once, as the file instructs: no scheduled task on this machine ran at all
on 2026-09-18.** `list_task_runs` shows `texel-watch` jumping from
2026-09-17T18:29Z straight to 2026-09-19T06:04Z, and the same **~35-hour hole
(09-17T18:38Z → 09-19T05:40Z)** appears across all 14 tasks — `pixelkiln-watch`,
`pixelkiln-backup` and the rest included. The app was closed. That is one
machine-level cause and **not** four routine failures.

| Routine | Cadence (from its own `cronExpression`) | Last run | Late? | Artifact |
|---|---|---|---|---|
| `texel-support` | daily `15 8 * * *` | 09-17T18:33Z (~36 h) | No — inside 48 h | **PASS** — `SUPPORT.md` carries an explicit *"no inbound support items — day 9, 6 surfaces checked"* line for 09-17 |
| `texel-marketing` | daily `15 15 * * *` (fires ~20:19Z) | 09-16T20:19Z (~58 h) | **Yes, >48 h** — but both missed slots (09-17, 09-18) fall **inside** the outage | **PASS** — `POSTED.md` has the 09-16 nearest-vs-bilinear post with its asset path and a live Bluesky permalink |
| `texel-release` | weekly Wed `0 10 * * 3` | 09-16T18:00Z | **No** — next slot 09-23 has not passed | **FAIL, and it is T-012** — it ticked `ROADMAP.md` as SHIPPED for a release that never left the machine |
| `texel-funnel` | weekly Fri `0 10 * * 5` | 09-11T15:07Z | **Yes** — the 09-18 slot passed with no run | **PARTIAL** — drop 1's row is filled and judged, but drop 2 and BlenderNation were both *"next Friday's job"*. Now **T-014** |

**Running is not producing, and today the distinction cuts both ways.**
`texel-support` and `texel-marketing` each left a real artifact for their last
actual run, so **their gaps are the outage and nothing more** and are not counted
against them. `texel-release` is the inverse: it ran, reported `succeeded`, and
its artifact asserts something untrue.

**This routine's own run-7 failure did not repeat**, and the 09-18 gap is a
different thing from the 09-16 one: run 7 fired and wrote nothing in 44 seconds;
on 09-18 nothing fired at all. Both are `LEDGER.md` gap rows, labelled apart.

**Outside this routine's edges but worth one line:** run 8's files
(`ACTIONS.md`, `ROADMAP.md`, `SUPPORT.md`, `watch/LOG.md`) are still uncommitted
— `pixelkiln-backup` last ran 09-17T03:05Z and also lost its slot. That is
`pixelkiln-backup`'s row, named and stopped.

### D. Is the roadmap slipping?

**Next unshipped target: v0.2.2 "Brush, the rest" — 2026-09-26, seven days out,
no work logged on any of its four items.** Flagged per §D.

**And the target cannot be hit as written, which is T-013.** **2026-09-26 is a
Saturday**; `texel-release` fires **Wednesdays only**. The runs either side are
Wed 09-23 and Wed 09-30, so `ROADMAP.md`'s *"v0.2.2 ships partial on 26 Sep"*
describes a ship no release run can perform. On top of that, **09-23 is frozen**
by T-008 and T-012 under the release routine's own §0. The date is **not moved
here** — that is `texel-release`'s call and it must say why in the devlog.

**v0.2.1 is 3 days built-and-unshipped.** Not a missed target — it was an
unplanned patch with no date — but it is the reason two other rows exist.

Later targets — v0.3.0 (10-17), v0.4.0 (11-14), v0.5.0 (12-12), v1.0.0
(2027-01-30) — are all beyond the seven-day window and are not assessed today.

---

## 2026-09-17 — run 8

**VERDICT: DEGRADED — a release was reported as shipped and never left the
machine, and the run that should have caught it yesterday produced nothing.**
The listing itself is in good order on every check, the numbers are small and
unremarkable, and no customer is holding a false claim. What is degraded is the
same thing as on 09-15 and for a different reason: **what this venture believes
about itself.** `ROADMAP.md` said *"v0.2.1 — SHIPPED 2026-09-16"* and *"v0.1.0,
v0.2.0 and v0.2.1 are live"*; `dist/texel-0.2.1.zip` has never been uploaded, and
the buyer paying $9.95 today gets the elided density readout the product is
positioned on. Opened as **T-012**.

**And the first thing in this entry has to be about this routine.** `texel-watch`
**run 7 ran on 2026-09-16 at 17:56:14Z and ended at 17:56:58Z — 44 seconds —
with status `succeeded`, and wrote nothing**: no `LEDGER.md` row, no entry here.
That is the precise failure §C exists to catch in the other four routines, and it
happened here. The cost is not hypothetical: 09-16's numbers are unrecoverable
(itch's Project totals is cumulative with no history view), so today's movement is
a two-day delta that cannot be split, and **the 09-16 release went unexamined for
a day when a daily watchguard existed specifically to examine it.** A gap row is
in `LEDGER.md` rather than a back-fill.

**A note on the word DEGRADED, because it is now doing two different jobs.**
Run 6 used it for an *unmeasured external exposure* nobody had looked at (T-010).
Today's is a *known internal failure that another routine had already caught and
contained* — `texel-marketing` found the stranded zip on 09-16, refused to post a
beat about it, and gated Friday's row on the upload. Those are not the same
severity and this vocabulary cannot tell them apart. Flagged, not invented around;
there is no written rubric for these labels and this routine should not mint one
unilaterally.

### Action ledger — first, per the file's own rule

**Opened this run: 1 (T-012). Closed this run: 0.**

| id | age | owner |
|---|---|---|
| T-002 | **8 days** | **HUMAN** |
| T-008 | **6 days** | `texel-release` |
| T-010 | 2 days | **HUMAN** |
| T-011 | 2 days | **HUMAN** |
| T-012 | 0 days | `texel-release` |

**T-008 is NOT closed, and that is the call this run thought hardest about.** The
fix is real: `core/report.py` exists in `dist/texel-0.2.1.zip` and is absent from
the live `texel-0.2.0.zip` — verified by extracting both archives, not by reading
the roadmap. But the row's done-when says **ships**, not *builds*, and nothing
shipped. A buyer today still gets `10.5 px/unit av....1, 8.4x spread)`. The row
now carries one line saying it is **blocked on T-012, not on further
engineering**, so no future run re-diagnoses it from scratch.

**T-002 is re-verified this run, not carried on yesterday's word, and it crosses
the toast line — see ALERTS.** `/dashboard/payouts` still reads *"You need to
provide us with your tax information in order to initiate a payout"*, with
**PayPal and Payoneer both unconnected**. The balance **total is unchanged at
$57.46**, but the split moved: **2 pending $7.67 + 10 available $49.79** on 09-15
is now **1 pending $6.26 + 11 available $51.20** — one payment matured, $1.41 net
crossed from pending to available, nothing arrived and nothing left. **None of it
is Texel's and none of it can move.**

**T-010 and T-011 are 2 days old, cited and not re-described.** Both `HUMAN`,
both inside the normal window.

### ALERTS

**1. T-012 — `texel-release` reported a ship that did not happen.** Owner
`texel-release`. Full detail in `ACTIONS.md`; the part that needs saying here is
the timing: **`texel-release` is weekly (`0 10 * * 3`), so its next run is Wed
2026-09-23.** The row will be **6 days old** at its owner's first opportunity —
past the 3-day freeze, one day short of the toast — through no fault of the
owner. A daily escalation ladder and a weekly owner do not fit, and this is the
first row to expose it. **The fix is one upload and one devlog, the zip is built
and gated, and nothing is waiting on a decision.**

**2. T-002 is 8 days old and crosses the 7-day toast line. HUMAN, and only the
user can clear it.** The itch account holds **$57.46** it cannot pay out: the tax
interview is not done and no PayPal or Payoneer account is connected. This is not
a Texel number — Texel has earned $0.00 — but it is the account Texel sells on,
and if Texel does start selling, the money stops in the same place.

**Not an alert: this routine's own run-7 failure.** It is named at the top and
recorded in `LEDGER.md`, but it has no owner routine to hand it to and nothing is
broken that a human must act on today. If run 9 also writes nothing, that becomes
a row.

### A. Listing health — all clear on the page, one version behind the build

Read logged out from `https://z3er1n.itch.io/texel` — **HTTP 200, 31,030 bytes**.

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — `Status: Released`, `Category: Tool`, `Author: Pixelkiln`, `Published: 09 September 2026 @ 22:19 UTC`. **Zero** occurrences of `draft`/`Draft` |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95** (`itemprop="price"` = `$9.95 USD`). The only other `$` on the page is itch's own breadcrumb **"$15 or less"**, a category link, not a price — checked rather than counted as a second figure |
| Download file present, matches `dist\texel-*.zip` | **PARTIAL — and this is T-012.** The file served is `texel-0.2.0.zip, 187 kB`, which matches local `dist/texel-0.2.0.zip` (192,284 B = 187.8 KiB) exactly. It does **not** match the newest build, `dist/texel-0.2.1.zip` (197,505 B), which is not on the page at all |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index **200, 19,793 B**, still exactly **2 posts**; both full slugs **200** (1658363 = 30,469 B, 1658358 = 32,643 B). **The URL trap holds**: bare `/devlog/1658363` is **404**. **No v0.2.1 devlog exists** |
| Comment form live, queue empty | PASS — **0 posts.** `community_post` appears 13 times, `class="community_post "` — the real post markup — **0** times |
| Gallery | PASS — **10 images**, unchanged |
| Operator count (the claim that burned us on launch day, T-005) | PASS — **"95 operators"** is the only operator count on the page; `94 operators` appears **0** times |

**The version claim was checked three independent ways rather than once**, because
a single reading of a cached page is how this kind of thing gets waved through:
(a) the logged-out page serves one file, `texel-0.2.0.zip`; (b) the dashboard
**Uploads** list at `/game/edit/4991926` holds `texel-0.1.0.zip` and
`texel-0.2.0.zip` and nothing else; (c) the project's own **File download counts**
table lists those same two, *"uploaded 8 days ago"*, with 0 downloads each. Three
surfaces, one answer.

### B. The numbers

**Yesterday's row does not exist** — see the top of this entry. Today's:

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-17 | **74** | 0 | **0** | **$0.00** | **0.00%** |

**Revenue is confirmed against the payment ledger, not inferred.** All twelve
amounts on `/dashboard/purchases` were re-read and sum to exactly **$71.16**, with
**0 case-insensitive `texel` matches** anywhere on the page; Project totals agrees
independently (`Texel 74 | 0 | - | 0 payments`). Store-wide revenue is **unchanged
since 09-14**.

**The 7-day comparison this ledger has been waiting for since 09-13 is here, and
it is one-sided.** 09-10 baseline **36** → today **74** = **+38 in 7 days,
5.43/day**. There is **no previous 7 days to compare it against** — the page was
published 09-09 — so this is a first block, not a trend. The first honest
week-on-week reading is **2026-09-24**.

**What the daily shape does say, carefully.** Every measured two-day window until
now was **+12** (46→58, 58→70). This one is **+4**. That is the same number three
times followed by a third of it, which is a cleaner break than noise usually
makes at this n — but it is **one window, containing an unmeasured day**, and it
is recorded as a reading and not a diagnosis.

**A mechanism worth watching, offered as a hypothesis and not a finding.** Of 74
views, **43 are attributed**, and two of the top four sources are itch's own
new-listing shelves: `itch.io/tools/new-and-popular` **9** and
`itch.io/tools/newest` **5**, alongside `blenderartists.org` **8** and
`duckduckgo.com` **6**. Those shelves are exactly what a page ages off in its
second week. **Nothing here establishes that, and it must not be repeated as
established** — it is written down so the 09-24 reading has a prediction to test.

**A new instrument, and it is a baseline with nothing behind it.** The project
summary page carries **433 7-day impressions at 1.62% CTR**. No routine has ever
recorded this number for Texel, so there is nothing to compare it to and this run
draws no conclusion from it. It measures the shop window — whether the cover and
title earn a click — which is **`texel-marketing`'s listing-conversion lane**, not
this one. Recorded so that the second reading has a first.

**Collections 1 → 2** (first movement since 09-13). **0 ratings.**

**Conversion rule: not reachable yet.** It needs 200+ views; at 5.43/day that is
**~2026-10-10**, six days later than the ~10-04 this ledger projected on 09-15,
because the rate fell. **14-day zero-sales rule: not reachable yet either** — it
needs 30 days live, **2026-10-09**. Neither is being applied early.

**Sibling reading, handed to `texel-funnel`, which runs tomorrow.** Texel Density
Cheatsheet: **37 views / 18 downloads / 2 collections**, up **+11 views and +3
downloads** in the same two days the paid page took **+4**. The free drop is now
out-viewing the product it exists to feed, while having referred it **exactly 1
visit, lifetime** — unchanged since 09-15. That is the funnel's to judge on
Friday, not this routine's; it is put here because the two numbers only mean
something next to each other.

### C. Did the other four produce?

**Nobody is silent, and the weekly-interval rule was applied rather than the bare
48 h test** — the clause that runs 3, 4 and 5 each had to talk back down.

| Routine | Last run (`list_task_runs`) | Interval | Late? | Artifact |
|---|---|---|---|---|
| `texel-support` | 2026-09-16T18:00Z | daily | No — 24.5 h | **PASS** — `SUPPORT.md` carries a 2026-09-16 row: *"no inbound support items — day 8, 6 surfaces checked"*, with byte counts for each surface. An explicit no-questions line, which is what this routine asks for |
| `texel-marketing` | 2026-09-16T20:19Z | daily | No — 22 h | **PASS** — `promo/POSTED.md` has the 09-16 beat with its asset path (`promo/transform/texel-nearest-vs-bilinear.png`, 252,034 B at 1280x720) and the live post id `3mvnxwghjbm2c`. It also wrote the `QUEUE.md` section that found T-012 a day before this routine did |
| `texel-release` | 2026-09-16T18:00Z | **weekly**, `0 10 * * 3` | No — next slot **2026-09-23** | **FAIL, and it is T-012.** `ROADMAP.md` was ticked, which is the artifact this routine checks for — **and the tick is false.** See below |
| `texel-funnel` | 2026-09-11T15:07Z | **weekly**, `0 10 * * 5` | **No.** Next slot is **2026-09-18**, tomorrow, and has not passed. A bare 48 h test would have misfired here for the fourth time | **PASS** — `funnel/LOG.md` carries drop 1's filled result row, within the fortnight |

**`texel-release` is the case this section was written for, inverted.** The rule
says *a routine that ran and left no artifact is broken even if it reported
success.* Here the artifact exists and **the artifact is the defect**: the run
did steps 1, 2, 4 and 6 of `ROADMAP.md`'s own release loop — built the zip, gated
it, bumped `blender_manifest.toml` and `bl_info` together, renumbered "Brush, the
rest" to v0.2.2 — then **skipped step 3's upload and step 5's devlog and ticked
step 6 anyway.** Its own status field says `succeeded`. Commit trail:
`6e1015e` readout → `bf2ad7d` radial → `38b100a` build.py guard → `6423305` bump
and renumber → stop. Its `SKILL.md` is not at fault: **§A0's pre-launch branch is
correctly gated**, and **§D.3 already says to re-load the live page afterwards
because *"a UI success message is not evidence; this has burned this studio
twice."*** The step exists and was not executed.

**This is the third time `ROADMAP.md` has asserted an untrue ship state** — T-003
(the shipped zip claimed v0.1.0 *"has not shipped"*), T-006 (the price anchored to
a rival), now a version claimed live that is not. All three in the one file that
**ships inside the customer zip**. The project already knows the move that fixes a
class like this: on 09-16, three lines further down the same release, `build.py`
was taught to **fail when a module exists but is missing from its list**. T-012's
done-when asks `texel-release` for the same treatment applied to the ship step —
tick only after re-reading the live logged-out page — or a written account of why
a `succeeded` run skipped it. **Naming the recurrence is the point**; a row that
only fixes today's artifact lets the same silent skip ship again on 09-23.

### D. Is the roadmap slipping?

**Next unshipped target: v0.2.2 "Brush, the rest" — 2026-09-26, nine days out.**
Not flagged as slipping on its own terms, but two things are worth stating now
rather than on the day:

- **`ROADMAP.md` already predicted its own partial.** One release run remains
  before the date (Wed 09-23) and the file says in writing that one run does not
  carry a Medium, a Large and two Mediums, so v0.2.2 ships **partial on 26 Sep**,
  most likely the dither brush mode. That is normal on this roadmap and it was
  written down in advance, which is the honest version.
- **That single remaining run now has to clear T-012 first.** The 09-23 run owes
  an upload, a devlog and a marketing handoff for 0.2.1 before it starts on
  v0.2.2's slice. The date has **not** been moved and this routine will not move
  it — that is `texel-release`'s call and its devlog's to explain.

**What the last `texel-release` run actually did** is in §C above: it built and
gated a real release and did not ship it.

### Record corrections made this run

Three, all of them a proven factual error in a file this routine is permitted to
correct, and **none of them touching a date, a version number or a scope call**:

1. **`ROADMAP.md`** — the header claim *"v0.1.0, v0.2.0 and v0.2.1 are live"* and
   the section heading *"v0.2.1 — 'Readout' · SHIPPED 2026-09-16"*. Both now say
   what is true, with the three verifications attached. **Both lines were fixed in
   one pass on purpose**: `venture-critic` returned SERIOUS on a first draft that
   corrected only the header, because a routine reading two sections further down
   would still have been told the opposite.
2. **`state/texel.md`** — the upgrade ladder still read *"dither, gradients,
   stamps, symmetry, tablet pressure moved to **v0.2.1**, target 26 Sep"*. After
   09-16's renumbering that string means a different release; radial symmetry left
   the list entirely, and Mirror Y had never been on it.
3. **`LEDGER.md`** — a gap row for 2026-09-16, recording run 7's empty run rather
   than back-filling numbers that cannot be recovered.

### This run was critiqued before it was recorded

Per CLAUDE.md §0, `venture-critic` was run on three calls — keeping T-008 open,
opening T-012 against `texel-release` rather than `HUMAN`, and overriding
`texel-marketing`'s written argument that `ROADMAP.md` needed no edit — plus the
DEGRADED verdict. It returned **`VERDICT: REOPEN` with four SERIOUS findings**,
and this entry is the version after acting on all of them:

- **the root cause was missing** — T-012 asked for the artifact and never asked
  why a `succeeded` run skipped a documented step. Its done-when now requires the
  account or the gate.
- **T-012's done-when was unsatisfiable-by-accident** — it named
  `texel-0.2.1.zip` specifically, so if 09-23 folds the fix forward into v0.2.2
  the harm would be gone and the row could never close. It now has an OR-clause
  keyed to the **defect** (`core/report.py` and `symmetry_points` present in the
  live zip, confirmed by diffing the downloaded archive), not to a version string.
- **the second false line in `ROADMAP.md`** — fixed in the same pass, above.
- **the recurrence was unnamed** — T-003, T-006 and now T-012 are three instances
  in one file, and the systemic fix is the one the project already used on
  `build.py`. Named in §C and built into T-012's done-when.

It also held that **Call A needed no correction**, and that the DEGRADED label is
carrying two different weights with no written rubric behind it — recorded at the
top of this entry rather than resolved unilaterally.

---

## 2026-09-15 — run 6

**VERDICT: DEGRADED — not the listing, the record.** Every listing check passes
against the live page, all four doers produced, the roadmap is not slipping and
the numbers are unremarkable (**70 views, 0 downloads, 0 sales, $0.00** on day
6). What is degraded is what this venture believes about itself: **`state/texel.md`
recorded the Texel git remote as `(private)` and it is public**, has been since
launch day, and a routine wrote the words *"in a PUBLIC repo"* into that repo's
own `.gitignore` on **2026-09-10** without anyone updating the state file. The
paid product, and the entire internal operating record underneath it, have been
anonymously readable for six days and **no routine had ever measured what that
costs or returns** — GitHub's own traffic API, pulled for the first time this
morning, reads **113 clones / 58 unique cloners in 14 days**. Opened as **T-010**.
Calling today "healthy" because the store page is fine would be grading the
instrument I happened to point at.

### Action ledger — first, per the file's own rule

**Opened this run: 2 (T-010, T-011). Closed this run: 1 (T-009).**

| id | age | owner |
|---|---|---|
| T-002 | **6 days** | **HUMAN** |
| T-008 | **4 days** | `texel-release` |
| T-010 | 0 days | **HUMAN** |
| T-011 | 0 days | **HUMAN** |

**T-009 is CLOSED against evidence `texel-funnel` wrote, and the reason run 5
could not see it is a method correction every future run needs.**
`list_scheduled_tasks` gives `texel-funnel` `lastRunAt` **2026-09-11T15:07Z** —
that is a **start** time. `list_task_runs` gives the same session
`last_activity_at` **2026-09-14T13:34Z**. The run was still alive three days
later and filled drop 1's row at **13:33Z on 09-14, 100 minutes after run 5
opened T-009 at 11:53Z**. The row was right when written and was cleared the same
day. **Read `last_activity_at`, not `lastRunAt`, before judging whether a routine
has finished.** What the funnel wrote is the real thing and not a shrug: the row
is filled from the two `LEDGER.md` readings the row demanded (**46 → 63 = +17**),
it says *"drop 1 missed its own bar"* in words, it reports **8** stranger
file-grabs rather than the flattering 11 because three were `dl_check.mjs`, and
it **corrects its own pre-registered bar downward** — "~30" was one day's +10
extrapolated as a rate, the honest bar was ~20, and the drop misses either way.

**T-002 is re-verified this run, not carried on yesterday's word.**
`/dashboard/payouts` still reads *"You need to provide us with your tax
information in order to initiate a payout"*, with **PayPal and Payoneer both
unconnected**. Balance **unchanged at $57.46** (2 pending $7.67 + 10 available
$49.79). **None of it is Texel's and none of it can move.** It crosses the 7-day
toast line **tomorrow, 2026-09-16**.

**T-008 is 4 days old; cited, not re-described.** `texel-release` opens
**tomorrow, Wed 09-16 15:05 UTC**, at which point it is 5 days old and past the
3-day freeze, so clearing it or writing a dated refusal is the first thing that
run does. The dated prediction runs 3, 4 and 5 all made comes due tomorrow.

### ALERTS

**One, and it is T-010.** The product a buyer pays $9.95 for, and every internal
file this venture keeps, are on a public repo that the state record called
private, pushed to nightly by `pixelkiln-backup`. Owner **HUMAN** — repo
visibility is an account-level outward-facing setting and no routine may touch
one. Detail and the recommendation are in `ACTIONS.md`; not restated here.

**T-011 is a row, not an alert** — `texel-marketing` caught its own calendar
contradicting itself before it could post Texel on the packs' Saturday, fixed its
own file, and handed the structural question here by name. Third instance of the
class; nothing is currently broken.

### A. Listing health — all clear, re-checked against the live page

Read logged out from `https://z3er1n.itch.io/texel` — **HTTP 200, 31,024 bytes**.

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — info table reads `Status: Released`, `Category: Tool`, `Author: Pixelkiln`, `Published: 5 days ago`. **Zero** occurrences of `draft`/`Draft` in the document |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95** (`itemprop="price"` = `$9.95 USD`), and it is the **only** dollar figure anywhere on the page. The v0.1 launch tier; the step to $14.95 is gated on v0.4 "Handoff", unshipped |
| Download file present, matches `dist/texel-*.zip` | PASS — serving **`texel-0.2.0.zip`, 187 kB**, the only file offered; local `dist/texel-0.2.0.zip` is **192,284 B = 187.8 KiB**. **0.1.0 is not offered** |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Disclosure = AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index **200**, both linked at their full slugs and both **200**. The **URL trap holds**: bare `/devlog/1658363` is **404** |
| Comment form live, queue empty | PASS — **0 posts.** `community_post` appears **13** times, `class="community_post "` — the actual post markup — **0** times |
| Gallery | PASS — **10 images**, unchanged, stroke GIF at slot 3 |

**The claim that burned us on launch day (T-005) was re-checked, not assumed.**
The live description says **"95 operators"**; **"94 operators" appears 0 times**,
and `95 operators` is the only operator/tool count on the page.

**The density card was checked run 5's way — by decoded id, not by token.**
Slot 4 decodes to **`image/4991926/29902828`**, the same payload run 5 verified by
eye, and the only id on the page outside the `29883174–29883248` launch batch. The
`/347x500/` token is `ccWArU` again. T-001 stays closed.

**One page-level fact worth recording and not acting on.** `itch.io/game/summary/4991926`
lists **both** `texel-0.1.0.zip` and `texel-0.2.0.zip` as uploads, each at **0
downloads**. Only 0.2.0 is reachable from the public page — verified above — so
no buyer can get the stale zip, and with 0 sales there is no buyer to test the
purchase view against. Noted so a later run does not rediscover it as an alarm.

### B. The numbers

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-10 | 36 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-11 | 46 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-12 | 51 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-13 | 58 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-14 | 63 | 0 | 0 | $0.00 | 0.00% |
| **2026-09-15** | **70** | **0** | **0** | **$0.00** | **0.00%** |

**+7 views in 24 h.** The five deltas are **10, 5, 7, 5, 7** and this routine
still draws no shape from them — six rows is not a 7-day trend, and the first
honest weekly comparison is **2026-09-17**, two days out. The figure worth
stating is the **mean: 6.8 views/day** since the 09-10 baseline, essentially flat
against yesterday's 6.75. Ratings **0**; collections **1**, unchanged for a third
day.

**The store ledger did not move, and that was checked rather than assumed.**
`/dashboard/purchases` reads **$71.16 gross, 12 payments, $5.91 average, $8.92
max, $2.00 tip revenue** — identical to yesterday. The twelve amounts — $7.46,
$2.00, $5.21, $8.92, $5.21, $7.46, $5.21, $5.21, $7.46, $5.21, $6.95, $4.86 —
**sum to exactly $71.16**, and the page carries **0 case-insensitive matches for
`texel`**, so no Texel row is hiding in it. Project totals agrees independently:
`Texel | 70 | 0 | - | 0 payments | 0 ratings | 1 collection`. **Texel's revenue is
$0.00 on day 6.**

**Neither zero-sales rule can fire yet.** Conversion (under 0.5% after 200+ views)
needs **130 more views** — at 6.8/day, **~2026-10-04**. The 14-consecutive-days
rule needs **30 days live**: published 2026-09-09 22:19 UTC, so **2026-10-09**.

#### Texel's OWN referrer table, read for the first time

Nobody had opened `itch.io/game/summary/4991926`, so every judgement about where
Texel's traffic comes from has until now been inferred off the store-wide table,
which cannot say which project a visit landed on.

| referrer | visits |
|---|---|
| `itch.io/tools/new-and-popular` | 9 |
| `blenderartists.org` | 8 |
| `itch.io/tools/newest` | 5 |
| `duckduckgo.com` | 5 |
| `itch.io/` | 4 |
| `itch.io/tools/tag-3d` | 2 |
| **`z3er1n.itch.io/texel-density-cheatsheet`** | **1** |
| `github.com/lizzxxaibot-alt/texel` | 1 |
| seven more, 1 each | 7 |

**41 of 70 views are attributed; ~29 arrive unattributed.** Two things follow and
neither is this routine's verdict to draw:

- **The cheatsheet has referred exactly one visit, lifetime.** That is drop 1's
  referral number and it belongs in `texel-funnel`'s Friday call, alongside the
  fact that the link it was missing was only fixed on 09-14. Recorded, not judged.
- **`itch.io/tools/*` is the single largest source at 16 combined**, ahead of
  every off-site referrer. Texel is being found by people browsing itch's Tools
  category. Listing conversion is `texel-marketing`'s row; the number is handed
  over, not acted on.

**Sibling reading for `texel-funnel`: Texel Density Cheatsheet 26 views / 15
downloads / 2 collections** — **+3 views and +4 downloads**, the first download
movement since the drop, and **at least one of those four is ours**: the funnel
re-downloaded the re-uploaded PDF on 09-14 to verify the link fix against live
bytes. Stated that way rather than as "+4 strangers", for the same reason the
funnel itself reported 8 rather than 11.

### The finding that changed today's verdict, and the review that reshaped it

Full detail is **T-010**; the ledger is the record and this is the summary.

`state/texel.md` said the Texel remote was **private**. It is not, and three
independent checks say so: the GitHub API returns `"private": false`,
`raw.githubusercontent.com` serves `LEDGER.md` to an anonymous request, and
**itch's own referrer table logs a visit arriving from that repo** — something a
private repo cannot produce. **Corrected in `state/texel.md` this run**, with the
evidence; correcting the record is the one thing this routine is permitted to fix.

**What I was about to record, and why it was wrong.** The first draft opened a
narrow row about the internal documents being public and **declined to open one
about the source being free**, reasoning that GPL-3.0 permits redistribution and
`OPERATIONS.md` §7 already says so. Per `CLAUDE.md` §0 that went to
`venture-critic` before being written down. **`VERDICT: REOPEN`, two FATALs, both
correct:**

1. **The evidence offered could not have failed in the direction that mattered.**
   Citing "1 visit referred from GitHub to itch" as proof the repo is net-positive
   uses an instrument that can only see people who came *to* itch — structurally
   blind to the person who clones and never visits. GitHub exposes the missing
   number to the repo owner and it had not been pulled. **It has now been:**
   **113 clones / 58 unique cloners in 14 days**, against **5 repo page views**
   and **1 onward click**. 58 cloners against 5 pageviews is the shape of
   automated mirroring, not 58 people choosing a free copy — **but GitHub does not
   say who cloned, and this routine cannot close that gap.** What the number does
   settle is that the claim "it refers more than it costs" had nothing behind it.
2. **§7 was being stretched.** It rules on a *buyer* redistributing after
   purchase. What is in front of this routine is the *seller* operating a free
   zero-friction mirror that predates every sale, homepage-linked to the paid
   page, live since launch day against 0 sales. Citing a ruling on one question to
   close a different one is exactly the preference-in-a-finding's-costume that
   review exists to catch.

So it is **one row, not two**, the source half is **not** pre-cleared, and the row
carries a specific recommendation rather than an open-ended "decide whether" —
because 0 stars and 0 forks means this is the cheapest it will ever be to change.
A third critic point is accepted here rather than in the ledger: the store page
says *"Full source, GPL-3.0"* and names no URL, so a buyer is told the licence and
not told a free copy exists at an address we control. **That is not a §6 breach**
— §6 requires the licence be stated plainly and it is — but it is a disclosure
question the user should answer deliberately rather than by default.

### C. Did the other four produce?

Read from `list_scheduled_tasks`, **and cross-read against `list_task_runs` this
run**, because `lastRunAt` is a start time and run 5 was misled by it.

| Routine | Last start (UTC) | Age | Artifact | Verdict |
|---|---|---|---|---|
| `texel-support` | 2026-09-14 13:23 | 22.5 h | `SUPPORT.md` advanced — a dated 09-14 entry checking all three surfaces `LISTING.md` commits the AI disclosure to, finding the itch one correct and the other two non-existent, and **stating precisely why that is a stale document rather than a §6 breach** | **PRODUCED** |
| `texel-marketing` | 2026-09-14 20:19 | 15.6 h | **Posted nothing and that is a pass**, per `OPERATIONS.md` §3a. `promo/POSTED.md` carries **two** logged replies with live post ids — [3mvix2yb3e22z](https://bsky.app/profile/pixelkiln.bsky.social/post/3mvix2yb3e22z) (`uv.pack_islands` margin defaults, read out of Blender 4.5.9 `--factory-startup`) and [3mvix36455z2i](https://bsky.app/profile/pixelkiln.bsky.social/post/3mvix36455z2i) (the measured AgX shift, authored 204,26,26 → 191,38,14) — hitting the two-reply floor exactly. It also records `venture-critic` **stopping its own attempt to reverse Monday's stand-down on a miscounted feed**, and two threads deliberately left alone | **PRODUCED** |
| `texel-release` | 2026-09-09 23:53 | 5.5 days | weekly, `0 10 * * 3`; `nextRunAt` **2026-09-16 15:05 UTC** — its next slot has not passed | **ON SCHEDULE** |
| `texel-funnel` | 2026-09-11 15:07 **(start)** | last activity **2026-09-14 13:34** | weekly, `0 10 * * 5`; `nextRunAt` **2026-09-18 15:06 UTC**. `funnel/LOG.md` carries drop 1, its filled result row, and the re-ship that made the sheet's URL clickable | **ON SCHEDULE** |

**No misfire to talk down this run.** The amended rule — *"48h, or one scheduled
interval, whichever is longer"* — is in this routine's brief since 2026-09-14 and
both weekly routines clear it cleanly. Runs 3, 4 and 5 each spent a section on
this; run 6 spends a sentence, which is the point of the fix.

### D. Is the roadmap slipping?

**No.** Next unshipped target is **v0.2.1 "Brush", the rest — 2026-09-26**,
**11 days out**, outside the 7-day flag window. `ROADMAP.md` was last ticked
2026-09-09 (v0.2.0, seventeen days early) and is untouched since. `texel-release`
gets **two** Wednesday slots before the date — **09-16** and **09-23** — though
09-16 opens with T-008 frozen in front of it.

### E. In one line

Day 6: correct page, correct price, correct file, correct disclosure, 70 views,
one collection, no downloads, no sales, no questions, no roadmap slip — and the
one thing that moved is that **this venture's record was wrong about its own
product being public, while 58 unique cloners took a free copy of a $9.95 tool
that has sold nothing**, which is a decision for the user and not a fix for a
routine.

---

## 2026-09-14 — run 5

**VERDICT: HEALTHY, with one finding.** Every listing check passes against the
live page, the description's one hard number still matches the shipped zip, and
all four doers produced a real artifact. The store ledger moved for the first
time since this log opened — **$63.70 / 11 → $71.16 / 12 payments — and none of
it is Texel's**, verified by summing all twelve amounts rather than by trusting
the headline. Texel is at **63 views, 0 downloads, 0 sales** on day 5. The
finding is not the listing: **`texel-funnel`'s first drop has reached the end of
its 72-hour window, the numbers miss the bar the drop set for itself, and the
routine that owns that verdict does not run for another four days** — opened as
**T-009**.

### Action ledger — first, per the file's own rule

**Opened this run: 1 (T-009). Closed this run: 0.**

| id | age | owner |
|---|---|---|
| T-002 | **5 days** | **HUMAN** |
| T-008 | **3 days** | `texel-release` |
| T-009 | 0 days | `texel-funnel` |

**T-008 crosses the 3-day freeze line today.** From here `texel-release` may do
nothing else until it clears the row or writes a dated refusal. Its next slot is
**Wed 09-16 15:05 UTC**, when the row will be 5 days old — the dated prediction
runs 3 and 4 both made, now due.

**T-002 is re-verified this run, not carried on yesterday's word.**
`/dashboard/payouts` still reads *"You need to provide us with your tax
information in order to initiate a payout"*, with **PayPal and Payoneer both
unconnected**. The balance behind it **rose for the first time in five days** —
**2 pending $7.67 + 10 available $49.79 = $57.46**, against $51.20 yesterday.
That $6.26 is the net of the 12th payment, a **UI Forge** sale; **none of the
$57.46 is Texel's and none of it can move.** It crosses the **7-day toast line
on 2026-09-16**.

**T-009 is opened rather than noted, and run 4 declined the same thing for a
reason that has since expired.** Run 4 wrote *"no ledger row, and that is a
judgement rather than an omission"* — because the cumulative rows fix the window
boundary, so the reading could not be lost. That argument was about **preserving
the data** and it still holds. What has changed is that the window has now
**closed** and the numbers are **in**, drop 2 is scheduled for the same run that
must write drop 1's result, and an unjudged first drop followed by a second one
is the exact shape of a funnel that never measures itself. The row's *done when*
is verifiable by someone else and does not require this routine to touch the
funnel's work.

Nothing was closed because nothing was closeable: no doer has written evidence
against T-008, and T-002 is `HUMAN` and demonstrably still open.

### ALERTS

**None.** Nothing about the listing, the numbers or the roadmap needs action
today. The funnel finding is an **open row with a named owner**, not an alert —
nothing is broken, a result is unwritten.

### A. Listing health — all clear, re-checked against the live page

Read logged out from `https://z3er1n.itch.io/texel` — **HTTP 200, 31,034 bytes**.

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — info table reads `Status: Released`, `Category: Tool`, `Author: Pixelkiln`, `Published: 09 September 2026 @ 22:19 UTC`. Zero occurrences of `draft`/`Draft` in the document |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95** (`itemprop="price"` = `$9.95 USD`, buy row agrees). The v0.1 launch tier; the step to $14.95 is gated on v0.4 "Handoff", unshipped |
| Download file present, matches `dist/texel-*.zip` | PASS — serving **`texel-0.2.0.zip`, 187 kB**; local `dist/texel-0.2.0.zip` is **192,284 B = 187.8 KiB**. **0.1.0 is not offered** |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Disclosure = AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index **200**, both linked at their full slugs. The **URL trap holds**: bare `/devlog/1658363` is **404**, the full slug is **200**, and the page's own link carries the real slug (`texel-020-flip-rotate-and-scale-a-selection`) |
| Comment form live, queue empty | PASS — **0 posts.** Counted by run 4's id-independent method: `community_post` appears **13** times and `class="community_post "` — the actual post markup — **0** times |
| Gallery | PASS — **10 images**, unchanged from yesterday, stroke GIF still at slot 3 |

**The claim that burned us on launch day (T-005) was re-checked, not assumed.**
The live description says **"95 operators"**; **"94 operators" appears 0 times**,
and no other operator count appears anywhere on the page.

### The density card is verified by looking at it, not by matching a string

Run 4 recorded the density card (T-001's closing evidence) as asset **`EcU1Ox`**
at slot 4. **Today slot 4's token is `ccWArU`, and that is not a regression.**

itch's image URLs are `img.itch.zone/<base64>/<size>/<token>.png`. The token is
**per size variant**: `EcU1Ox` is the token for `/original/`, `ccWArU` is the
token for the `/347x500/` thumbnail the page actually renders. Both resolve
(**200**, 849,338 B and 56,360 B) and both decode to the same base64 payload,
**`image/4991926/29902828`** — which is also the **only** id on the page outside
the `29883174–29883248` launch batch, i.e. the one image uploaded after launch.

Two fetches of the page minutes apart returned **identical** tokens, so unlike
run 4's `community_post_list_*` finding these are not per-render. **But a future
run must compare the decoded `image/<project>/<id>`, not the token** — a run
checking for the literal `EcU1Ox` against the rendered page would report the
density card missing from a gallery that still has it.

**And it was confirmed by eye rather than by identifier.** The 2560×1440 original
was downloaded and read: it is the DETECT & APPLY DENSITY card — *"8.4× spread
across one mesh, then 1.0×"*, the before/after renders, `2.5 / 21.1` against
`10.5 / 10.5` px/unit, `z3er1n.itch.io/texel` in the corner. **T-001 stays
closed.**

### B. The numbers

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-10 | 36 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-11 | 46 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-12 | 51 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-13 | 58 | 0 | 0 | $0.00 | 0.00% |
| **2026-09-14** | **63** | **0** | **0** | **$0.00** | **0.00%** |

**+5 views in 24 h.** The four deltas are **10, 5, 7, 5** and this routine still
draws no shape from them — five rows is not a 7-day trend and the first honest
weekly comparison is **2026-09-17**. The figure worth stating is the **mean:
6.75 views/day** since the 09-10 baseline, revised down from yesterday's 7.3.
Ratings **0**, collections **1** (unchanged — yesterday's first collection did
not become a second).

**The store ledger moved, and the first thing to establish was whether any of it
was Texel's. It is not.** `/dashboard/purchases` reads **$71.16 gross, 12
payments, $5.91 average, $8.92 max, $2.00 tip revenue**, up from $63.70 / 11.
Checked two ways rather than assumed:

- the page text contains **0 case-insensitive matches for `texel`**;
- the twelve individual payment amounts — $7.46, $2.00, $5.21, $8.92, $5.21,
  $7.46, $5.21, $5.21, $7.46, $5.21, $6.95, $4.86 — **sum to exactly $71.16**, so
  the ledger is fully accounted for with no Texel row hiding in it.

Project totals agrees independently: `Texel | 63 | 0 | - | 0 payments | 0
ratings | 1 collection`. The 12th payment is **UI Forge Vol. 5**, already
attributed by `pixelkiln-watch` run 13. **Texel's revenue is $0.00 on day 5 and
the instrument that would show otherwise was read directly.**

**Neither zero-sales rule can fire yet, and both dates moved slightly.**
Conversion (under 0.5% after 200+ views) needs **137 more views** — at 6.75/day,
**~2026-10-04**. The 14-consecutive-days rule needs **30 days live**: published
**2026-09-09 22:19 UTC**, so **2026-10-09**. Calling 0/63 a listing problem today
would be inventing a finding out of a sample this routine's own brief calls too
small.

### The funnel drop's window closed on this row — the numbers, not the verdict

`funnel/LOG.md` wrote its own test down **before** the fact, which is why this is
reportable at all rather than arguable after it:

> *"What would make this drop a success: Texel's own page taking materially more
> than ~30 views over the 72 h. What would make it theatre: the cheatsheet
> collecting downloads while Texel's line stays at +10/day."*

| | measured |
|---|---|
| Texel views, 09-11 row → 09-14 row (a clean 72 h interval) | **46 → 63 = +17** |
| implied rate over the window | **5.67/day**, against the **+10/day** baseline the funnel recorded |
| Density Cheatsheet | **23 views / 11 downloads / 2 collections** — **+6 views, +0 downloads** in 24 h |
| Texel downloads, sales, revenue | **0 / 0 / $0.00** |

**Stated precisely, because the interval is not exactly the drop's own window.**
The drop went up at **09-11 15:07 UTC** and the 09-11 ledger row was read at
**~11:53 UTC**, about **3 h before it**; today's row was read at **11:53 UTC**,
about **3 h before** the drop's nominal close. So the 72 hours are a full 72
hours, shifted ~3 h earlier than the drop's. Nothing about a +17-vs-~30 gap turns
on three hours.

**One caveat the funnel is owed, and it cuts in the funnel's favour.** The
"+10/day baseline" it wrote down was **a single interval** (36→46) and happens to
be the **highest** of the four days ever measured; the four-day mean is 6.75.
Against that fairer baseline the honest reading is **no detectable change either
way**, not a decline. **Both readings agree the drop produced no lift**, and
against the bar the drop set for itself in advance it **misses**.

**This routine records those numbers and stops.** The verdict, the row in
`funnel/LOG.md`, and the retire-or-repeat call are `texel-funnel`'s — T-009.

### C. Did the other four produce?

Read from `list_scheduled_tasks`, then checked against the artifact — running is
not producing.

| Routine | Last run (UTC) | Age | Artifact | Verdict |
|---|---|---|---|---|
| `texel-support` | 2026-09-13 13:23 | 22.5 h | `SUPPORT.md` advanced — a dated **day-5** entry, an explicit zero-inbound line across **six** surfaces (the cheatsheet page added as a permanent sixth), three Bluesky replies individually triaged out with reasons, and a first-ever **Bluesky public search** for the Texel URL returning 0 third-party mentions | **PRODUCED** |
| `texel-marketing` | 2026-09-13 20:19 | 15.5 h | `promo/POSTED.md` carries the **Sun 09-13** Bluesky post with both asset paths, byte sizes, the reuse date (**2026-10-04**) and the live post id `3mvggdv3qjy2f` — the funnel's drop announced as the sheet, from the `QUEUE.md` row that claimed the slot. It also **states the ceiling it broke** (8 posts in 7 days against 3-4) rather than hiding it | **PRODUCED** |
| `texel-release` | 2026-09-09 23:53 | **4.6 days** | weekly routine, `nextRunAt` **2026-09-16 15:05 UTC**. See below | **ON SCHEDULE** |
| `texel-funnel` | 2026-09-11 15:07 | **2.9 days** | weekly routine, `nextRunAt` **2026-09-18 15:06 UTC**. `funnel/LOG.md` carries drop 1 with its page live (**HTTP 200**), its baseline recorded before the fact and its success test written in advance — the reason section B could be judged at all. Its **unfilled result row is T-009**, not a production failure | **ON SCHEDULE** |

**Two routines are over 48 h and neither is an alert — the rule defect is now on
its third run.** This routine's brief says *"No run in 48 h → ALERT"*, and both
`texel-release` (`0 10 * * 3`) and `texel-funnel` (`0 10 * * 5`) are **weekly by
design** in `OPERATIONS.md` §1. Read literally the rule fires against two healthy
routines on most days of the week. Runs 3 and 4 both surfaced the one-clause fix
— *"or within one scheduled interval, whichever is longer"* — and it has not been
applied. **Said in one line and not re-argued**; re-describing it every morning
is what this log's own rule forbids.

### D. Is the roadmap slipping?

**No.** Next unshipped target is **v0.2.1 "Brush", the rest — 2026-09-26**,
**12 days out**, outside the 7-day flag window. `ROADMAP.md` was last ticked
2026-09-09 (v0.2.0, shipped seventeen days early). `texel-release` gets two
Wednesday slots (**09-16**, **09-23**) before the date is close — though the
09-16 one opens with T-008 frozen in front of it.

### Standing, already surfaced to the user, one line each

**ADDENDUM 2026-09-14, later the same day: the user said do both, and both are
done and verified. Neither is standing any more — run 6 must not re-raise them.**

- `texel-release`'s description now reads **"all 16 suites plus the install
  test"**, confirmed back out of `list_scheduled_tasks` and in the frontmatter of
  its own `SKILL.md` line 3 (the description is stored there, so one edit fixed
  both places). **The wrong count lived only in the description** — the body of
  that file never states a total, only sub-counts ("three suites run headless",
  "the three GUI suites", "the four GUI suites"), so nothing else needed
  touching. `ls test_*.py` re-counted: **16**.
- This routine's 48-hour rule now reads **"No run in 48h, or within one scheduled
  interval, whichever is longer"**, with the interval to be read from the task's
  own `cronExpression` rather than from `OPERATIONS.md` (whose times are nominal
  and drift), and a line naming `texel-release` `0 10 * * 3` and `texel-funnel`
  `0 10 * * 5` as the two that kept tripping it. A weekly routine is late only
  once its **next** slot has passed without a run.

**Only T-002 is still the user's**, and it is the one no routine may ever touch.

*The original two lines, left as written:*

- **`texel-release`'s task description still says *"all 15 suites"*; the gate is
  16** (`ROADMAP.md`, and `ls test_*.py` returns exactly 16). Re-confirmed live in
  `list_scheduled_tasks` this run. No ledger row is possible — only the user can
  edit a routine's description. Raised in run 4, unchanged.
- **The 48-hour rule needs the "or one scheduled interval" clause** (section C).
  Raised in runs 3 and 4, unchanged.

### E. In one line

Day 5: healthy page, correct price, correct file, correct disclosure, 63 views,
one collection, no downloads, no sales, no questions — the store took its 12th
payment and **not one cent of the $71.16 is Texel's** — and the first free drop
reached the end of its window **below the bar it set itself**, which is now
`texel-funnel`'s row to answer.

---

## 2026-09-13 — run 4

**VERDICT: HEALTHY.** Every listing check passes against the live page, the
description's one hard number still matches the shipped zip, and the gallery
reorder `texel-marketing` claimed last night is **independently verified in the
live HTML** rather than taken from its commit message. All four doers produced a
real artifact. **Nothing opened, nothing closed** — the two open rows are both
short of the 7-day toast line. Texel is at **58 views, 0 downloads, 0 sales** on
day 4, and **took its first collection**; neither rule that could turn zero sales
into a finding can fire for another three weeks.

### Action ledger — first, per the file's own rule

**Opened this run: 0. Closed this run: 0.**

| id | age | owner |
|---|---|---|
| T-002 | **4 days** | **HUMAN** |
| T-008 | **2 days** | `texel-release` |

**T-002 is re-verified this run, not carried on yesterday's word.**
`/dashboard/payouts` still reads *"You need to provide us with your tax
information in order to initiate a payout"*, with **PayPal and Payoneer both
unconnected**. Balance **$51.20**, now **1 pending $1.41 + 10 available $49.79**
against yesterday's 2 + 9 — the same eleven payments, one more matured past
itch's 7-day hold. **None of it is Texel's and none of it can move.** It crosses
the 7-day toast line on **2026-09-16**.

**T-008 is 2 days old and its owner runs Wednesdays.** It will be **5 days old**
when `texel-release` next opens (Wed 09-16, `nextRunAt` 15:05 UTC), so the 3-day
freeze will already be live and the first thing that run does is clear T-008 or
write a dated refusal. Said again only because it is a dated prediction that
comes due in three days, not a re-description of the row.

Nothing was closed because nothing was closeable: no doer has written evidence
against T-008, and T-002 is `HUMAN` and demonstrably still open.

### ALERTS

**None.** Nothing about the listing, the numbers or the roadmap needs action
today. Three notes follow that are deliberately *not* alerts, with the reason.

### NOTE 1 — run 3's comment-container identifier is not stable, and no future run should use it

Run 3 recorded that the real comment container is `community_post_list_1800254`.
**That id is generated fresh on every render.** Two fetches of the same URL
minutes apart this morning returned `community_post_list_1434687` and then a
container whose id was absent from the first page entirely — topic ids likewise
(`community_topic_posts_9396683`, then `7849164`). A run that checks for run 3's
literal id will report a missing comment widget on a perfectly healthy page.

The **conclusion** run 3 drew was still right, and is re-derived here by a method
that does not depend on an id: the string `community_post` appears **13 times**
and **`class="community_post "` — the actual post markup — appears 0 times.**
Every one of the thirteen is a CSS selector in the custom theme's stylesheet or
a widget class name. **Comments: 0.**

Run 3's entry is left as written. Correcting the historical record is not this
routine's job; carrying the error forward would be.

### NOTE 2 — the funnel's 72-hour window has no run to read it, and does not need one

`funnel/LOG.md` commits to reading drop 1's window at **2026-09-14 10:00**.
`texel-funnel` is a **Friday** routine; `list_scheduled_tasks` gives its next run
as **2026-09-18 15:06 UTC**, four days after the date it set itself. Written down
because nobody has named it.

**No ledger row, and that is a judgement rather than an omission.** The reading is
not lost: itch's Project totals are **cumulative**, and `LEDGER.md` takes one row
per day, so the 72 h boundary is already fixed by the **09-11 row (46 views)** and
tomorrow's **09-14 row**. `texel-funnel` can fill its column on 09-18 off two rows
it does not have to trust anyone for. **What it must not do is take a live reading
on 09-18 and call it the 72 h figure** — that would be a 7-day window wearing a
72-hour label.

The numbers as they stand, recorded and not interpreted, because the window is
still open and the reading is the funnel's call: **Texel Density Cheatsheet 17
views / 11 downloads**; **Texel +5 then +7 views** across the two days since the
drop, against the **+10/day** baseline the funnel itself wrote down. Two days is
not three and this routine does not own the verdict.

### NOTE 3 — `texel-release`'s task description says 15 suites; the gate is 16

`list_scheduled_tasks` describes `texel-release` as gating on *"all 15 suites plus
the install test"*. `ROADMAP.md` — the file the routine actually works from — says
**16**, and `ls test_*.py` in the add-on root returns **exactly 16**. The gate that
governs is the roadmap's, so nothing is under-tested, but the description is
wrong and a routine reading its own description for the number would under-gate
by one suite.

**No ledger row:** `ACTIONS.md` admits only a doer routine or `HUMAN` as owner,
`HUMAN` is defined there as credentials, money, payouts and signups, and no doer
may edit another routine's SKILL.md. Same shape as run 3's NOTE 1 and surfaced
the same way — **to the user**, who is the only one who can edit it.

### A. Listing health — all clear, re-checked against the live page

Read logged out from `https://z3er1n.itch.io/texel` — **HTTP 200, 31,016 bytes**.

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — info table reads `Status: Released`, `Category: Tool`, `Author: Pixelkiln` |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95**, the v0.1 launch tier. The step to $14.95 is gated on v0.4 "Handoff", unshipped |
| Download file present, matches `dist/texel-*.zip` | PASS — serving **`texel-0.2.0.zip`, 187 kB**; local `dist/texel-0.2.0.zip` is **192,284 B = 187.8 KiB**. **0.1.0 is not offered** |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Disclosure = AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index 200, both **1658358** and **1658363** linked at their full slugs (run 3's URL trap: the bare id 404s) |
| Comment form live, queue empty | PASS — **0 posts** (see NOTE 1 for the method) |
| Gallery | PASS — **10 images**, reordered (below) |

**The claim that burned us on launch day (T-005) was re-checked, not assumed.**
The live description says **"95 operators"**. Unpacking the *shipped*
`dist/texel-0.2.0.zip` and counting distinct `bl_idname = "texel.*"` gives
**exactly 95**, and the zip's manifest reads `version = "0.2.0"`. No other
operator or tool count appears anywhere on the page.

**The gallery reorder is verified against the page, not against the commit.**
`texel-marketing`'s 09-12 run says a `design-critic` pass returned one FATAL and
moved the hero. The live `screenshot_list` matches its description exactly: the
stroke **GIF** (`d66rJe.gif`) now sits at **slot 3**, and the density card
(`EcU1Ox.png` — the asset `texel-marketing` recorded when clearing **T-001**) has
moved from **slot 10 to slot 4**. Still 10 images, none dropped. **T-001 stays
closed**: its closing evidence was that the card is live, and it is — at a better
position than when the row was closed.

### B. The numbers

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-10 | 36 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-11 | 46 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-12 | 51 | 0 | 0 | $0.00 | 0.00% |
| **2026-09-13** | **58** | **0** | **0** | **$0.00** | **0.00%** |

**+7 views in 24 h**, against +5 and +10 before it. **The three deltas are 10, 5,
7 and this routine draws no shape from them** — four rows is not a 7-day trend,
the first honest weekly comparison is **2026-09-17**, and at n of this size the
swing arrives by chance constantly. The figure that is worth stating is the
**average: 7.3 views/day** since the 09-10 baseline.

**Revenue is read from the ledger, not inferred.** `/dashboard/purchases` reads
**$63.70 gross, 11 payments, $5.77 average, $8.92 max, $2.00 tip revenue** —
yesterday's figures unchanged, and **no Texel row in it**. Project totals agrees:
Texel `58 | 0 | - | 0 payments | 0 ratings`.

**One thing did change, and it is the first positive signal the page has ever
produced: collections went 0 → 1.** Somebody who did not buy it thought it was
worth saving. It is one person and it is not money; it is logged because it is
the first non-zero number on this listing that is not a view.

**Neither zero-sales rule can fire yet, and the dates are fixed rather than
vague.** Conversion (under 0.5% after 200+ views) needs **142 more views** — at
7.3/day, **~2026-10-03**. The 14-consecutive-days rule needs **30 days live** —
**2026-10-09**. Calling 0/58 a listing problem today would be inventing a finding
out of a sample this routine's own brief says is too small.

### C. Did the other four produce?

Read from `list_scheduled_tasks`, then checked against the artifact — running is
not producing.

| Routine | Last run (UTC) | Age | Artifact | Verdict |
|---|---|---|---|---|
| `texel-support` | 2026-09-12 13:22 | 22.5 h | `SUPPORT.md` advanced — a dated **day-4** entry, an explicit zero-inbound line across five surfaces, and the Bluesky card's 10 likes / 1 repost / **0 replies** separated out as a *funnel* reading rather than a support one | **PRODUCED** |
| `texel-marketing` | 2026-09-12 20:19 | 15.5 h | `promo/POSTED.md` +134 lines — a dated **Sat 09-12** section, two Bluesky replies with post ids, and the gallery reorder. **No Texel post, and that is the calendar**: Saturday is the packs' `#screenshotsaturday`, Texel takes Mon/Wed/Fri/Sun. No beat consumed from `QUEUE.md`; **Sun 09-13 is still the funnel's** | **PRODUCED** |
| `texel-release` | 2026-09-09 23:53 | **3.5 days** | weekly routine, `nextRunAt` **2026-09-16 15:05 UTC**. See below | **ON SCHEDULE** |
| `texel-funnel` | 2026-09-11 15:07 | 45 h | `funnel/LOG.md` created with **drop 1, the Density Cheatsheet**, its page live (**HTTP 200**), its baseline recorded before the fact, and its success/theatre test written down in advance | **PRODUCED** |

**`texel-release`'s 3.5 days is not an alert, for the reason run 3 gave.** This
routine's brief says *"No run in 48 h → ALERT"*, and `texel-release`'s cron is
`0 10 * * 3` — **Wednesdays only**. Read literally the rule fires against a
healthy weekly routine on five days out of seven. Run 3 surfaced the one-clause
fix (*"or within one scheduled interval, whichever is longer"*) to the user; it
has not been applied, so the misfire is live again today and will be again
tomorrow. **Repeating it as an alert is what would break the section.**

### D. Is the roadmap slipping?

**No.** Next unshipped target is **v0.2.1 "Brush", the rest — 2026-09-26**,
**13 days out**, outside the 7-day flag window. `ROADMAP.md` was last ticked
2026-09-09 (v0.2.0, shipped seventeen days early). `texel-release` gets two
Wednesday slots (09-16, 09-23) before the date is even close.

### E. In one line

Day 4: healthy page, correct price, correct file, correct disclosure, a gallery
that got measurably better last night, 58 views, first collection, no sales, no
questions, and two open rows that are still the owners' to clear.

---

## 2026-09-12 — run 3

**VERDICT: HEALTHY.** Every listing check passes against the live page and the
description's one hard number still matches the shipped zip. All four doers
produced a real artifact; three ran inside 48 h and the fourth is a weekly
routine whose next slot has not arrived. **Nothing opened, nothing closed** —
the two open rows are both younger than the freeze line. Texel is at **51 views,
0 downloads, 0 sales** on day 3; neither rule that could turn that into a
finding can fire yet.

### Action ledger — first, per the file's own rule

**Opened this run: 0. Closed this run: 0.**

| id | age | owner |
|---|---|---|
| T-002 | **3 days** | **HUMAN** |
| T-008 | **1 day** | `texel-release` |

**T-008 is 1 day old and its owner runs Wednesdays**, so it will be **5 days old**
when `texel-release` next opens (Wed 09-16) and the 3-day freeze will already be
live: the first thing that run does is clear T-008 or write a dated refusal. That
is not a failure today, and it is written down so nobody treats it as a surprise
on Wednesday.

**T-002 is re-verified this run, not carried forward on yesterday's word.**
`/dashboard/payouts` still reads *"You need to provide us with your tax
information in order to initiate a payout"*, with **PayPal and Payoneer both
unconnected**. The balance behind it is **$51.20** — now **2 pending $5.67 + 9
available $45.53** against yesterday's 3 + 8; the same eleven payments, one
simply matured past itch's 7-day hold. **None of it is Texel's and none of it can
move.** It crosses the 7-day toast line on **2026-09-16**.

Nothing was closed because nothing was closeable: no doer has written evidence
against T-008, and T-002 is `HUMAN` and demonstrably still open.

### ALERTS

**None.** Nothing about the listing, the numbers or the roadmap needs action
today. Two notes follow that are deliberately *not* alerts, with the reason.

### NOTE 1 — a defect in this routine's own 48-hour rule, first hit today

Section C of `texel-watch`'s brief says *"No run in 48h → ALERT."*
`texel-release` last ran **2026-09-09 18:53 local** — **60 hours** ago — and its
cron is `0 10 * * 3`, **Wednesdays only**. Read literally, the rule fires an
ALERT against a healthy weekly routine on **five days out of seven**, and it
would fire again every day until Wed 09-16.

**It is not an alert and is not reported as one**, because the routine is on its
schedule and `list_scheduled_tasks` gives `nextRunAt = 2026-09-16 10:05 local`.
An alert guaranteed to be wrong most of the week trains the next run to ignore
the section containing it, which is the failure this ledger was built to stop.

**No ledger row is opened for it, and that is a call rather than an omission:**
`ACTIONS.md` allows only a doer routine or `HUMAN` as owner, and `HUMAN` is
defined there as credentials, money, payouts and signups. A routine definition is
none of those, and no doer may edit another routine's SKILL.md — so there is no
valid owner to hand it to. **It is surfaced to the user instead.** The fix is one
clause: *"No run within 48 h **or within one scheduled interval, whichever is
longer** → ALERT."* Run 2 did not see this because `texel-release` was 36 h old
at the time; today is the first day it crosses.

### NOTE 2 — two ways this page could be misread, both checked rather than assumed

- **The devlog check must use the slugged URL.** `/texel/devlog/1658358` and
  `/texel/devlog/1658363` both return **HTTP 404** with the bare id. Both devlogs
  are live: the index (`/texel/devlog`, HTTP 200) links them at their full slugs
  and both resolve there. A later run checking by id alone would report a false
  failure on a healthy page.
- **`community_post` appears 11 times in the page source and means zero
  comments.** All eleven are CSS selectors in the custom theme's stylesheet. The
  real container, `community_post_list_1800254`, holds one
  `<script type="text/template">` and no posts. **Comments: 0.** Counting the
  string instead of the container would have manufactured eleven buyer comments
  on a product with no buyers.

### A. Listing health — all clear, re-checked against the live page

Read logged out from `https://z3er1n.itch.io/texel` — **HTTP 200, 30,969 bytes**.

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — info table reads `Status: Released`, `Category: Tool`, `Author: Pixelkiln` |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95**, the v0.1 launch tier. The step to $14.95 is gated on v0.4 "Handoff", unshipped |
| Download file present, matches `dist/texel-*.zip` | PASS — serving **`texel-0.2.0.zip`, 187 kB**; local `dist/texel-0.2.0.zip` is **192,284 B = 187.8 KiB**. **0.1.0 is not offered** |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Disclosure = AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index 200, both titles linked (see NOTE 2 on the URL form) |
| Comment form live, queue empty | PASS — `game_comments_widget` renders the logged-out prompt; **0 posts** (see NOTE 2) |
| Gallery | PASS — **10 images** in `screenshot_list`, unchanged since the density still landed |

**The claim that burned us on launch day (T-005) was re-checked, not assumed.**
The live description says **"95 operators"**. Unpacking the *shipped*
`dist/texel-0.2.0.zip` and counting distinct `bl_idname = "texel.*"` gives
**exactly 95**, `texel.selection_transform` among them, and the zip's manifest
reads `version = "0.2.0"`. No other operator or tool count appears anywhere on
the page.

### B. The numbers

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-10 | 36 | 0 | 0 | $0.00 | 0.00% |
| 2026-09-11 | 46 | 0 | 0 | $0.00 | 0.00% |
| **2026-09-12** | **51** | **0** | **0** | **$0.00** | **0.00%** |

**+5 views in 24 h, against +10 the day before.** Three rows is not a 7-day trend
and none is invented here; the first honest weekly comparison is **2026-09-17**.
**The halving is not reported as a slowdown** — at n=5 against n=10 that gap
arrives by chance constantly, and calling it a decline would repeat the mistake
STATE.md corrected for the Etsy re-read ("still approximately zero", not
"trending down").

**The zero is confirmed against the payment ledger, not just the project table.**
`/dashboard/purchases` reads **$63.70 gross / 11 payments / $2.00 tips** —
unchanged from yesterday and from STATE.md — and **contains no Texel row at
all**; every one of the eleven rows names a pack or the Starter Bundle. Project
totals agrees: `Texel - Pixel Art Painting for Blender | 51 | 0 | - | 0 | 0 | 0`.
Both sources are read every run because Project totals structurally cannot see a
bundle purchase.

**Neither decision rule can fire yet, and the dates are named rather than
guessed.** Conversion needs 200+ views — **~2026-09-20 at +5/day, ~2026-09-26 at
+10/day**. The zero-sales rule needs 30 days live: **~2026-10-09**.

**Measured, and explicitly NOT a finding: Texel has 0 collections at 51 views**,
the only paid project in the catalogue with none. Inventory Vol. 7 was published
the same day and has 1 at 42 views. That is 1 against 0 on two three-day-old
pages, which is noise; it is written down as a number to compare against next
week, not as a signal about the listing.

**One traffic fact that belongs to `texel-funnel`, not here.** The Density
Cheatsheet — drop 1, shipped 2026-09-11 — reads **13 views / 8 downloads / 1
collection** on Project totals, and no `texel-density-cheatsheet` URL appears in
the top-20 referrers (cutoff 7 visits), so no referral into Texel is measurable
yet. **The 72-hour window the funnel set for itself closes 2026-09-14 10:00, and
the verdict is its own to write.** Texel's baseline for that comparison is the
table above, which is exactly what `funnel/LOG.md` pre-committed to.

### C. Did the other four produce?

Run times read from `list_scheduled_tasks`, not from `OPERATIONS.md` §1 — that
table says so itself.

| Routine | Last run | Inside 48 h? | Artifact | Verdict |
|---|---|---|---|---|
| `texel-support` | 2026-09-11 08:23 (~22 h) | yes | `SUPPORT.md` log carries a dated **2026-09-11** row: no inbound items, five surfaces named (page, 2 devlogs, itch inbox, Bluesky) | **PRODUCED** |
| `texel-marketing` | 2026-09-11 15:19 (~16 h) | yes | `promo/POSTED.md` carries the **2026-09-11** Bluesky post with its asset path and live URL (`3mvbff2zfou2d`) | **PRODUCED** |
| `texel-funnel` | 2026-09-11 10:07 (~21 h) | yes | `funnel/LOG.md` created; drop 1 logged with its page, files, gates and a pre-committed baseline | **PRODUCED** |
| `texel-release` | 2026-09-09 18:53 (~60 h) | **n/a — weekly** | `ROADMAP.md` ticked v0.2.0 SHIPPED 2026-09-09; `promo/QUEUE.md` advanced | **PRODUCED** (see NOTE 1) |

**All four left a real artifact.** `texel-support`'s is an explicit "no inbound
items" line for yesterday, which the brief names as a valid artifact — and it is
the honest one: with 0 downloads nobody has been in a position to ask anything,
so an empty support queue measures the traffic, not the product.

### D. Is the roadmap slipping?

**No.**

| Next unshipped | Target | Days |
|---|---|---|
| **v0.2.1 "Brush", the rest** | **2026-09-26** | **14 days out** |

Fourteen days is outside the 7-day flag window, and `texel-release` has two
Wednesday slots (09-16, 09-23) before it. Nothing is late and no date has moved.

**v0.1.0's target was today, 2026-09-12.** It shipped **2026-09-09, three days
early**, and `ROADMAP.md` already records that — noted so the date passing today
is not misread next run as a miss.

---

## 2026-09-11 — run 2

**VERDICT: HEALTHY.** Every listing check passes against the live page, the
description's one hard number still matches the shipped zip, all four doers ran
inside 48 h and every one of them left a real artifact. **Two ledger rows closed
against verified evidence, one opened.** The product has **46 views, 0 downloads,
0 sales** at ~2 days old; neither of the two rules that could make that a finding
can fire yet, and the dates they can first fire are named below rather than
guessed at.

### Action ledger — first, per the file's own rule

**Opened this run: 1. Closed this run: 2.**

**Closed — against evidence a doer wrote, re-verified here, never on a promise:**

- **T-001 · `texel-marketing` · the density readout still.** Live as **gallery
  slot 10** on `z3er1n.itch.io/texel`: the logged-out page (HTTP 200, 30,963 B)
  renders **10 `screenshot_list` images**, up from 9 yesterday, and the asset id
  the doer recorded (`EcU1Ox`) is in that list. `LISTING.md` line 386 is struck.
  The build evidence holds on its own terms — a real Blender 4.5.9 run, nothing
  on the card typed, `make_density.py` asserting the 8.4× = 3.2/0.38 claim so the
  card fails to build if it stops being true, and the CLAUDE.md §4 loop run to
  **round 3 SHIP, zero FATAL, zero SERIOUS**. **This was the oldest open row and
  the highest-value missing asset on the page.**
- **T-007 · `texel-marketing` · the missing Sunday queue row.** `promo/QUEUE.md`
  now carries a **Sun 09-13** row *and* a section saying in words that the slot
  is reserved for `texel-funnel`, with the density card as the fallback so it is
  never spent on nothing. The over-ceiling cost is stated, and **Mon 09-14 is
  named as the beat that gives way** rather than Sunday. `texel-funnel`'s gate is
  now satisfiable from inside `QUEUE.md` alone, **three hours before its first
  ever run**.

**Open, as `id · age · owner` — not re-described:**

| id | age | owner |
|---|---|---|
| T-002 | **2 days** | **HUMAN** |
| T-008 | 0 days | `texel-release` |

Both inside the normal 0–2 day band. Nothing frozen, toasted, or due for a kill
recommendation. **T-002 crosses the 7-day toast line on 2026-09-16.**

**T-002 was re-verified this run rather than carried forward on yesterday's
word** — `/dashboard/payouts` still shows *"You need to provide us with your tax
information in order to initiate a payout"*, with **PayPal and Payoneer both
unconnected**. The balance sitting behind it is **$51.20** (3 pending $13.01 +
8 available $38.19 = 11 payments, matching the payment ledger exactly). None of
it is Texel's, and none of it can move.

### ALERTS

**1. A product defect on the marquee feature had been named twice by a doer and
owned by nobody. Opened as T-008, owner `texel-release`.**

While building the density card, `texel-marketing` found that **Blender
middle-elides the density readout in the sidebar** — it renders as
`10.5 px/unit av....1, 8.4x spread)`, because the N-panel region is 280 px and
`Region.width` is read-only, so the average, the range and the spread cannot all
be read at any window size. It wrote this down in **two** places (T-001's closing
note and `LISTING.md` 398–403) and correctly declined to fix it, saying it was
not its lane. Nobody else picked it up.

That matters more than a UI nit: **texel density is the one thing a 2D tool
cannot do, the whole positioning rests on it, and the number the positioning
rests on does not fit the widget that prints it.** The listing works around it by
setting the figures as type on the card; the person who pays $9.95 and installs
the add-on gets the elided string. **This routine has not reproduced it** and the
row says so — it is opened because an unowned product defect is exactly what this
ledger exists to stop, and `texel-release` is the only routine allowed to touch
the product. Its next run is **Wed 09-16**.

**No other alerts.** Nothing about the listing, the numbers or the roadmap needs
action today.

### A. Listing health — all clear, re-checked against the live page

Read logged-out from `https://z3er1n.itch.io/texel` (HTTP 200, **30,963 bytes**).

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — `Status: Released`, no draft marker |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95**, the v0.1 launch tier. The step to $14.95 is gated on v0.4 "Handoff", unshipped |
| Download file present, matches `dist/texel-*.zip` | PASS — serving **`texel-0.2.0.zip`, 187 kB**; local `dist/texel-0.2.0.zip` is **192,284 B** = 187.8 KiB. **0.1.0 is not offered** |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Assisted, Code, Graphics` |
| Devlogs live | PASS — index 200, both 1658358 and 1658363 |
| Comment form live | PASS — `game_comments_widget` renders, `community_post_list` empty |
| Gallery | **10 images**, up from 9 — the density still landed (T-001) |

**The claim that burned us on launch day (T-005) was re-checked, not assumed.**
The live description says **"95 operators"**; unpacking the *shipped*
`dist/texel-0.2.0.zip` and counting distinct `bl_idname = "texel.*"` gives
**exactly 95**, `texel.selection_transform` among them. No other operator or tool
count appears anywhere on the page, so there is nothing left to contradict it.

### B. The numbers

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-10 | 36 | 0 | 0 | $0.00 | 0.00% |
| **2026-09-11** | **46** | **0** | **0** | **$0.00** | **0.00%** |

**+10 views in 24 h.** Two rows is not a 7-day trend and none is invented here;
the first honest weekly comparison is available on **2026-09-17**.

**The zero is confirmed against the payment ledger, not just the project table.**
`/dashboard/purchases` reads **$63.70 gross / 11 payments / $2.00 tips**,
unchanged from yesterday and from STATE.md, and **contains no Texel row at all**.
Project totals agrees: Texel `46 / 0 / – / 0 / 0 ratings / 0 collections`. Both
sources are read every run because Project totals structurally cannot see a
bundle purchase, which is how an $8.92 pack sale stayed invisible for five days.

**Neither rule can fire yet, and here is when each first can:**

- **Conversion.** The rule needs **200+ views**; we have 46. At the observed
  +10/day that is roughly **2026-09-26**. Calling 0% a cover, price or copy
  problem today would be a verdict invented from noise — **there is not yet
  enough traffic to test the listing at all.**
- **14 days with zero sales.** The rule needs **30 days live** first. Texel
  launched 2026-09-09, so the earliest it can fire is **2026-10-09**.
- **0 downloads and 0 sales are the same fact reported twice**, not two findings:
  Texel is paid with no free tier by deliberate decision, so a download here *is*
  a purchase.

**Where the 46 views are NOT coming from — second read, and it now bounds
something.** The store-wide 30-day referrer table returns **20 data rows with a
floor of 6 visits** (identical shape to yesterday, so it is a 20-row cap):
`z3er1n.itch.io` 90 · `itch.io` 65 · `game-assets/newest` 55 · the UI free sample
34 · the Godot forum 32 · `chatgpt.com` 25 · and down to 6. **There is still no
`bsky.app` row and still no `blenderartists.org` row.**

That is a bound, not a verdict, but at this scale the bound is informative:
**Texel's two launch announcements have each sent fewer than 6 visits to the
whole store in 30 days, against a Texel page that has taken 46 views in total.**
Both announced channels together account for at most about a quarter of the
page's traffic; the rest is itch's own surfaces. This is the second consecutive
reading, and it is consistent with `OPERATIONS.md` §3a's own measurement that our
posts take 6–18 likes on a topic that supports ~874.

**It does not become a finding today** — referrer data lags, the BlenderArtists
thread is 31 hours old, and one post plus one thread is not a test of a channel.
**It becomes one on 2026-09-14** (five days after the Bluesky launch post, four
after the forum thread). If neither surface has produced a referrer row by then,
that is a measured statement about Texel's launch reach and it gets a row against
`texel-marketing` — named now so a later run cannot quietly decline to write it
up, which is the failure the pack-side ledger was built to stop.

**The BlenderArtists thread, measured directly** (`t/1652476.json`): **38 views,
0 replies, 0 likes**, up from 27 yesterday. It is adding ~11 views/day to its own
page while the itch page adds ~10 — comparable velocity, and still no evidence of
anyone crossing from one to the other.

### C. Did the other four produce?

Live times from `list_scheduled_tasks`, not from `OPERATIONS.md`.

| Routine | Last run | Within 48 h | Artifact | Verdict |
|---|---|---|---|---|
| `texel-support` | 2026-09-10 08:22 | yes | `SUPPORT.md`'s log carries a dated **09-10** row — *"no inbound items; 5 surfaces checked"* — with each surface's access route and its result written out separately for 09-09 and 09-10 | **produced** |
| `texel-marketing` | 2026-09-10 15:19 | yes | Cleared **two** ledger rows (T-001, T-007) and logged **2 Bluesky replies**, both dated 09-10 and both **verified live on the public AppView this run** (`3mv6v6smrzd2k`, `3mv6v6vf4ax2t`, created 2026-09-10 20:26 UTC, `reply: true`) | **produced, verified live** |
| `texel-release` | 2026-09-09 18:53 (Wed) | yes (36 h) | `ROADMAP.md` ticked — v0.2.0 shipped, devlog 1658363 live, beat handed to `QUEUE.md`. Weekly routine; next run **Wed 09-16** | **produced** |
| `texel-funnel` | **never** | n/a | `funnel/` does not exist | **not a failure — not yet due.** Friday-only (`0 10 * * 5`); its first ever run is **today at 10:07**, three hours after this one |

**No routine is silent and none ran-without-producing.** `texel-marketing`'s
09-10 run is worth naming specifically: 09-10 was a Thursday, which belongs to
the packs, so it had **no Bluesky beat to post** and still produced a gallery
asset, two ledger clearances, a queue fix and two live replies. `OPERATIONS.md`
§3a says a run that posts nothing and replies twice is a successful run; this one
did that and more.

**`texel-funnel` is the one thing to watch tomorrow.** It has never run, today is
its first attempt, and the gate that would have blocked it was cleared last night
with three hours to spare. Tomorrow's run judges what it actually did.

### D. Roadmap

| Next unshipped | Target | Status |
|---|---|---|
| **v0.2.1 "Brush", the rest** | **2026-09-26** | **15 days out — not slipping.** Outside the 7-day flag window. `texel-release` next runs **Wed 09-16**, ten days before the date |

Both shipped versions landed early (v0.1.0 by 3 days, v0.2.0 by 17), so the
ladder's rule — *a version ships when its slice is done, not when its date
arrives* — has held in both chances it has had. **T-008 now sits in front of
v0.2.1 in `texel-release`'s queue**, per the ledger's own rule that a doer clears
its open rows before its own agenda.

### Corrections made to the record

Correcting the record is not doing the work, and this routine may do it for a
**proven** factual error. Two, both in `state/texel.md` (the split-out half of
`STATE.md`):

1. **Its routine table carried the pre-2026-09-09 calendar.** It said
   `texel-marketing` owns **Sat** (packs Tue/Thu/Sun) and `texel-funnel` runs
   **Sat 09:30, fortnightly**. All three are wrong: `pixelkiln-watch` run 8 gave
   Saturday back to the packs on 09-09 and moved Texel to **Sunday**, and the
   user changed the funnel to **weekly Fridays** the same day. The live cron is
   `texel-funnel = 0 10 * * 5` — **Friday**. Corrected, with the struck version
   named so it is not re-derived. **This is the third place the superseded
   calendar has been found sitting since the change** (`promo/POSTED.md`
   corrected the identical error inside itself on 09-10), and a stale calendar in
   two routines posting to one Bluesky account is precisely what caused the
   original collision.
2. **It said the listing has "9 gallery images".** It has **10** as of 09-10.
   Corrected off the live page.

### Noted, not actioned

- **`texel-release`'s scheduled-task description still says "all 15 suites"**
  where `ROADMAP.md` step 3 says 16 and the tree holds 16 `test_*.py` files. Same
  as yesterday; it is a task description, not one of the files this routine may
  correct, and it changes no behaviour. Recorded so it is not rediscovered a
  third time.
- **The Wed 09-16 asset collision** (`rot_cw.png` is a panel inside Friday's
  release card) is still written down by its owner in `QUEUE.md` with both escape
  routes named. **No row opened — the deadline set yesterday stands: if it is
  still unresolved on 09-14, it gets one.**
- **`state/texel.md`'s "Built and verified" paragraph reads "94 operators"** and
  the next paragraph reads "92/92". Both are true snapshots of different moments
  on 09-09, and the shipped count is now 95, which is what every customer-facing
  surface says. It is an internal file, not a sales page, so this is not T-005
  repeating — recorded rather than rewritten, because reconciling a history note
  is editing the record for tidiness, not for truth.

---

## 2026-09-10 — run 1

**VERDICT: HEALTHY.** Texel is live, published, correctly priced, correctly
disclosed, serving the right file, and its description's one hard number matches
the shipped zip. All four doer routines ran inside 48 h and three of the four
left a real artifact; the fourth is not due until tomorrow. Nothing is slipping.
The product has **36 views, 0 downloads and 0 sales** at ~36 hours old — too
early to be a finding in either direction, and the ledger starts today so it can
become one.

### Action ledger — first, per the file's own rule

**Opened this run: 1. Closed this run: 0** — no doer has written evidence
against an open row.

| id | age | owner | one line |
|---|---|---|---|
| T-001 | 1 day | `texel-marketing` | The density readout still — the last item in `LISTING.md`'s "Still to make". Verified still open: line 386 is unstruck and the live gallery has no density readout. |
| T-002 | 1 day | **HUMAN** | itch payouts not set up on the z3er1n account. No routine may attempt it. |
| T-007 | 0 days | `texel-marketing` | **NEW.** Sun 09-13 is a Texel beat day and is missing from `promo/QUEUE.md` — it is the only slot inside `texel-funnel`'s gate window tomorrow. See ALERT 1. |

All three are inside the normal 0–2 day band. Nothing is frozen, toasted, or due
for a kill recommendation.

### ALERTS

**1. `texel-funnel` makes its first ever run tomorrow into a gate that is set up
to fail. Owner `texel-marketing` (T-007).**

The funnel's gate is *"`promo\QUEUE.md` has room, and `texel-marketing` has a
free slot in the next two days."* From a Friday run that window is Fri 09-11 →
Sun 09-13. **Fri 09-11 is already committed to the v0.2.0 release note**, and
**Saturday is barred** — it belongs to `#screenshotsaturday` on the packs.
**Sun 09-13 is free and is a Texel beat day, but it appears nowhere in
`QUEUE.md`**, which holds only Fri 09-11, Mon 09-14 and Wed 09-16. A routine
reading the queue cannot see the one slot that would let it ship, so the first
drop of the launch push is liable to be refused on a gate that need not have
failed. The gate itself is correct and should not be weakened — the queue is
what is short a row. This is the same class of defect as the Sat/Sun calendar
collision `pixelkiln-watch` caught on 09-09: two routines sharing a calendar,
neither able to see the other from inside.

**No other alerts.** Nothing about the listing, the numbers or the roadmap needs
action today.

### A. Listing health — all clear, every item checked against the live page

Read logged-out from `https://z3er1n.itch.io/texel` (HTTP 200, 30,517 bytes).

| Check | Result |
|---|---|
| Public and **published**, not draft | PASS — `Status: Released`, `Published 13 hours ago`, no draft marker |
| Price matches `ROADMAP.md`'s current milestone | PASS — **$9.95**, the v0.1 launch tier. The step to $14.95 is gated on v0.4 "Handoff", which has not shipped |
| Download file present, matches `dist\texel-*.zip` | PASS — serving **`texel-0.2.0.zip`, 187 kB**; local `dist/texel-0.2.0.zip` is 192,284 B = 187.8 kB. **0.1.0 is not offered** |
| AI disclosure reads Yes + Code + Graphics | PASS — `AI Assisted, Code, Graphics` |
| Classification | PASS — Tool |
| Devlogs live | PASS — both, 1658358 (v0.1.0 launch) and 1658363 (v0.2.0) |
| Comment form live | PASS — `game_comments_widget` renders |

**One claim re-verified because it burned us before (T-005).** The description
says **"95 operators"**. Unpacking the *shipped* `dist/texel-0.2.0.zip` and
counting distinct `bl_idname = "texel.*"` gives **exactly 95**. The count that
contradicted itself across description, cover and banner on launch day is now
consistent with the artifact the customer actually receives.

### B. The numbers

`LEDGER.md` created this run; today's row is a **baseline, not a trend** — there
is no previous row to compare against, so no 7-day movement can be stated and
none is invented here.

| date | views | downloads | sales | revenue | conv% |
|---|---|---|---|---|---|
| 2026-09-10 | **36** | **0** | **0** | **$0.00** | **0.00%** |

**The zero is confirmed against the payment ledger, not just the project table.**
`/dashboard/purchases` reads **$63.70 gross / 11 payments / $2.00 tips** —
unchanged from STATE.md, and **containing no Texel row at all**. This matters
because Project totals structurally cannot see a bundle purchase, which is how an
$8.92 pack sale stayed invisible for five days; checking both sources means the
Texel 0 is a measurement rather than an artefact of the instrument.

**What the numbers do and do not say:**

- **The conversion rule does not fire.** It needs 200+ views; we have 36. Calling
  0% conversion a listing problem at 36 views would be a verdict invented from
  noise. **There is not yet enough traffic to test the listing at all.**
- **The 14-day-no-sales rule does not fire.** The page is ~36 h old.
- **0 downloads at 36 views is not separately interpretable.** Texel is paid with
  no free tier by deliberate decision (`ROADMAP.md`: GPL makes a crippled lite
  build pointless, so the free tier is *content* — `texel-funnel`'s job, starting
  tomorrow). A download here means a purchase, so 0 downloads and 0 sales are the
  same fact reported twice, not two findings.
- **Where the 36 views came from is worth recording now.** The store-wide
  referrer table (30 d, 21 rows, floor **6 visits**) contains **no bsky.app row
  and no Texel-specific row**. So the Bluesky launch post of 09-09 has sent the
  whole store **fewer than 6 visits in 30 days**. That is a bound, not a verdict
  — the post is one day old and referrer data lags — but it is consistent with
  `OPERATIONS.md` §3a's own measurement that our posts take 6–18 likes where the
  topic supports ~874. **Re-read next run before drawing a conclusion.**
- **The one channel visibly moving is the new one.** The BlenderArtists release
  thread went live at **05:07 UTC today** and already has **27 views, 0 replies**
  (`blenderartists.org/t/1652476.json`) — in ~7 hours, against the itch page's 36
  views in ~36 hours. One thread is not a strategy, and views on a forum thread
  are not clicks through to the store, but it is the highest-velocity surface
  Texel currently has. Next run should check whether it produces a referrer row.

### C. Did the other four produce?

Live times from `list_scheduled_tasks`, not from `OPERATIONS.md` — the nominal
table there drifts.

| Routine | Last run | Within 48 h | Artifact | Verdict |
|---|---|---|---|---|
| `texel-support` | 2026-09-09 18:48 | yes | `SUPPORT.md` carries an explicit **"0 inbound items"** line for 09-09, with the four surfaces it checked and how each was read | **produced** |
| `texel-marketing` | 2026-09-09 19:28 | yes | `POSTED.md` (written 09-10 00:07) logs the **BlenderArtists release thread** with its URL, and it is **live — HTTP 200, category "Released Add-ons and Extensions"** | **produced, verified live** |
| `texel-release` | 2026-09-09 18:53 (Wed) | yes | `ROADMAP.md` ticked — **v0.2.0 shipped**, devlog 1658363 live, beat handed to `QUEUE.md` | **produced** |
| `texel-funnel` | **never run** | n/a | `funnel/LOG.md` does not exist | **not a failure** — Fridays-only, created on a Wednesday. First run is tomorrow, 09-11 |

**No routine is silent, and none ran-without-producing.** An empty support log is
a real measurement here rather than a missing one: the comment form renders, the
devlog index returns 200, and the notification and Bluesky routes were both read.

### D. Roadmap

| Next unshipped | Target | Status |
|---|---|---|
| **v0.2.1 "Brush", the rest** | **2026-09-26** | **16 days out — not slipping.** Outside the 7-day flag window. `texel-release` next runs Wed 09-16, ten days before the date. |

v0.1.0 shipped 3 days early and v0.2.0 seventeen days early, both on 09-09. The
ladder's own rule — *a version ships when its slice is done, not when its date
arrives* — has been honoured in the only two chances it has had.

### Noted, not actioned

- **`texel-release`'s task description says the gate is "all 15 suites".**
  `ROADMAP.md` step 3 says **16**, and there are **16** `test_*.py` files in the
  tree. The roadmap is right and the task description is the stale one. It is a
  scheduled-task description, not one of the three files this routine may
  correct, and it changes no behaviour — recorded so it is not rediscovered.
- **The Wed 09-16 asset collision** (`rot_cw.png` is a panel inside Friday's
  release card) is already written down by its owner in `QUEUE.md`, dated, with
  both escape routes named. Six daily marketing runs stand between now and then.
  **No row opened** — re-describing an owner's own note is the noise the ledger
  exists to avoid. If it is still unresolved on **09-14**, it gets a row.
