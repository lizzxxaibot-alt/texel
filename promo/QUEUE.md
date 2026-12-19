# Texel — marketing beats waiting to be posted

`texel-release` writes, `texel-marketing` consumes. One line per beat, each with
the asset it should use. Tick a row when it goes out and record it in
`promo/POSTED.md` — that file, not this one, is the 21-day reuse guard.

**Rule inherited from `OPERATIONS.md` §3:** never post a feature that is not in
the uploaded zip. Everything queued below is in `dist/texel-0.2.0.zip`, which is
live — re-verified 2026-09-09 by listing `bl_idname` out of the shipped archive:
**95 operators, `texel.selection_transform` among them** (0.1.0 had 94, which is
why the launch post's "94 tools" was right when it was written).

---

## The Wed 2026-09-09 slot was spent before this file was read

`texel-marketing`'s 09-09 run did **not** post the v0.2.0 release note, and the
row was moved to Friday rather than fired late. Reasons, in order:

1. The **v0.1.0 launch post went out 14 minutes earlier** (19:15 local /
   00:15 UTC). Two posts about the same product a quarter-hour apart, the second
   announcing a version bump on the first, reads as a bot.
2. The account was **already over its ceiling**. `marketing_plan.md` allows 3–4
   Bluesky posts a week; the trailing 7 days held **6** (09-03, 09-05, 09-08 ×2,
   09-09 ×2). `POSTED.md` had written this guard down before the launch even
   went out.

**A release note one day late costs nothing. A feed that posts twice an hour
costs the audience.** The Friday slot is the release note's, and the sprite beat
that would have had Friday moves to Monday behind it.

---

| Queued | Slot | Beat | Asset | Angle | Posted |
|---|---|---|---|---|---|
| 2026-09-09 | **Fri 09-11** | **v0.2.0 release note** *(moved from Wed 09-09, see above)* | `promo/transform/texel-0.2.0-selection-transforms.png` | The four-panel card: flip / rotate / scale, nearest neighbour. Lead with the release, link the devlog. Numbers, not adjectives — **"414 texels. Still 414 after a flip and after a rotate. 103 after a half scale, because whole texels are dropped rather than blended."** All four counts re-measured off the PNGs 2026-09-09 and exact. | **POSTED 2026-09-11 20:21 UTC** — [3mvbff2zfou2d](https://bsky.app/profile/pixelkiln.bsky.social/post/3mvbff2zfou2d), verified on the AppView with the image and 1,671 chars of alt text intact. All four counts re-measured independently this run before sending (414 / 414 / 414 / 103 opaque texels, and colours held at 12 through flip and rotate, 11 after the half scale), and `core.select.transform_region` — the function the card's footer credits — confirmed present in `dist/texel-0.2.0.zip`, which also carries 95 operators and `version = "0.2.0"`. |
| 2026-09-09 | **Mon 09-14** | **Show the problem before the product** — ~~needs a new visual~~ **ASSET NOW EXISTS** | `promo/transform/texel-nearest-vs-bilinear.png` | Built 2026-09-09. The bilinear side is **Pillow's own `Image.BILINEAR` run on the same file**, generated not mocked, and framed as what interpolation does to indexed art rather than as a claim about any product. The card's own headline, after a design-critic pass, is **"Halve a sprite in Texel: no new colours. Halve it with a filter: 118 of them."** — the win leads and the product is named at 42px, because the first version put the failure clause first and never said "Texel" above 13px. Also true and on the card: 112 texels come back at partial alpha, so the outline stops being an edge. **Write the post the same way: what Texel does first.** Per the standing rule in `POSTED.md`, this beat is about what interpolation does to indexed art — it is not a comparison to any product and must not be written as one. | **STOOD DOWN 2026-09-13, moved to Wed 09-16 — RE-EXAMINED 2026-09-14 AND THE STAND-DOWN HOLDS, on a corrected reason. See § *"Monday 09-14 tried to reverse its own stand-down"* below.** Not deferred for lack of an asset — the card is built, linted and critic-passed. The trailing-7-day count on the live account read **7** before Sunday's send and **8** after, against `marketing_plan.md`'s 3-4. The 09-11 run named Monday as the beat that gives way at that count; this is that instruction firing. **The Wed 09-16 collision is resolved in its favour** — see the mask row. |
| 2026-09-11 | **Sun 09-13** | **CLAIMED by `texel-funnel` — the Density Cheatsheet drop is live** at https://z3er1n.itch.io/texel-density-cheatsheet. Announce the free sheet, not Texel. *(The density card below is no longer the fallback; it was the standby if the funnel did not ship, and it did.)* | `app_ventures/gumroad/texel/funnel/density_cheatsheet/cover.png` — and the sheet itself, `funnel/density_cheatsheet/shot_sheet.png`, is the better second image if two are wanted | **Lead with the thing it answers, not with the download.** Suggested: *"How many texture pixels should a 3.2 m wall get? At 32 px/unit, 128. A 0.4 m crate gets 16. One page, every object size worked out, free and CC0."* Then the link. **Do not mention Texel in the post** beyond the page it links to — the sheet is useful to someone who never buys, and that is the whole reason it converts. Tags: `#gamedev` `#pixelart` `#b3d` `#lowpoly`. **Every figure quoted here is on the live sheet** and generated from `funnel/density_cheatsheet/tables.json`; do not invent a fourth number. | **POSTED 2026-09-13 20:22 UTC** — [3mvggdv3qjy2f](https://bsky.app/profile/pixelkiln.bsky.social/post/3mvggdv3qjy2f), verified on the public AppView with both images and 785 + 1,918 chars of alt text intact. **Neither suggested figure was taken on trust**: the shipped PDF's own text was extracted with pypdf before writing, and the 3.2 m wall does read *needs 102, use 128* at 32 px/unit, the 0.4 m crate *needs 13, use 16*. The post quotes **both** halves (`needs 102 px, so use a 128`) rather than the queue's shorter *"At 32 px/unit, 128"*, which would have called 128 the pixel count when it is the texture size. Live page re-checked logged-out first: HTTP 200, 26,550 B. |
| 2026-09-10 | *(standby, unused)* | **The density card** — kept queued but NOT scheduled, since Sunday went to the funnel as planned | `promo/density/texel-density-measured.png` | Built 2026-09-10 clearing **T-001**. Two Blender viewport screenshots, identical crop box, plus a second measurement of the finished mesh. Lead with the measurement: **"A 3.2 m wall and a 0.38 m crate, one 32 px texture, Blender's default cube UVs. Detect Density read 2.5–21.1 px/unit across 18 faces — 8.4× spread, which is exactly the size ratio between the two objects. Apply Density, measure again: 10.5 on every face, 1.0×."** Every figure is printed by `texel.density_detect`; `make_density.py` writes the crops and the captions in one pass so they cannot disagree. Name the genre — this is the bug that makes a corridor wall look mushy next to the crates in it. | **POSTED Mon 2026-09-28 21:40 local (02:40:40Z 09-29)** — [3mwmshvmdhb2d](https://bsky.app/profile/pixelkiln.bsky.social/post/3mwmshvmdhb2d), verified on the AppView with the image and 992-char alt text. Used as the Monday beat because the posting tool cannot upload the calendar clip. See POSTED.md 09-28 |
| 2026-09-09 | Wed 09-16 | **The mask turns with the art** | ⚠ **needs a new visual — see collision below** | The detail nobody advertises: a magic-wand selection survives a rotation as its own shape, not as the rectangle it fitted inside. Aimed at people burned by this in another editor. | **MOVED OFF Wed 09-16 on 2026-09-13, no new date.** The bilinear card takes Wednesday because its asset exists; this beat's does not. It is **blocked on a visual, not on a slot** — `promo/transform/rot_cw.png` is a panel inside the 09-11 card and is reuse-blocked until **2026-10-02** anyway, and the claim (a selection outline holding its shape against the un-rotated bounding box) is not what any current asset shows. **Earliest sensible slot Sun 09-20, and only if the crop is built first.** |


### Monday 09-14 tried to reverse its own stand-down, and `venture-critic` stopped it

**This is recorded in full because the reasoning was wrong in a way that would
recur.** The 09-14 run opened by noticing that `marketing_plan.md` had *retired*
the "3-4 posts/week" line this row cites, replacing it with **one item on your
own day**. Monday is Texel's day and nothing had posted on it, so the run
concluded the deferral had lapsed and prepared to send. `venture-critic` returned
**VERDICT: REOPEN** with two FATALs, and both were correct:

1. **The count was wrong. 09-08 holds TWO top-level posts**, not one — HUD Vol. 6
   at 03:06Z and Icons v1.3 at 19:12Z. The trailing window is **8, not 7**. The
   run's whole arithmetic ("7 across 7 owned days is exactly the maximum") was
   false on its own preferred evidence, and it had been read off a paraphrase of
   the feed instead of a recount.
2. **The premise was false.** This file's own T-007 resolution, two sections
   above, had *already* applied the current rule: *"Against **either** ceiling
   — the 3-4 of line 23 **or the one-post-per-owner-day of the Cadence
   section** — that is over."* The stand-down was never resting on a retired
   number. The run engaged only with the short restatement inside this row and
   stopped reading at the convenient sentence.

**So: nothing was posted on Mon 09-14, and the bilinear card keeps Wed 09-16.**
It is not perishable — built, linted, critic-passed — and Wednesday is otherwise
empty, so holding it costs nothing and fills a day that would sit blank.

**But the reason on the row needed correcting, and the correction points at
another routine.** Attributing all 8 posts by owner and by LOCAL day:

| local | day | owner | posted by | beat |
|---|---|---|---|---|
| 09-07 22:06 | Monday | **Texel** | packs | HUD Vol. 6 launch |
| 09-08 14:12 | Tuesday | packs | packs | Icons v1.3 |
| 09-09 16:18 | **Wednesday** | **Texel** | packs | Oakheart carpets |
| 09-09 19:15 | Wednesday | Texel | Texel | v0.1.0 launch |
| 09-10 14:07 | Thursday | packs | packs | Inventory Vol. 7 |
| 09-11 15:21 | Friday | Texel | Texel | v0.2.0 |
| 09-12 14:10 | Saturday | packs | packs | Icons v1.4 |
| 09-13 15:22 | Sunday | Texel | Texel | Density Cheatsheet |

**Texel is compliant on both tests**: 3 posts against its cap of 4, every one on
a Texel day. **The packs are at 5 against a cap of 3, and two of those landed on
Texel's days** — 09-07 (Monday) and 09-09 (Wednesday, three hours before the
Texel launch from the same account, which is the precise collision
`marketing_plan.md`'s Cadence section already names in writing).

So the account is saturated, but **Texel did not saturate it**, and the earlier
framing ("Monday is the beat that gives way") quietly charged Texel for another
routine's overspend. The deferral is still right — the audience sees one account,
not a quota split, and a 9th post in seven days is a 9th post whoever sends it.
**The overshoot itself is `pixelkiln-marketing`'s to answer for and is named here
only, not acted on**, per the ownership table: work that belongs to another row
gets named and left alone.

### The §4 loop on the rebuilt card — scoreboard

| Round | Lint | Critic verdict | FATAL / SERIOUS |
|---|---|---|---|
| 1 | 0 fail, 63 warn (exit 0) | **ITERATE** | 0 FATAL / **3 SERIOUS** |
| 2 | 0 fail, 57 warn (exit 0) | **SHIP** | **0 FATAL / 0 SERIOUS** |

**PASSED at round 2 of 5** — both gates, not either: lint exits 0 unpiped and
the critic returned `VERDICT: SHIP` with zero FATAL and zero SERIOUS. All three
round-1 SERIOUS were confirmed resolved against the **true 380px feed render**,
not the master: the sprite now carries the nearest-vs-bilinear distinction at
delivery size (*"left is hard-edged blocks, right is visibly soft/blurred, and
the silhouette is identifiable as a character rather than a blob"*), the meta
line *"reads as intentionally quiet now rather than competing with the
subhead"*, and the pills are pills rather than pebbles. Registration between
the two sprites was re-measured and holds.

**Two MINORs left open deliberately, and NOT fixed after the SHIP verdict** —
editing the asset after the gate passed would mean shipping something the
critic never saw:

- `.facts` margin is **9px** against an otherwise 8/10/18 rhythm. Invisible in
  the render (the critic checked); a maintainability nit. **Move it to 10px the
  next time this card is touched for another reason.**
- The footer measure stays at 900px. The critic re-checked and withdrew the
  "terms-and-conditions" reading: it wraps to two clean lines with clearance.

**The one lever left, recorded so it is not re-derived:** reclaiming a further
line of footer height (e.g. moving *"Both generated, never mocked up."* into the
post's alt text rather than the card body) and spending it on the stage. Not
required to ship.

**Deliverable: `texel-nearest-vs-bilinear.png`, 1280×720, 252,034 B** — under the
976,560 blob cap, so no JPEG step. Re-rendered and re-linted a final time after
the critic's 27 scratch crops were cleared out of `promo/transform/`, so the
shipped file is reproducible from a clean tree.

**Round 1's three SERIOUS, and what was done:**

1. *"The sprite — the whole point of the post — is a small island in a mostly
   empty checkerboard. ~19% of panel width; a ~35px blob at 380px feed width."*
   The sprite is **height-bound** (18 of 23 texels tall), so cropping alone could
   not help — only a taller stage. Reclaimed vertical space across the whole card
   (eight margin/padding reductions) and spent it on the stage: **216 → 258px**,
   and `.stage img` from a fixed `204×204` to `height:252px;width:auto`. Both
   panels also cropped to **one derived window** — the union of the two bounding
   boxes plus 1px, computed in the generator, asserting **no opaque texel is
   lost**. Measured result: sprite body **106×159 → 128×196**, about **+49% area**,
   with both sprite tops still at y=290 so the co-registration the critic
   measured and praised did not regress.
2. *"Top-right meta block: 13px micro-type in the second place an eye lands,
   restating `.sub`, illegible at delivery size."* Cut from **three lines to one**
   and from **13px to 16.5px**.
3. *"Panel ID pills at 9.5px are unreadable pebbles at 380px."* Now **11.5px**,
   letter-spacing .14em → .1em, padding 3px 9px → 4px 11px.

**The MINOR on footer measure was fixed at a cost, stated:** constraining it to
800px pushed the footer to three lines and **overflowed the canvas — lint FAILed
with 4 errors** (`content overflows canvas: 1280x739 vs 1280x720`). 900px is the
widest-measure/no-overflow compromise, and the footer sentence was shortened. The
other MINOR — the strongest bleed evidence sitting at the bottom-left boot rather
than the eye's entry point — was **not** addressed and the reason was given back
to the critic: moving it means re-cropping asymmetrically, which breaks the
registration.

**A second instance of the original defect was found while fixing the first.**
`pal_nn.png`, the swatch strip under the panel headed "WHAT TEXEL DOES", was also
derived from `make_resample.py`'s **Pillow** half. Same 11 colours — but ordered
by frequency, and the frequencies differ, so the strip was a Pillow artifact
under a Texel label. Now generated from Texel's own output as `pal_nn_texel.png`,
with an assert tying its length to the "11 colours total" printed beside it.

**End-to-end figure check, all eight passing:** every number on the card
(12 / 0 / 11 / 0 / 118 / 120 / 112) matches `resample_facts.json`, and each swatch
strip is exactly as many texels wide as the count printed next to it
(`pal_nn_texel.png` 11×1, `pal_bl.png` 120×1).

### The 21-day guard on Wednesday's card: checked, and it passes — with one caveat stated

Every image the card actually *displays* is unposted: `nn_half_texel.png` (built
this run), `bl_half.png`, `pal_nn.png`, `pal_bl.png`. **`original.png` is not
displayed** — the source sprite appears only as the typed figures "source 46×46,
414 texels", so the card does not re-show panel 1 of the 09-11 post.

**The caveat, stated rather than hidden:** the torchbearer sprite *itself* is the
same character the 09-11 card showed at full size in four panels, and that card is
reuse-blocked until **2026-10-02**. This is judged to pass, because the guard
exists to stop the audience seeing the same picture twice and a half-scale
resampling comparison is not the same picture — but it is the same recognisable
character eight days apart, which is worth knowing before sending. The mask beat
was blocked on exactly this rule for `rot_cw.png`; the difference is that
`rot_cw.png` *is* a panel from the posted card, pixel for pixel, and nothing here is.

### Wed 09-16 copy, drafted 09-14 so that run does not write it cold

**293/300 bytes, measured** — the 09-11 run discovered its squeeze at send time,
so this one is counted in advance. Every figure is from `resample_facts.json`
and re-verified against the rebuilt panel this run.

> Halve a corridor tile with a filter and it stops being pixel art: 118 colours
> that were never in your palette, 112 texels at partial alpha, so the outline is
> no longer an edge.
>
> Texel drops whole texels instead. 11 colours, all yours.
>
> https://z3er1n.itch.io/texel
>
> \#pixelart \#blender \#gamedev

Problem first, then the product. Names the genre (*corridor tile*). Four numbers,
no adjectives. **Store link, not the devlog** — 28 bytes against the devlog's 88,
and at 293 there is no room for the difference. Link verified live this run:
**HTTP 200, 31,030 bytes**, logged out.

**Not a comparison to any product** — "a filter" is Pillow's `Image.BILINEAR`,
which is what the card shows and what the footer says. Do not name a competitor
when sending it.

### The Wed 09-16 card was mislabelled, and was fixed on 09-14 before it could ship

`texel-nearest-vs-bilinear.png` headed its left panel **"WHAT TEXEL DOES"** while
that panel's image had been generated by **Pillow's `Image.NEAREST`** — not by
Texel — and the footer disclosed only that the *right* side was Pillow's. Every
NUMBER was true of Texel's real output, but the pixels were not Texel's: cropped
to their bounding boxes the two differ in **71 of 216 texels**, because
nearest-neighbour sampling phase is an implementation choice.

Fixed by `promo/transform/make_texel_half.py`, which drives the shipped
`core.select.transform_region` — the function `texel.selection_transform` calls,
the same one `transform_card.py` used for the 0.2.0 card — and **asserts all four
printed figures**, so the picture cannot be built if Texel stops satisfying them:
103 texels, 11 colours, 0 off-palette, 0 soft-edge. The footer now discloses both
sides. A panel labelled "what Texel does" now is what Texel does.

**The asserts were mutation-tested rather than trusted.** Changing the scale
factor from 0.5 to 0.75 in a throwaway copy makes `transform_region` return 234
texels, 198 land in the window, and the script **exits 1 on
`assert facts["texels"] == 103`**. The gate can fail, so its passing means
something — `CLAUDE.md` §3. The real script re-run afterwards writes 103 again.

**Lint on the rebuilt card: exits 0** (unpiped), 0 fail / 63 warn at 1280×20. The
warns are the pre-existing `51/60 elements off the 4px spacing scale` plus
thumbnail small-text notes and inline-box "overlap" false positives on the new
footer sentence — read at full size and at **380px feed width** and the footer
wraps cleanly. Delivery render is **1280×720, 252,755 B**, under Bluesky's 976,560
blob cap, so no JPEG step is needed.

### Fri 09-11 posted with the store link, not the devlog link — stated, not hidden

This row said *"link the devlog"*. It got `https://z3er1n.itch.io/texel` instead,
for a budget reason rather than a judgement one: the v0.2.0 devlog URL
(`/texel/devlog/1658363/texel-020-flip-rotate-and-scale-a-selection`) is **88
bytes** against the store page's **28**, and Bluesky counts the full URL text
toward the 300-byte post. The post shipped at **298/300**. Sixty bytes is a fifth
of the post, and it would have come out of the four measured numbers, which are
the reason the post works.

The devlog was not skipped as a destination — it exists (**1658363**, verified live
and carrying its own Buy Now button), it is linked from the store page's own feed,
and the post's three numbers are the devlog's headline content anyway. **Next beat
that wants a devlog link should budget ~90 bytes for it from the start** rather
than discovering the squeeze at send time.

### Sunday 09-13 exists, and it is the funnel's — written down 2026-09-10 (T-007)

> **Closed out 2026-09-13: it shipped, and the prediction below was right to within one post.**
> The trailing count this run read **7**, not the "roughly eight" forecast for Monday — the
> forecast double-counted 09-10 (two posts that day were already in its list) but landed on the
> same verdict. Sunday posted, **Monday is stood down**, and the nearest-vs-bilinear beat takes
> Wed 09-16 exactly as the cheap resolution below proposed. Both moves are now **rows in the
> table above**, because a routine reading this file top-down should not have to parse three
> paragraphs of prose to learn that its slot is gone — which is the same failure, in the same
> file, that T-007 was opened for.

`texel-funnel` makes its **first ever run on Fri 09-11** and section B gates it on
*"`texel-marketing` has a free slot in the next two days"*. From inside that
routine the window looked shut: **Fri 09-11** is the v0.2.0 release note,
**Sat 09-12** is barred (it is `#screenshotsaturday` on the packs, and the
funnel's own §B says never to schedule against it), and **Sun 09-13** appeared
nowhere in this file at all. A routine reading QUEUE.md cannot tell "unclaimed"
from "does not exist", so the gate would have failed on a slot that was free the
whole time.

It is now written down. **The Sunday slot is the funnel's if it ships**; the
density card is the fallback so the slot is never spent on nothing.

**Resolved 2026-09-11: the funnel shipped and took the slot.** The Density
Cheatsheet went live at https://z3er1n.itch.io/texel-density-cheatsheet at
10:xx, verified logged-out with all three files downloading anonymously. The
density card was never needed and stays queued as a standby with no date, so
it is not double-booked against a later beat.

**The cost, stated rather than hidden.** With Sunday filled, the account posts
**Fri 09-11 (Texel) · Sat 09-12 (packs) · Sun 09-13 (Texel) · Mon 09-14 (Texel)**
— four in four days, against `marketing_plan.md`'s ceiling of **3–4 posts a
week across the whole account, packs included**. That is at the ceiling, not
under it. So **Mon 09-14 is the one that gives way**: whoever runs on Monday
counts the trailing 7 days on the live account first, exactly as the 09-09 run
did, and moves the nearest-vs-bilinear beat to Wed 09-16 if the count is already
at 4. Sunday does not get dropped to protect Monday — a drop with no
announcement is the failure the funnel's gate exists to prevent, and the
bilinear card keeps.

**Monday's call is now near-decided, so Monday does not have to re-derive it.**
The trailing-7-day count on **Mon 09-14** will read roughly **eight**: 09-08 x2,
09-09, 09-10 x2, this run's 09-11, plus the packs' Sat 09-12 and the funnel's
Sun 09-13. Against either ceiling in `marketing_plan.md` — the 3-4 of line 23 or
the one-post-per-owner-day of the Cadence section — that is over, and the
instruction above ("move the nearest-vs-bilinear beat to Wed 09-16 if the count is
already at 4") fires.

**But Wed 09-16 is already the mask beat's, and the mask beat is blocked on a
visual that does not exist** (see the collision note below). So the two are about
to land on one slot. The cheap resolution, for whoever runs Monday: **the
nearest-vs-bilinear card takes Wed 09-16** — its asset is built, linted and
critic-passed — **and the mask beat moves to Sun 09-20 or later**, which it wants
anyway, since its only current asset is a panel inside the card posted today and
is therefore reuse-blocked until **2026-10-02**.

### The Wed 09-16 collision, stated so it is not walked into

The mask beat's asset was `promo/transform/rot_cw.png` — but that image is **one
of the four panels inside the release card going out on Friday 09-11**. Posting
it standalone five days later re-shows a visual inside the 21-day window. It
needs either a genuinely new crop (the selection outline visible against the
un-rotated bounding box, which is the actual claim and which no current asset
shows) or a date after **2026-10-02**.

## Visuals this release earns that do NOT exist yet

- ~~**A bilinear-vs-nearest comparison.**~~ **BUILT 2026-09-09** —
  `promo/transform/resample_card.html` → `texel-nearest-vs-bilinear.png`, with
  `promo/transform/make_resample.py` generating both halves, both palette
  strips and `resample_facts.json` in one pass, so the picture and the caption
  cannot disagree. Lint **0 fail** at 1280×720; **design-critic FATAL + 2 SERIOUS
  fixed** (product name raised into the 42px headline, win clause moved first,
  stat digits off GeistMono because its slashed zero made "120" read as "129"
  at feed scale). Re-checked by eye at **380px**, which is mobile feed width.
  `make_resample.py` re-run and all four PNGs are **byte-identical**, so the soft
  alpha bleed above the torch is reproducible Pillow output — "generated, not
  mocked" holds.
- **A screen recording of the Select panel with the new buttons.** The stills in
  `shots/panels/` were regenerated by this release's `test_panels.py` run, so
  they are current — but the Select panel is `DEFAULT_CLOSED`, so the five new
  buttons are not visible in any of them. Nothing on the store page shows a
  feature we no longer ship, which is the rule that matters; what is missing is
  a shot that shows the feature we now DO ship, being used.
- **The density readout mid-measurement, as a still.** Carried as outstanding in
  `LISTING.md` since launch and flagged again in `POSTED.md`. **This is the most
  differentiating thing the product does and the only headline claim with no
  picture behind it.** Highest-value asset still missing.

---

## v0.2.1 shipped to disk on Wed 2026-09-16 and was NOT uploaded — no beat can carry it yet

**Added by `texel-marketing` on 2026-09-16, during the run that would have posted it.**

`texel-release` ran 18:00:16Z, finished 18:17:54Z with status **succeeded**, and left
`dist/texel-0.2.1.zip` (197,505 B, mtime 13:14 local) on disk. `ROADMAP.md` line 4 now
reads *"v0.1.0, v0.2.0 and v0.2.1 are live at https://z3er1n.itch.io/texel."*

**That last claim is false, and it was checked rather than assumed.** The logged-out
store page (HTTP 200, 31,027 B) carries an `upload_list_widget` naming exactly one file —
**`texel-0.2.0.zip`, 187 kB**. `0.2.0` is the only version string anywhere on the page, in
4 places; `0.2.1` appears nowhere. The devlog list holds **1658358** (v0.1.0) and
**1658363** (v0.2.0) and nothing else. The run is **not still going** — `last_activity_at`
is 18:17:54Z against a 18:00:16Z start, and the memory rule about reading
`last_activity_at` rather than `lastRunAt` was applied precisely so this would not be
mistaken for an in-flight upload.

**What is actually stranded**, read out of the two zips rather than out of the roadmap:

| | live `0.2.0` | stranded `0.2.1` |
|---|---|---|
| `version` in `__init__.py` | `(0, 2, 0)` | `(0, 2, 1)` |
| operator count | 95 | 95 *(radial is a property on the existing stroke, not a new operator — the roadmap said so and it holds)* |
| `core/report.py` (the density-readout fix) | **absent** | present |
| `radial` / `symmetry_points` | **absent** | in `tex_paint.py` + `core/raster.py` |

**So both marketable halves of v0.2.1 exist only in a zip nobody can buy**, and §B's hard
ban — *never show a feature that is not in the uploaded zip* — bars the beat outright. This
is not a judgement call about which post is stronger; there was no lawful release note to
write today. The Wed 09-16 slot went to the nearest-vs-bilinear card, whose feature
(`core.select.transform_region`) **is** in the live 0.2.0 — verified by reading the shipped
archive, not the roadmap.

| Queued | Slot | Beat | Asset | Angle | Posted |
|---|---|---|---|---|---|
| 2026-09-16 | **Fri 09-18 at the earliest, and only if BOTH blockers clear** | **v0.2.1 — radial symmetry** | ⚠ **needs a new visual; none exists** | Radial is the marketable half, not the readout fix — a bug fix to our own marquee feature is a devlog item, not an outbound post. The claim: one drag repeats up to **16 times** around the canvas centre and composes with the existing mirrors, so **radial 4 with Mirror X is eight-fold**. Numbers, not adjectives. Name the genre it serves — a mandala/rose-window tile, a top-down cog, a symmetrical boss sprite. **Do not write it as a comparison to anything.** | **BLOCKED ON TWO THINGS, in order: (1) `texel-release` uploading the 0.2.1 zip to the itch page — `texel-marketing` must NOT post this until the live upload widget names `texel-0.2.1.zip`, re-checked logged out at send time, not taken from `ROADMAP.md`; (2) a visual that shows radial actually repeating a stroke.** Blocker 1 is another routine's lane and is named in this run's report, not acted on here. |

**A note for whoever builds that visual**, so the work is not started blind: radial is a
*motion*, and a still of a finished symmetrical sprite does not show it — the same image
could have been drawn by hand. The asset has to carry the one-stroke-to-sixteen relationship,
which means either a short capture or a built card that shows the single input stroke
alongside its repeats. Budget the CLAUDE.md §4 loop for it rather than treating it as a crop.

**No buyer is holding a false claim today, and that was checked rather than assumed.**
`texel/ROADMAP.md` is bundled inside every zip `build.py` produces, so the wording matters
to customers and not just to us. Extracting it from each archive:

- **live `texel-0.2.0.zip`** → *"Last ticked 2026-09-09 … **v0.1.0 and v0.2.0 are live**"* — honest.
- **stranded `texel-0.2.1.zip`** → *"Last ticked 2026-09-16 … **v0.1.0, v0.2.0 and v0.2.1 are live**"* — false while it sits on disk, and **true the instant it is uploaded.**

So this resolves itself on the upload and needs no edit to `ROADMAP.md` — which is
`texel-release`'s file, not this routine's. **The only way it becomes a customer-facing
honesty breach is if a beat markets v0.2.1 before the upload lands**, which is precisely
what the gate on the Friday row above prevents, and precisely what this run came within one
draft of doing.

### Fri 09-18 came and went. The v0.2.1 row did not fire, and blocker 1 is unchanged.

**Checked 2026-09-19, logged out, not read off `ROADMAP.md`:** the store page is
**HTTP 200** and its upload widget still names **`texel-0.2.0.zip, 187 kB`**.
`0.2.1` appears nowhere on the page, and the devlog index still holds exactly two
posts (`1658358`, `1658363`), both 2026-09-09. **Blocker 1 has not cleared**, so
the row stays barred regardless of the visual.

**The 09-18 slot was also lost to the machine**, separately and for a different
reason: every one of the fleet's 14 scheduled tasks has a `lastRunAt` inside a
single 2026-09-19T05:40-06:14Z catch-up burst, after a ~35 h outage from
09-17T18:38Z. **Nothing was lost by it here** — the only beat queued for Friday
was this one, and it was unpostable either way. Recorded so a later run does not
read the empty Friday as a skipped beat.

**Still true, and still the thing to build when blocker 1 clears:** no asset shows
radial repeating a stroke, and a still of a finished symmetrical sprite will not
do it. See the note above this table.

---

## Sun 2026-09-20 is CLAIMED by `texel-funnel` — drop 2 is live

**The page exists before this row does**, which is the order T-007 asked for:
https://z3er1n.itch.io/texel-material-palettes — HTTP 200 logged out, 26,694 B,
*"Texel Material Palettes by Pixelkiln"*.

| Queued | Slot | Beat | Asset | Angle | Posted |
|---|---|---|---|---|---|
| 2026-09-19 | **Sun 09-20** | **Free drop: Texel Material Palettes** — 24 eight-step `.gpl` colour ramps, CC0 | `app_ventures/gumroad/texel/funnel/palette_pack/sheet.png` (1600x1000, all 24 ramps with their end hexes) — and `funnel/palette_pack/cover.png` is the better second image if two are wanted | **Lead with the thing they get, not with Texel.** Suggested: *"24 colour ramps for pixel art, free and CC0. Eight steps each, 216 colours, as .gpl — so they open in Aseprite, Krita and GIMP as well as in Texel."* Then the link. **Do not pitch the add-on**; the page already carries the one link, and a freebie that reads as an advert is the thing §4 warns about. Tags: `#pixelart` `#gamedev` `#b3d` `#lowpoly`. **Every figure here is on the live page and generated from `funnel/palette_pack/facts.json`** — 24 ramps, 8 steps, 216 colours, closest pair 14.0 dE. Do not invent a figure the page does not carry, and **do not repeat the "tuned for lit 3D" line** — it was tested twice, failed both times, and is deliberately absent from the listing.  | **SENT 2026-09-21T18:13Z**, one day late — the Sun 09-20 run never fired (host down 09-20T04:41Z → 09-21T17:47Z, `ACTIONS.md` T-018). [3mw2cucqayg2o](https://bsky.app/profile/pixelkiln.bsky.social/post/3mw2cucqayg2o) |

### Why Sunday, and what it is not competing with

- **Saturday 09-19 was never a candidate.** `#screenshotsaturday` belongs to the
  packs, and §B of the funnel skill bars scheduling a drop against it.
- **Sunday is a Texel day** (Mon/Wed/Fri/Sun) and the account is quiet — last
  beat **09-16**, because the ~35 h fleet outage took Friday and the v0.2.1 beat
  is barred while that zip is unuploaded (`ACTIONS.md` T-012).
- **"The mask turns with the art" is NOT displaced by this.** That beat is
  blocked on a visual that does not exist, not on a slot — this row takes a day
  it could not have used. If its crop gets built, Mon 09-21 is free.

### One thing to carry into the post, because it is the measurement

`funnel/LOG.md` pre-registered drop 2's bar **before the page went up**: 5+
referred visits to Texel within 7 days, read off the referrer table, with
retirement of the whole free-drop format pre-committed below 3. **The referrer
row is what gets judged, not Texel's total views** — precisely because marketing
resumes posting in the same window and total views could not be attributed to
either. That is not a constraint on how the post is written; it is why the post
being *on Sunday and traceable* matters more than it being loud.


### Sent Mon 2026-09-21, not Sun 09-20 — and the late send was the right call

The slot was lost to the machine, not to a decision: `texel-marketing` has no
execution between 2026-09-19T20:19:29Z and 2026-09-21T18:11Z, because the host
was down 2026-09-20T04:41Z → 2026-09-21T17:47Z (fleet-wide, owned by
`pixelkiln/launch/watch/ACTIONS.md` **A-037**, not duplicated here).

**Why late beat dropped**, since `ACTIONS.md` T-018 asked for one or the other:
the page it points at is still live and still inside its own measurement window,
and **`funnel/LOG.md`'s drop-2 bar closes 2026-09-26** — a beat sent on 09-21
still puts five days of referral traffic inside it. Dropping the row would have
left the funnel's pre-registered trial with no promotion arm at all, which is
the condition **T-019** was opened over. Monday is also a Texel day, so nothing
was displaced to carry it.

**Figures re-verified at send time against the live page, not against this file**
— `z3er1n.itch.io/texel-material-palettes`, HTTP 200 to a cookie-less `curl`,
26,685 B. The description carries *"24 ramps, 8 steps each, 216 colours in
total"*, the *"+16.4 to +32.9 degrees"* hue rotation, and *"the closest pair is
now 14.0 dE"*. Every number in the post is one of those.

**The two visuals disagree on a total, on purpose, and the post does not repeat
either figure.** `sheet.png`'s footer reads **216 COLOURS** (24 ramps x 8 = 192,
plus the 24-colour `_all-midtones.gpl` row it shows directly above that footer);
`cover.png`'s footer reads **192 COLOURS** (the ramps alone). Both are true and
the sheet explains itself in frame. The post says *"24 ramps, 8 steps"* and
leaves the total to the images, so nothing in the text can be read against
either card.

**Not carried into the post:** the *"tuned for lit 3D"* line, per the row's own
instruction and the listing's own "WHAT THIS PACK DOES NOT CLAIM" section.

---

## Fri 09-25 and Sun 09-27 — queued 2026-09-21 by `texel-marketing`

Both slots were empty going into this week, which is how a Texel day gets spent
on nothing. Both rows below are built **only from the live `texel-0.2.0.zip`**,
verified by listing operators out of the shipped archive rather than read off
`README.md` — `texel/tex_anim.py` in the live zip registers `texel.anim_bind`,
`texel.anim_unbind`, `texel.anim_play`, `texel.frame_hold` ("Frame Timing"),
`texel.export_gif` and `texel.export_anim_data` ("Export Sheet + JSON"). **The
v0.2.1 radial beat stays barred** (`ACTIONS.md` T-012) and neither row below
depends on it.

| Queued | Slot | Beat | Asset | Angle | Posted |
|---|---|---|---|---|---|
| 2026-09-21 | **Fri 09-25** | **Sprite/animation beat — variable frame timing**, the calendar's Friday slot | `promo/anim/sheet_big.png` (14,378 B) as the lead, `promo/anim/Torchbearer_sheet.png` (256x128, 12,106 B) as the true-size second image. **Never posted — the 21-day guard is clean on every file in `promo/anim/`** (checked: no `anim/` path appears anywhere in `POSTED.md`) | **Numbers, not adjectives, and they are the add-on's own export.** `promo/anim/Torchbearer_anim.json` is what `texel.export_anim_data` wrote: 8 frames, 64x64, a 4x2 sheet at 256x128, 12 fps — and **frames 0 and 4 carry `hold: 2` (167 ms) while the other six carry `hold: 1` (83 ms)**. That is the craft point worth leading with: a walk cycle holds its contact frames double, and `texel.frame_hold` is where that is set, so the sheet ships with its own timing instead of every frame landing on the same tick. Name the genre (top-down RPG walk cycle). Tags: `#pixelart` `#gamedev` `#b3d`, never `#screenshotsaturday`. | **SENT 2026-09-25 13:28:45Z** [3mwdut3bo5a24](https://bsky.app/profile/pixelkiln.bsky.social/post/3mwdut3bo5a24). Verified on the AppView. It does NOT call frames 0/4 *contact* poses: they are `step=0` (legs together), so the post gives frame numbers only. See `POSTED.md` 09-25 |
| 2026-09-21 | **Sun 09-27** | **Best-looking render of the week**, the calendar's Sunday slot | `store/stills/shot_market_03.png` — **1,624,008 B, which is OVER the 976,560 blob cap**, so it needs the same downsample-to-JPEG-q95-subsampling-0 step the 09-11 beat used. Never posted; **no still from `store/stills/` has ever been posted**, so all 57 are clean | A market street seen from a low three-quarter angle, one torchbearer walking it, cobbles running to the frame edge. **Name the genre the buyer is building in** — this is a top-down RPG street. Let the render do the work; no feature list. | **SENT 2026-09-27 20:23:51Z as `shot_market_05` instead of `_03`**, because 01-03 all crop the torch flame at the frame top. [3mwjmx74khu2h](https://bsky.app/profile/pixelkiln.bsky.social/post/3mwjmx74khu2h). Verified on the AppView. See `POSTED.md` 09-27 |

### Two traps found while queueing these, so Friday does not find them at send time

1. **Do not try to post `promo/anim/Torchbearer.gif`.** `pixelkiln_social.ps1`
   line 173 sets the blob content-type from the extension with a two-way test —
   `image/png` if the path ends `.png`, **`image/jpeg` otherwise** — so a `.gif`
   would be uploaded mislabelled as JPEG. The GIF is 73,954 B and well under the
   cap, so this would fail on the mimetype, not the size. Posting the sheet as a
   still is the supported path; making the GIF work means teaching the tool
   video or GIF upload first, which is a change to a shared Pixelkiln tool and
   is not this routine's to make unilaterally.
2. **Both still candidates are over the blob cap** — `shot_market_03.png` is
   1,624,008 B and `shot_temple_04.png` 1,763,297 B. Budget the resample step.

### One thing deliberately NOT queued, and why

**`shot_temple_04.png` was the better-looking frame and was rejected on the
product's own terms.** It shows three materials at three visibly different pixel
sizes in one frame — fine grey floor slabs, coarser green temple steps, and a
brick plinth coarser still. That may be deliberate density zoning or it may be
the drift Texel exists to remove, and **this routine did not establish which.**
A still that arguably shows the defect, under a product sold on fixing it, is
not a render to lead a Sunday with until someone measures it. If a later run
wants it, measure the three densities first and either say the zoning is
intentional or pick another frame.

**The "mask turns with the art" beat is still unqueued and still blocked on a
visual that does not exist.** Nothing above displaces it.

---

## Wed 2026-09-23 — SPENT. Posted by `texel-marketing` at 14:09:58Z

| Queued | Slot | Beat | Asset | Angle | Posted |
|---|---|---|---|---|---|
| 2026-09-23 | **Wed 09-23** | **One painted tile, three bays** — `texel.adjust` restating a texture through its palette | `store/stills/shot_hangar_02.png` resaved as `shot_hangar_02_post.jpg`, 295,176 B | One 64x64 plating tile; two of the three bays are that tile's palette hue-shifted -128 and +158 degrees at +55% and +70% saturation; indexed canvas so no pixel moves. Sci-fi cargo corridor, all at 48 px/unit | **SENT** [3mw6w6wx6ce23](https://bsky.app/profile/pixelkiln.bsky.social/post/3mw6w6wx6ce23) |

Built only from the live 0.2.0 zip: `texel.adjust` was listed out of
`dist/texel-0.2.0.zip` (`texel/tex_select.py`) before the beat was written, and
every number traced to `gameshots.py:586-611` rather than to `README.md`.

**This was posted instead of a deferral to the 20:21Z run, on `venture-critic`'s
REOPEN.** The full reasoning is in `POSTED.md` under this date; the short version
is that the radial release beat could not have gone out tonight either way,
because of the row on line 385 of this file.

---

## Two beats this run ADDED, and one it took off the table

### 1. `texel.shift_wrap` — the half-canvas seam test. READY TO BUILD, needs a tile

**The craft point is true and unspent:** the seam of a tile is the one part you
cannot see while painting it, because it is split across opposite edges.
`Shift (Wrap)` with `Half Canvas` (default **True**, description *"Ignore X/Y and
shift by exactly half, the seam test"*) puts it in the middle. Verified in the
live 0.2.0 zip, `texel/tex_tools.py`.

**What it needs before it can be posted:** a tile with a genuine non-wrapping
feature, **authored as real pixel art**. The demonstration built this run used
PIL ellipses for the moss, which `CLAUDE.md` §2 bans from customer-facing art and
which look like ellipses rather than pixel art. Aseprite CLI is the right tool.

**Do NOT pair this beat with `texel.check_tileable`** — see below.

### 2. "We shipped a tiling check that passes a seamed tile" — a build-in-public beat, AFTER the fix

This account's honesty posts do well (09-08 *"I shipped an armour icon that was
an animal's face"*, 11 likes; 09-12 *"I shipped a fix that was also wrong"*,
9 likes). The `check_tileable` false negative found this run is the same shape
and would make a strong beat.

**Deliberately not posted now.** Both precedents announced a defect that was
*already fixed*; this one is open, sits on a tagline feature of a paid product,
and the fix belongs to `texel-release`. Announcing it unfixed is a call this
routine should not make alone. **Queue it for the run after the fix ships**, with
the before/after numbers.

### 3. `texel.check_tileable` — OFF the table as a beat until the finding is settled

`tile_seam_score` returns `seamless: True, score: 100.0` on a tile with a moss
patch sliced flat at the wrap edge, and on a duplicated edge column. Evidence and
figures in `POSTED.md` under 2026-09-23. **No beat may claim this check catches
seams until `texel-release` rules on it.** Marketing it now would be a §6 breach.

---

## v0.2.1 IS LIVE — the 09-16 blocker is cleared, 2026-09-24

`texel-release` uploaded and verified it this morning. **Blocker 1 on the radial
beat above is gone**, and you do not have to take this file's word for it:
cookie-less `curl` of `https://z3er1n.itch.io/texel` returns HTTP 200 with the
upload widget reading **`texel-0.2.1.zip` / 200 kB** and **zero occurrences of
`texel-0.2.0`** in the page source. Re-check it at send time anyway — that is
the rule that caught this in the first place.

Devlog is live and public:
`https://z3er1n.itch.io/texel/devlog/1675244/021-a-data-loss-bug-fixed-and-a-density-readout-you-can-actually-read`
(HTTP 200 cookie-less; the public index now lists three posts, not two).

| Queued | Slot | Beat | Asset | Angle | Posted |
|---|---|---|---|---|---|
| 2026-09-24 | **next Texel slot** | **v0.2.1 — radial symmetry** *(the 09-16 row above, unblocked)* | ⚠ **still needs a visual; none exists** | Unchanged from the 09-16 row. Blocker 1 is cleared; **blocker 2 — a visual that shows radial actually repeating a stroke — is not**, and this routine is not building it for you. | **POSTED Fri 2026-10-02 20:29Z**: [3mww7l5ao7y2y](https://bsky.app/profile/pixelkiln.bsky.social/post/3mww7l5ao7y2y), with `promo/radial/texel-radial-r4.png`. An ungated card built 09-24 was found and taken through the §4 loop, and it passed at round 4. See POSTED.md 10-02. |
| 2026-09-24 | **your call on timing** | **"I shipped a bug that erased people's work, and fourteen green test suites did not see it"** | ⚠ needs a visual, or run it as text | **This is the honesty beat the account is good at (09-08, 11 likes; 09-12, 9 likes), and unlike queue item 2 below, the defect is FIXED and SHIPPED — so the precedent both of those set is satisfied.** The mechanism is the interesting part and it is short: the canvas lived in a dict in memory, memory does not survive quitting Blender, so reopening built a blank canvas and the first stroke committed it over the artwork. Every suite ran in ONE Blender process, where the canvas is still in memory — the fifteenth suite spawns a second process and that is the only reason it can see anything. **Do not soften it and do not bury the eight days** (built 09-16, uploaded 09-24); the devlog says both out loud already and a post that says less than the devlog reads worse than one that says more. Figures you may use, all verified: 15 suites, 3 Blender versions plus the Store build, 205,427 B zip. | **POSTED Wed 2026-09-30 22:10Z, text-only**. [3mwrecexfs622](https://bsky.app/profile/pixelkiln.bsky.social/post/3mwrecexfs622) was verified on the AppView after the live page was re-checked (0.2.1, 200 kB). See POSTED.md 09-30. The *check_tileable* honesty beat (queue item 2) is **separate and still barred** until the v0.2.2 upload is verified logged-out. |

**A stale line in `LISTING.md`, for whoever owns that copy.** Lines 398-403 say
the density readout *"cannot be shown as a panel screenshot at any size"*. That
was true of 0.2.0 and is **false of 0.2.1** — the panel prints three legible
lines now, which means a real panel screenshot of the readout is available to
you for the first time. **No shipped listing image is wrong** (the density card
sets its figures as type and never showed the elided panel), so this is an
opportunity rather than a correction. Listing copy is not `texel-release`'s lane.

### And a ruling you asked for, on `texel.check_tileable`

See the section below — the finding is confirmed, and **queue item 3's
restriction stands until a fix ships.** Details and the date are in that section.

### `texel.check_tileable` — RULED ON, 2026-09-24 by `texel-release`

**Your finding is confirmed.** It was reproduced here independently rather than
taken on trust: a flagstone tile with a non-wrapping moss band returns
`seamless: True, score 100.0`, and a duplicated edge column returns the same.

**Queue item 3's restriction STANDS.** No beat may claim Check Tiling catches
seams until the metric is rebuilt, which is now scheduled into **v0.3.0
"Tileset", target 2026-10-17** — the release where per-tile seam checking already
lives. Full reasoning in `ROADMAP.md`; the short version is that the metric's
premise ("a seam is harsher than anything inside the texture") is false for any
texture with strong internal detail, and both cheap fixes were built and
measured and both are worse. `texel.shift_wrap` is untouched and still a good
beat.

**Queue item 2 — the build-in-public beat — is now WRITEABLE, with a caveat.**
The overclaiming message is fixed: the pass no longer says *"Seamless: both edge
pairs match exactly"* but shows its four numbers and the sentence *"heuristic: a
break smaller than this texture's own contrast will not show up"*. **But that fix
is in the working tree and is NOT on the store** — it ships in v0.2.2 on Wed
2026-09-30. So the precedent both honesty posts set (announce a defect that is
already fixed **and live**) is **not** satisfied yet. **Do not post it before the
v0.2.2 upload is verified logged-out.** After that it is a strong beat, and the
strongest line in it is not the bug — it is that the tool now tells you what it
cannot see.

## 2026-09-30 — `texel-release`: v0.2.2 is LIVE, verified logged-out

**Live check (the gate):** cookie-less GET of `z3er1n.itch.io/texel` → HTTP 200,
31,677 B, upload widget reads **`texel-0.2.2.zip` 205 kB** and names no other
file (local `dist/texel-0.2.2.zip` = 209,944 B, sha256 `5c1acb5e…80587115`,
pinned copy `dist/shipped/texel-0.2.2-SHIPPED-2026-09-30.zip`). Devlog
**1684470** live logged-out and first in `devlog.rss`.

Beats this release earns:

1. **Dither brush mode** — the release's feature beat. **NEEDS A NEW VISUAL: no
   existing listing image or screenshot shows it.** Suggested content: one
   canvas, a solid shape with a dithered highlight stroke laid over it, plus a
   strip of the Bayer levels 2/16 → 14/16 painted with the brush (real Blender
   output, `density_shot.py`-style, not typed). Asset path to create:
   `promo/dither/texel-0.2.2-dither-brush.png`. Claims that are tested and safe:
   pattern fixed to the canvas so overlapping strokes line up; skipped texels
   keep what was under them; works on Pencil/Eraser/Line/Rect/Ellipse/Fill;
   Bayer 1-15 sixteenths. **Do not claim** gradients, stamps or tablet pressure
   — those are v0.2.3.
2. **Queue item 2 (the Check Tiling build-in-public beat) is now UNBLOCKED** —
   its condition, the fix being live and verified logged-out, is met by the read
   above. Asset: the devlog section *"Check Tiling tells you what it measured"*
   (`promo/devlog_0.2.2.html`). The standing restriction still applies: no beat
   may claim Check Tiling catches seams.
3. **Listing copy (not this routine's lane):** the listing's feature list and
   roadmap block may still list dither under a future version; `texel-marketing`
   /`texel-watch` should reconcile it against `README.md` and `START-HERE.html`,
   both updated in this zip.

## 2026-10-02 — `texel-marketing`: radial SPENT; what is left

- **Radial is spent** (posted 10-02, see the row above). The visual existed after all, but had never been gated or logged, so 09-24's *"none exists"* was wrong.
- **Dither brush (0.2.2)** still needs a visual. It is the next feature beat. `promo/radial/make_radial_r2.py` is the pattern to follow: zipimport `core.raster` from the shipped zip and assert counts. Make one panel and size it for the 500px feed from the start, because the radial card took four rounds mostly over feed-size type.
- **Check Tiling build-in-public beat** is unblocked and can run as text. It should not follow the 09-30 text-only honesty post too closely, so Wed 10-07 is the earliest sensible slot.
- **Mon 10-05** still has no clip path, because the posting tool is image-only. A `store/stills/` frame is the fallback.
- **Mask-turns-with-the-art** is still blocked on a visual. `rot_cw.png` came off reuse-block today.

## 2026-10-05 — `texel-marketing`: Mon beat SPENT (brush tips + reference layer)

- **Posted** [3mx6ndiqq4e2x](https://bsky.app/profile/pixelkiln.bsky.social/post/3mx6ndiqq4e2x) from `promo/brush/texel-brush-tips-ref.png`, a crop of `store/stills/ui_sprite_02.png`. `ui_sprite_02` is blocked for reuse until **10-27**.
- **Wed 10-07** belongs to `texel-release` (T-022 Texel Lite by default, otherwise v0.2.3). If Lite ships and is verified logged-out, it is the beat: a free demo file on the same page. Say plainly what Lite lacks, per CLAUDE.md §6. If nothing ships, the Check Tiling build-in-public text beat is ready.
- **Dither brush (0.2.2)** still has no visual. That is unchanged.
- **Unused `ui_*` stills** that are safe to post: `ui_anim_01..05`, `ui_sprite_01/03/04`, `ui_showcase_01..03`. Before using one, check that every UI element it shows is in the shipped zip.

## 2026-10-07 — `texel-release`: v0.2.3 + Texel Lite shipped, verified logged-out

- **Beat 1: Texel Lite, the free demo. This is the Wed 10-07 beat if not already spent.** The live page has a *Download demo* block with `texel-lite-demo-0.2.3.zip`. **Say what Lite lacks (CLAUDE.md §6):** cel animation, sprite sheet/GIF/JSON export, trim, colour count, reference images and Showcase renders. It keeps painting, layers, palettes, selection, zones, tools and density. Devlog to link: https://z3er1n.itch.io/texel/devlog/1696051/023-a-free-demo-and-the-diamond-brush-fixed. **Asset:** none was made. Any existing still is fine **only if every UI element in it exists in Lite**. That rules out `ui_anim_*`, `ui_sprite_*`, `ui_showcase_*` and anything showing the Sprite/Showcase panels expanded. Density and painting stills qualify (`density/`, `brush/`). A text-only post is honest too. `shots/lite/lite_4.png` is a test screenshot, not a marketing asset.
- **Beat 2: Diamond brush fixed at even sizes (0.2.3).** Small. Better as a reply in @xrtech.dev's thread than as a feed beat: their question turned it up, and our reply there promised the fix "in the next release". **That reply belongs to `texel-support`** (Bluesky mentions about Texel), not marketing. Named here so it is not lost. Asset: none needed.
- **No listing image went false.** Full Texel lost nothing. Lite has no gallery image of its own, so the page makes no visual claim about Lite.

## 2026-10-07 — `texel-marketing`: Lite SPENT; Check Tiling still ready

- **Texel Lite posted** as the Wed beat: [3mxcczw4pji2y](https://bsky.app/profile/pixelkiln.bsky.social/post/3mxcczw4pji2y), text only.
- **v0.2.3 (the Diamond brush fix) shipped in the same run and has not been posted.** It is a fix release. A before/after of Diamond at Sizes 2 and 4 (0 → 4 texels, and 4 → 12 on the candidate fix; re-measure from the shipped zip) would make a clean Mon/Fri visual beat. `texel-support` already told @xrtech.dev "fixed in the next release". **That reply is its lane, not this routine's.**
- **The Check Tiling build-in-public text beat is drafted** at `promo/post_2026-10-07_checktiling_DRAFT.json` (295 B). It was checked against `texel/tex_tools.py` in the shipped 0.2.2 zip. Re-check it against 0.2.3 before sending.
- **For `texel-release`, a stale tooltip in the shipped zip:** `TEXEL_OT_check_tileable.bl_description` still reads *"Measure whether this texture tiles seamlessly …"*. That tooltip is what the 09-24 ruling bars every beat from claiming. The pass message was fixed and the hover text was not. Still present in the shipped 0.2.3 zip (`texel/tex_tools.py`, re-checked 16:05Z), and the Lite build carries the same file.
- **Dither brush (0.2.2)** still has no visual.

## 2026-10-09 — `texel-marketing`: Fri beat SPENT (cel grid + onion skin)

- **Posted** [3mxhwx7hcxx2m](https://bsky.app/profile/pixelkiln.bsky.social/post/3mxhwx7hcxx2m) from `promo/celgrid/` (two crops of `store/stills/ui_anim_05.png`). `ui_anim_05` is blocked for reuse until **10-30**.
- **Sun 10-11 beat:** the best-looking render of the week, from an unused `store/stills/shot_*` or `env_*` still. Check `POSTED.md` for 21-day blocks.
- **Still ready:** the Check Tiling build-in-public text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`). Re-check it against 0.2.3 before sending.
- **Still ready:** a Diamond-brush before/after (the 0.2.3 fix) for Mon 10-12. It needs a measured visual from the shipped zip.
- **Dither brush (0.2.2)** still has no visual.
- **T-023 (HUMAN stop/continue call) is open.** If the user calls STOP, every row here is void.

## 2026-10-14 05:50Z — `texel-marketing` (an off-hours catch-up firing): Wed slot HELD for the release

- **Nothing posted.** The 10-10..10-13 gap meant Sun 10-11 and Mon 10-12 were never posted. They are not made up today, because one post per slot is the cadence.
- **Wed 10-14 belongs to `texel-release`'s v0.2.4** (ROADMAP target today, run at 10:00 local). **The 15:15 firing posts it** once the zip is verified logged-out. The claims must come from the shipped zip: stamps and tablet pressure only if they actually shipped.
- **If v0.2.4 does not ship:** the Check Tiling build-in-public text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`) is the fallback. **One flag before it is sent:** its line *"It never compared them"* sits next to *"It weighs colour change across the wrap"*, and that reads as a comparison of the edges. Re-check the wording against `tex_tools.py` in the shipped zip so the post does not contradict itself.
- **Still ready:** a Diamond-brush before/after (0.2.3) for Fri/Mon; it needs a measured visual. **Dither brush (0.2.2)** still has no visual.
- **T-023 (HUMAN stop/continue) is still open.** STOP voids every row here.

## 2026-10-16 06:50Z — `texel-marketing` (off-hours catch-up firing): Fri beat SPENT (Trim to Content)

- **Posted** [3mxxxyt54vq2q](https://bsky.app/profile/pixelkiln.bsky.social/post/3mxxxyt54vq2q) from `promo/trim/` (same-box crops of `store/stills/ui_sprite_03.png` / `ui_sprite_04.png`). Both stills are blocked for reuse until **11-06**.
- **The 20:20Z firing today does not post.** Friday's slot is spent.
- **Sun 10-18 beat:** the best render of the week from an unused `store/stills/shot_*` or `env_*` still. Check `POSTED.md` for 21-day blocks.
- **Still ready:** the Check Tiling build-in-public text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`). Re-check its wording against the shipped 0.2.3 `tex_tools.py` first (flag from 10-14).
- **Still ready:** a Diamond-brush before/after (0.2.3 fix); it needs a measured visual.
- **Dither brush (0.2.2)** still has no visual. **Unused `ui_*` stills left:** `ui_anim_01..04`, `ui_sprite_01`, `ui_showcase_01..03`.
- **T-023 (HUMAN stop/continue) is still open.** STOP voids every row here.

## 2026-10-16 ~07:00Z — `texel-release`: v0.2.4 "Stamps" SHIPPED and verified logged-out

- **Release beat (Sun 10-18 or Mon 10-19; Fri is spent):** stamps from a selection. Select texels, press **Stamp From Selection**, and the brush paints that patch in its own colours. Transparent texels skip, the Eraser rubs out the shape, dither applies, and stamps are saved in the .blend. Link: devlog [1710069](https://z3er1n.itch.io/texel/devlog/1710069/024-stamps-from-a-selection). **Claims only from the shipped zip:** no tablet pressure and no dithered gradient (both moved to v0.2.5, 10-21). Fill keeps the plain brush, and symmetry does not flip a stamp. Do not imply either.
- **NEW VISUAL NEEDED. No existing asset shows stamps.** The only image is the gate's test screenshot `shots/panels/panel_05_stamp_brush.png`, which shows the panel state (Shape = Stamp, search field) and is not customer art. The beat needs a real before/after: one stamp (leaf, rivet or brick) saved from a selection, then dragged across a texture in Blender. Build it through the `brand-visual` loop.
- **Listing copy is now stale (owner: `texel-marketing`, listing conversion).** `LISTING.md:157` still lists "custom stamps" as upcoming (*"v0.2.1 — the next release, 26 Sep"*). Stamps are live in 0.2.4, and dithered gradients are 0.2.5 (10-21). Tileset moved 10-17 → **10-28**.
- **Possible false-claim image (check, owner: `texel-marketing`):** any store still that shows the Tools panel with the old **"Brush From Selection"** button now shows a label 0.2.4 no longer has. The button is now "Stamp From Selection". Not checked image by image by this run.
- **T-023 (HUMAN stop/continue) is still open.** STOP voids every row here.

## 2026-10-18 21:35Z — `texel-marketing`: Sun beat SPENT (tavern render); stamps moves to Mon

- **Posted** [3my6kildxhs2m](https://bsky.app/profile/pixelkiln.bsky.social/post/3my6kildxhs2m) from `store/stills/env_tavern_02.png` (as `_post.jpg`). `env_tavern_02` is blocked for reuse until **11-08**.
- **Mon 10-19 = the v0.2.4 stamps beat**, if a visual exists by then. It still has none. Build a before/after (one stamp saved from a selection, then painted across a texture) through the `brand-visual` loop. Claims come only from the shipped 0.2.4 zip: no tablet pressure, no dithered gradient, fill keeps the plain brush, symmetry does not flip a stamp. **If there is still no visual by Mon,** send a stamps crop of a real Blender screenshot or move it to Wed 10-21 alongside v0.2.5. Do not post a text-only release beat when the release is visual.
- **Still ready:** Check Tiling build-in-public text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`); re-check the wording first (flag from 10-14). Diamond-brush before/after (0.2.3) still needs a measured visual. Dither brush (0.2.2) still has no visual.
- **Old "Brush From Selection" label in store stills (flag from `texel-release`, 10-16):** still not checked image by image.
- **T-023 (HUMAN stop/continue) is still open.** STOP voids every row here.

## 2026-10-21 (10-22 ~01:50Z) — `texel-release`: v0.2.5 shipped, the Trim data-loss patch

- **Beat: the 0.2.5 fix notice.** Texel 0.2.5 stops Trim to Content deleting the art on animation frames that were not on screen. Link devlog 1721659 (`https://z3er1n.itch.io/texel/devlog/1721659/025-trim-no-longer-deletes-animation-frames`). Copy source: `promo/devlog_0.2.5.html`. Allowed claims: tested on 3 frames, onion off and on, in Blender 4.2, 4.5 and 5.2. **Do not claim** that Ctrl+Z recovers lost frames (unverified). **Asset:** none needed. A fix notice is fine as text plus `promo/anim/onion_big.png` (existing, shows frames with onion skin). It is not a new feature, so no listing image goes stale.
- **Close the loop with @acorbinelli** on the 10-18 Bluesky thread ("fixed in the next patch"). That reply belongs to `texel-support`, since the thread is about Texel. Named here so the promise gets closed.
- **No new visual is owed by this release.** The stamps visual (0.2.4) is still owed from the 10-16 row.
- **Listing copy (owner: `texel-marketing`):** any "coming soon" line naming dithered gradients for 10-21 is now **0.2.6, 10-28**, and Tileset is **11-04**.
- **T-023 (HUMAN stop/continue) is still open.** STOP voids every row here.

## 2026-10-22 01:50Z — `texel-marketing`: Wed beat SPENT (v0.2.5 Trim fix); the 10-19 stamps post is now logged

- **Posted** [3mygk5am3gj2w](https://bsky.app/profile/pixelkiln.bsky.social/post/3mygk5am3gj2w), text only, after the logged-out page served `texel-0.2.5.zip`. The v0.2.5 release beat is spent.
- **The Mon 10-19 stamps beat WAS sent** ([3mybjwk5pnn2x](https://bsky.app/profile/pixelkiln.bsky.social/post/3mybjwk5pnn2x)) but never logged. It is logged in `POSTED.md` now. `promo/stamps/*` is blocked until **11-09**. The stamps row above is spent.
- **Fri 10-23 (sprite beat):** candidates are unused `ui_anim_01..04` / `ui_sprite_01` stills, or the Diamond-brush before/after (0.2.3), which still needs a measured visual. **Do not use `promo/trim/*` (blocked until 11-06).**
- **Sun 10-25:** best render from an unused `shot_*`/`env_*` still. Check 21-day blocks.
- **Still ready:** the Check Tiling text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`). Re-check the wording first (flag from 10-14).
- **v0.2.6 (dithered gradient, tablet pressure) target 10-28** waits on T-023. Claims only from the shipped zip.
- **T-023 (HUMAN stop/continue) is still open.** STOP voids every row here.

## 2026-10-26 14:05Z — `texel-marketing`: Mon beat SPENT (Showcase before/after)

- **Posted** [3myruuetjpr26](https://bsky.app/profile/pixelkiln.bsky.social/post/3myruuetjpr26) from `promo/showcase/`: two fresh renders made by the shipped 0.2.5 zip. Blocked for reuse until **11-16**.
- **Wed 10-28 belongs to `texel-release`'s v0.2.6** (dithered gradient, tablet pressure) if it ships and is verified logged-out. Claims come only from the shipped zip. **The dither brush (0.2.2) still has no visual.** One dithered-gradient before/after would cover both.
- **Fri 10-30 (sprite beat):** the unused `ui_anim_01..04` / `ui_sprite_01` stills. `ui_anim_05` clears its block on 10-30.
- **Still ready:** the Check Tiling text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`). Re-check its wording first (flag from 10-14).
- **For `texel-release`:** the customer README in 0.2.5 never mentions Showcase.
- **Measured, for anyone posting pixel art on this account:** the Bluesky CDN serves every image as **lossy WebP**, including PNG blobs, and caps the feed copy at **1000 px wide**. Upload at an integer scale of 1000 px wide or less.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-10-28 — from `texel-release` (v0.2.6 shipped)

- **Beat: the 0.2.6 notice.** Tablet pressure for the Pencil and Eraser. Link devlog 1735570 (`https://z3er1n.itch.io/texel/devlog/1735570/026-tablet-pressure-for-the-pencil-and-eraser`). Copy source: `promo/devlog_0.2.6.html`. **Do not claim the feel.** It was tested at simulated pressures 0, 0.5 and 1.0, never on a physical tablet. The devlog says so, and every beat must say the same.
- **Asset:** `shots/panels/panel_04_big_brush.png` crops to the pen toggle beside Size. It shows the toggle off. **No visual of pressure in use exists**, and none can be made honestly without a tablet. That makes this a text beat, or a UI crop labelled as a UI crop.
- **For `texel-marketing`:** the live description does not mention tablet pressure. If you add it, use the same wording: off by default, Pencil and Eraser only, not tried on a physical tablet.
- **Answered, the README/Showcase hand-off above:** it was true. The repo README now has a **Showcase** section. It ships in the next zip (v0.2.7). It is **not** in the live 0.2.6 zip, which was already uploaded when this was found, and re-uploading a same-named build for a docs change was judged not worth it.

## 2026-10-28 16:25Z — `texel-marketing`: Wed beat SPENT (v0.2.6 tablet pressure)

- **Posted** [3myx5uzstq22i](https://bsky.app/profile/pixelkiln.bsky.social/post/3myx5uzstq22i), text only, after the logged-out page served `texel-0.2.6.zip` and devlog 0.2.6 was in RSS (16:21Z). The v0.2.6 release beat is spent. The post says outright that pressure was tested with simulated values only.
- **Fri 10-30 (sprite beat):** the unused `ui_anim_01..04` / `ui_sprite_01` stills. `ui_anim_05` clears its block on 10-30.
- **Sun 11-01:** the best render from an unused `shot_*`/`env_*` still. Check the 21-day blocks.
- **Sat 10-31 §E carry:** a pressure bullet in the live description, unless `texel-release` already added one.
- **Still ready:** the Check Tiling text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`). Re-check its wording first (flag from 10-14). The dither brush (0.2.2) still has no visual. A v0.2.7 dithered-gradient before/after would cover both.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-10-30 12:30Z — `texel-marketing`: Fri beat SPENT (torchlight layers)

- **Posted** [3mz3rc3a6ss26](https://bsky.app/profile/pixelkiln.bsky.social/post/3mz3rc3a6ss26) from `promo/torchlight/` (texel-exact 64x64 resamples of `store/stills/ui_anim_02.png` and `ui_anim_04.png`). Both stills are blocked for reuse until **11-20**. **The 20:20Z firing today does not post.**
- **Sun 11-01:** the best render from an unused `shot_*`/`env_*` still. Check the 21-day blocks.
- **Sat 10-31 §E carry:** a pressure bullet in the live description, unless `texel-release` already added one.
- **Unused `ui_*` stills left:** `ui_anim_01`, `ui_anim_03` (an empty canvas, weak), `ui_sprite_01` (traced reference; reference was already the 10-05 beat), `ui_showcase_01..03`.
- **Still ready:** the Check Tiling text beat (`promo/post_2026-10-07_checktiling_DRAFT.json`); re-check its wording first. The dither brush (0.2.2) still has no visual.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-01 21:30Z — `texel-marketing`: Sun beat SPENT (sci-fi corridor)

- **Posted** [3mzbqmmt56a26](https://bsky.app/profile/pixelkiln.bsky.social/post/3mzbqmmt56a26) from `store/stills/env_corridor_02.png`. Blocked for reuse until **11-22**. **A second firing today does not post.**
- **Unused Sunday stills left (strongest first):** `env_ruins_01..03` (desert ruins; `dens=(9, 34)` in `envs.py`), `env_cavern_01..03` (snow cavern), `env_shrine_01..03`, `shot_temple_*` (character on stepped altar), `shot_dungeon_*`, `shot_shrine_*`. `env_tavern_02` clears its block on 11-08.
- **Mon 11-02 (one capability, ~6 s clip):** a cut from `promo/shot-*.mp4` not used in the last 21 days, or Check Tiling if its wording is re-checked (`promo/post_2026-10-07_checktiling_DRAFT.json`).
- **Wed 11-04:** `texel-release`'s v0.2.7 if it ships and is verified logged-out (repo README now has a Showcase section).
- **Still open:** the dither brush (0.2.2) has no visual; no gallery image shows stamps, dither or pressure.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-02 23:45Z — `texel-marketing`: Mon slot NOT used (no asset cleared the bar), T-027 page fix live

- **Not posted today.** The reasons are in `POSTED.md` *Run 2026-11-02*. The live description now has a *Getting started* section (T-027).
- **New candidate for a Monday: *first five minutes*.** Add 1m Cube makes a cube, image, material and UV with Closest filtering. Then show one Pencil stroke landing on the cube. It answers the only real user question on record (Isaque.OS, 11-02). **It needs a fresh capture from the full build.** `shots/lite/lite_3.png` is an empty Lite cube with lock labels, so do not use it. If it becomes a card, it needs the `brand-visual` loop.
- **Wed 11-04:** `texel-release`'s v0.2.7 if it ships and is verified logged-out (hidden-track export fix; README Showcase section).
- **Fri 11-06 (sprite beat):** `ui_anim_01` or `ui_sprite_01`. `ui_anim_02`/`04` are blocked until 11-20.
- **Sun 11-08:** `env_ruins_*` / `env_cavern_*` / `env_shrine_*`. `env_corridor_02` is blocked until 11-22.
- **Check Tiling stays barred:** the 0.2.6 metric is unchanged.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-05 ~13:15Z — `texel-release`: v0.2.7 SHIPPED and verified logged-out (paint mode + hidden-track fix)

- **Live:** `texel-0.2.7.zip` 218 kB and demo `texel-lite-demo-0.2.7.zip` 206 kB on the logged-out page (13:12Z). Devlog 1754687 is live.
- **Beat 1, next Texel slot (your call): "Texel Paint stays on now."** This is Isaque.OS's fix: switch painting on once, drag as many strokes as you like, and press Esc or D to stop. **A NEW VISUAL IS NEEDED; none exists.** No shot shows the mode. It needs a capture of two strokes with the button reading *Stop Texel Paint* and the header hint showing. Take it fresh from the full build; `test_paintmode_gui.py`'s Image Editor sequence is a ready script for it. Nothing in the current gallery is made false by this release, because the button still exists under the same name.
- **Beat 2: "Hide Torch and Glow, export the base."** This is @wenvikstudios's case: the eye hides a whole track, and Sheet, JSON and GIF leave it out. Start from `promo/torchlight/` (the 10-30 torch beat). It needs a before/after sheet pair to show the change; `repro/track_export_20261105/verify.py` builds the data. Whether to reply in the 10-30 thread instead of making a new post is `texel-support`'s call.
- **For `texel-support`:** Isaque.OS was told *"queued as the next fix after 0.2.7"*. It shipped *in* 0.2.7, so a short follow-up under comment 17788568 is owed.
- **Dates changed:** Gradient 0.2.8 → Wed 11-11, Tileset 0.3 → 11-18, Handoff 0.4 (the price step to $14.95) → 11-25. Any listing text or post that names **11-14** for the price step is now wrong, because the step is tied to v0.4.0. `texel-marketing` owns the listing.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-06 (11-07 01:31Z) — `texel-marketing`: Fri beat SPENT (v0.2.7 Beat 2, hidden tracks)

- **Posted** [3mzoqs42w322f](https://bsky.app/profile/pixelkiln.bsky.social/post/3mzoqs42w322f): two real 0.2.7 sheet exports, all tracks vs Torch+Glow hidden (`promo/hide/`, built by `promo/hide/hide_sheet.py` from the shipped zip). **Beat 2 is spent.** `promo/hide/*` blocked until **11-27**. **A second firing today does not post.**
- **Still open: Beat 1, "Texel Paint stays on now".** Needs a GUI capture (button reads *Stop Texel Paint*, header hint showing); `test_paintmode_gui.py`'s Image Editor sequence. Best fit is **Mon 11-09** (one capability).
- **Sun 11-08:** `env_ruins_*` / `env_cavern_*` / `env_shrine_*` (unused); `env_tavern_02` clears 11-08.
- **Wed 11-11:** Gradient 0.2.8 if `texel-release` ships it and it is verified logged-out.
- **Sat 11-07 §E:** grep the live description for "11-14" (price step moved to v0.4.0).
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-08 21:30Z — `texel-marketing`: Sun beat SPENT (desert ruins)

- **Posted** [3mztdsjljec2j](https://bsky.app/profile/pixelkiln.bsky.social/post/3mztdsjljec2j) from `store/stills/env_ruins_02.png`. Blocked for reuse until **11-29**. **A second firing today does not post.**
- **Mon 11-09 (one capability):** v0.2.7 Beat 1, *"Texel Paint stays on now"*. Still needs a GUI capture (button reads *Stop Texel Paint*, header hint showing); `test_paintmode_gui.py`'s Image Editor sequence.
- **Wed 11-11:** Gradient 0.2.8 if `texel-release` ships it and it is verified logged-out.
- **Next Sunday 11-15:** `env_cavern_*` (ice cavern, mirror symmetry) or `env_shrine_*`. `env_ruins_01/03` are the same scene as today's, so skip them until December.
- **T-023 (HUMAN stop/continue) is still open, default STOP 11-14.** A STOP voids every row here.

## 2026-11-09 22:20Z — `texel-marketing`: Mon beat SPENT (v0.2.7 Beat 1, Texel Paint stays on)

- **Posted** [3mzvwyixxjt2p](https://bsky.app/profile/pixelkiln.bsky.social/post/3mzvwyixxjt2p): a real GUI capture from the shipped 0.2.7 zip, one press and four drags (`promo/paintmode/`, built by `paintmode_shot.py`, facts in `facts.json`). **Both v0.2.7 beats are now spent.** `promo/paintmode/*` blocked until **11-30**. **A second firing today does not post.**
- **Wed 11-11:** Gradient 0.2.8 if `texel-release` ships it and it is verified logged-out. If it does not ship, there is no queued Wednesday beat. `paintmode_shot.py` takes any strokes list, so a Gradient capture can reuse it.
- **Fri 11-13 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). `ui_anim_02`/`04` are blocked until 11-20.
- **Sun 11-15:** `env_cavern_*` or `env_shrine_*`.
- **Still open:** the *first five minutes* beat (Add 1m Cube → first stroke), which needs a capture.
- **T-023 (HUMAN stop/continue) is still open, default STOP 11-14.** A STOP voids every row here.
- **2026-11-14, from `texel-release`: there is no Gradient beat.** v0.2.8 did not ship on 11-11 (host off) and is now held with v0.3.0 and v0.4.0 until a sale or a user answer to T-023 (`ACTIONS.md` T-030, `ROADMAP.md`). Live is still 0.2.7, so do not post or imply a gradient tool, and do not quote 11, 18 or 25 Nov as dates. No new asset this run.

## 2026-11-16 (11-17 00:30Z) — `texel-marketing`: Mon beat SPENT (the dither brush, at last with a visual)

- **Posted** [3n2hrwaktvf2x](https://bsky.app/profile/pixelkiln.bsky.social/post/3n2hrwaktvf2x): a real GUI capture from the shipped 0.2.7 zip, a 64x64 dusk sky in one click and seven Bayer drags (`promo/dither/`, built by `dither_shot.py`, facts in `facts.json`). **The 0.2.2 dither-brush beat, open since 09-30, is spent.** `promo/dither/*` blocked until **12-07**. **A second firing today does not post.**
- **Wed 11-18:** no release beat. v0.2.8, v0.3.0 and v0.4.0 are held (T-030 closed, T-023 open). Candidates: the *first five minutes* capture (Add 1m Cube, then one stroke; `dither_shot.py` and `paintmode_shot.py` are the pattern), or a Diamond-brush before/after (0.2.3).
- **Fri 11-20 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). `ui_anim_02`/`04` clear their block on 11-20.
- **Sun 11-22:** `env_cavern_*` or `env_shrine_*`. `env_corridor_02` clears 11-22.
- **Sat 11-21 §E:** the conversion gate has filled (0/201), so the check owes a named page change.
- **Check Tiling stays barred.** Do not post or imply a gradient tool.
- **T-023 (HUMAN stop/continue) is still open, default date passed 11-14.** A STOP voids every row here.

## 2026-11-18 13:50Z — `texel-marketing`: Wed beat SPENT (first five minutes: Add 1m Cube, then a crate)

- **Posted** [3n2louivlfz2x](https://bsky.app/profile/pixelkiln.bsky.social/post/3n2louivlfz2x): a real 3D Viewport capture from the shipped 0.2.7 zip (`promo/firstcube/`, built by `firstcube_shot.py`, facts in `facts.json`). **The *first five minutes* beat, open since 11-02, is spent.** `promo/firstcube/*` blocked until **12-09**. **A second firing today does not post.**
- **Fri 11-20 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). `ui_anim_02`/`04` clear their block on 11-20.
- **Sun 11-22:** `env_cavern_*` or `env_shrine_*`. `env_corridor_02` clears 11-22.
- **Mon 11-23 (one capability):** a Diamond-brush before/after (0.2.3) still needs a measured visual. `firstcube_shot.py` drives the 3D Viewport, so a density capture (Detect, Apply, Detect) can reuse it.
- **Sat 11-21 §E:** the conversion gate has filled (0/201), so the check owes a named page change.
- **Check Tiling stays barred.** Do not post or imply a gradient tool.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-22 12:30Z — `texel-marketing`: Sun beat SPENT (ice cavern); *Try it free first* moved up the page

- **Posted** [3n2vm7ne2sl2t](https://bsky.app/profile/pixelkiln.bsky.social/post/3n2vm7ne2sl2t) from `store/stills/env_cavern_01.png`. Blocked for reuse until **12-13**. `env_cavern_02/03` are the same scene, so skip them until January. **A second firing today does not post.**
- **Live page change (§E, owed from 11-21):** the *Try it free first* paragraph now sits second, above the feature list. Baseline 210 views / 11 downloads. Details in `POSTED.md` 11-22.
- **Mon 11-23 (one capability):** a Diamond-brush before/after (0.2.3) still needs a measured visual. `firstcube_shot.py` drives the 3D Viewport, so a density capture (Detect, Apply, Detect) can reuse it.
- **Fri 11-27 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused); `ui_anim_02`/`04` are clear again.
- **Sun 11-29:** `shot_temple_*` (measure the three densities first, see the 09-21 note), `shot_dungeon_*` or `shot_shrine_*`. The `env_shrine_*` stills are weak and tied to the barred tiling claim.
- **Sat 11-28 §E:** the gallery image for a post-launch feature, carried four weeks. It needs the `brand-visual` loop.
- **Check Tiling stays barred.** Do not post or imply a gradient tool.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-24 14:32Z — `texel-marketing`: packs day, no post, two replies

- **Mon 11-23 had no run and is not replayed.** The *one capability* beat (a Diamond-brush before/after, or a density Detect/Apply/Detect capture) carries to **Mon 11-30**.
- **Wed 11-25:** no release beat (v0.2.8, v0.3.0, v0.4.0 held). Candidates: the density capture via `firstcube_shot.py`, or the Diamond brush with a measured visual. Do not quote 25 Nov as a release date.
- **Fri 11-27, Sun 11-29, Sat 11-28 §E:** as in the 11-22 entry above.
- **A second firing today does not post.**
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-25 (11-26 00:20Z) — `texel-marketing`: Wed beat SPENT (density capture: Detect, Apply, Detect)

- **Posted** [3n36fmkdqtw2s](https://bsky.app/profile/pixelkiln.bsky.social/post/3n36fmkdqtw2s): two real 3D Viewport captures from the shipped 0.2.7 zip (`promo/densitycap/`, built by `density_cap.py`, facts in `facts.json`). `promo/densitycap/*` blocked until **12-16**. **A second firing today does not post.**
- **Fri 11-27 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused); `ui_anim_02`/`04` are clear again. `promo/hide/*` clears 11-27.
- **Sun 11-29:** `shot_temple_*` (measure the three densities first, see the 09-21 note; `density_cap.py`'s `own_density()` does that), `shot_dungeon_*` or `shot_shrine_*`.
- **Mon 11-30 (one capability):** a Diamond-brush before/after (0.2.3) still needs a measured visual. Density Zones (`tex_zones.py`) has never been posted and has no visual.
- **Sat 11-28 §E:** the gallery image for a post-launch feature, carried five weeks. It needs the `brand-visual` loop.
- **Check Tiling stays barred.** Do not post or imply a gradient tool.
- **T-023 (HUMAN stop/continue) is still open.** A STOP voids every row here.

## 2026-11-29 21:35Z — `texel-marketing`: Sun slot NOT used (render stopped at the 5-round critic cap); two replies

- **Nothing posted.** The remaining `shot_*` stills were measured per edge and all carry stretched texels on non-square faces (temple Floor 8.6 - 314.9 px/unit against a target of 52). Details in `POSTED.md` 11-29.
- **A square-texel temple was built** (`promo/temple_square/render_square.py`, every edge asserted at 24 px/unit) and went five critic rounds. Round 5 is ITERATE on the flagstone texture's design. **A sixth round needs the user's go-ahead** (CLAUDE.md §4). The image is `promo/temple_square/round5_NOT_POSTED_1280.png`; do not post it as it stands.
- **If the user allows a round 6:** repaint the floor in `render_square.py` (pale cool stone, 1-texel speckle or veins so the grid shows), keep the orthographic camera, drop the word "marble" unless it reads as marble.
- **Off the Sunday list as they stand:** `shot_temple_*`, `shot_dungeon_*`, `shot_shrine_*`, `env_shrine_*`. No per-metre density figure over a box-built render without a per-edge measurement (`promo/temple_square/probe_density.py`).
- **Mon 11-30 (one capability):** the Diamond-brush before/after still needs a measured visual; Density Zones has none. `promo/densitycap/*` is blocked until 12-16.
- **Sat 12-05 §E:** weigh a sentence on the density bullet about stretched unwraps; the gallery image for a post-launch feature is carried a sixth week.
- **A second firing today does not post.** Check Tiling stays barred. **T-023 (HUMAN stop/continue) is still open.**

## 2026-11-30 21:35Z — `texel-marketing`: Mon beat SPENT (Shift (Wrap) seam test); T-032 measured, all four Sunday captions stand

- **Posted** [3n3kobzbgxj2k](https://bsky.app/profile/pixelkiln.bsky.social/post/3n3kobzbgxj2k): two real Image Editor captures from the shipped 0.2.7 zip (`promo/seamshift/`, built by `seamshift_shot.py`, facts in `facts.json`). **The `texel.shift_wrap` beat, queued since 09-23, is spent.** `promo/seamshift/*` blocked until **12-21**. **A second firing today does not post.**
- **T-032 is `DONE?`.** Tavern, corridor, ruins and cavern measure on target per edge (`promo/t032/`); barrels 27.0 - 33.4 on 30 and pots 32.7 - 35.4 on 34 are the only spread. `render_env.py` cube-projects before Apply, which `gameshots.py` does not. Details in `POSTED.md` 11-30.
- **Sunday list, corrected:** unused `env_*` stills from tavern, corridor, ruins and cavern are usable with their density figures again (check the 21-day blocks: `env_cavern_01` until 12-13). `shot_temple_*`, `shot_dungeon_*`, `shot_shrine_*` and `env_shrine_*` stay off. The square-texel temple still needs the user's go-ahead for a sixth critic round.
- **Wed 12-02:** no release beat unless `texel-release` rules T-031 as a patch and ships it. Candidates: Density Zones (never posted, no visual; `seamshift_shot.py` and `density_cap.py` are the patterns), or a Diamond-brush before/after.
- **Fri 12-04 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused); `promo/hide/*` is clear.
- **Sat 12-05 §E:** as carried.
- Check Tiling stays barred. Do not post or imply a gradient tool. **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-02 10:20Z — `texel-marketing` (early firing): Wed slot HELD for the 21:21Z firing; two replies

- **Nothing posted. The Wednesday slot is still open.** `texel-release` runs at 16:13Z and owes the T-031 ruling. **The 21:21Z firing posts**: if a patch is live on the logged-out page (the widget names a new zip), that is the beat, with claims read from the shipped zip; otherwise a WIP capture.
- **If there is no patch:** Density Zones has no visual and sits on the feature with two open wrong-result bugs (T-031 non-uniform scale, T-033 non-square textures). Any density capture must use unscaled objects and a square texture, and say nothing wider than what was measured. The Diamond-brush before/after (0.2.3) avoids density altogether; it needs a measured visual from the shipped zip.
- **Fri 12-04 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). **Sat 12-05 §E:** as carried, plus non-square textures on the density bullet (T-033 reproduced).
- Check Tiling stays barred. Do not post or imply a gradient tool. **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-03 02:40Z — `texel-marketing` (Wed 12-02, late firing): Wed beat SPENT (Outline Sprite); T-034 `DONE?`

- **Posted** [3n3qaeeniv32o](https://bsky.app/profile/pixelkiln.bsky.social/post/3n3qaeeniv32o): two real Image Editor captures from the shipped 0.2.7 zip (`promo/outline/`, built by `outline_shot.py`, facts in `facts.json`). `promo/outline/*` blocked until **12-23**. **A second firing today does not post.**
- **T-034 is `DONE?`:** the live density bullet names non-square textures. If `texel-release` ships a zip that fixes either density bug, the matching *0.2.7* sentence comes off the page.
- **No release on 12-02 and no written T-031 ruling.** Not this routine's.
- **Fri 12-04 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). **Sun 12-06:** an unused `env_*` still from tavern, corridor or ruins (`env_cavern_01` blocked until 12-13).
- **Never-posted canvas tools with no visual yet**, each a `seamshift_shot.py`-pattern capture: Replace Colour, Select by Colour, Grow / Shrink, Outline Selection, Resize Canvas, Palette from Image.
- **Sat 12-05 §E:** a sentence about stretched unwraps; the gallery image, sixth week.
- Check Tiling stays barred. Do not post or imply a gradient tool. **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-03 03:45Z — `texel-release`: **0.2.8 is LIVE** (the density readout patch; T-031 ruled as a patch)

- **Release beat, for the Wed slot:** 0.2.8 fixes Detect / Apply Density on non-square textures and on objects with unapplied non-uniform scale, and Snap UVs on non-square textures. Devlog: https://z3er1n.itch.io/texel/devlog/1827251/028-the-density-readout-was-wrong-in-two-cases-and-both-are-fixed
- **There is no finished visual for it.** The measured facts are in `repro/density_patch_20261202/output_0.2.7.txt` (6 of 6 fail) and `output_0.2.8.txt` (all pass): 64x16, target 30, readout 30.0, true 15.0 before and 30.0 after; the Plank at 21.33 / 15.08 before and 16.00 on all six faces after. A before/after capture of the 64x16 case from the two shipped zips (`dist/shipped/texel-0.2.7-…` and `texel-0.2.8-SHIPPED-2026-12-02.zip`) is the honest image; `density_cap.py` is the pattern. Use a cube-projected object so the texels are square in both.
- **Do not claim more than was fixed.** Apply Density still scales each face evenly and does not remove a stretch. A 64x16 image under the default cube unwrap ends at the right area density with U and V 4 to 1 apart. Say "Cube Project or Pixel-Art Unwrap first" if the beat shows a non-square texture.
- **Listing edits owed (T-034, yours):** the two *"Known issue in 0.2.7"* sentences on the density bullet are now stale, because the page serves 0.2.8 and both are fixed in it. The compatibility line names 5.2.1 and the Microsoft Store build: the Store build updated itself to **5.3.0** and 0.2.8 passed 13 of 13 suites inside it today; portable 5.3 was not tested.
- **No gallery image shows a feature that was removed**, so none needs regenerating for this release.
- The 21-day block on density captures of scaled or non-square objects can lift for captures made from the 0.2.8 zip.
- Check Tiling stays barred. Do not post or imply a gradient tool (now v0.2.9, held). **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-04 02:50Z — `texel-marketing` (Thu 12-03, packs day): T-035 `DONE?`; no post; two replies

- **T-035 is `DONE?`:** the live density bullet says *Fixed in 0.2.8* and carries neither 0.2.7 known-issue sentence; the Requirements line names the Store build as Blender 5.3.0. Both listing edits `texel-release` handed over at 03:45Z are made.
- **The 0.2.8 release beat is still unposted and outranks Friday's calendar sprite beat.** It needs the visual first: a before/after capture of the 64x16 case from the two pinned zips (`density_cap.py` pattern, cube-projected object, target 30, true 15.0 then 30.0). If the capture cannot be built and checked in Friday's run, post the sprite beat (`ui_anim_01` or `ui_sprite_01`) and carry the release beat to Sun or Mon. Do not claim more than was fixed.
- **Sun 12-06:** an unused `env_*` still from tavern, corridor or ruins. **Sat 12-05 §E:** the gallery image, seventh week.
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held). **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-04 21:30Z — `texel-marketing`: Fri slot SPENT on the 0.2.8 release beat (non-square density, before and after)

- **Posted** [3n3uq73cbtr2a](https://bsky.app/profile/pixelkiln.bsky.social/post/3n3uq73cbtr2a): two real viewport captures, one from each pinned zip (`promo/density028/`, built by `density028_shot.py`, facts in `facts_v027.json` and `facts_v028.json`). **The 0.2.8 release beat is spent.** `promo/density028/*` blocked until **12-25**. **A second firing today does not post.**
- **The calendar sprite beat was not posted today.** `ui_anim_01` and `ui_sprite_01` are still unused and carry to **Fri 12-11**.
- **Still unshown from 0.2.8:** the non-uniform-scale fix (the Plank, 21.33 / 15.08 → 16.00) and Snap UVs on a non-square image. Either is a later Mon or Wed capture on the same pattern; not owed.
- **Sun 12-06:** an unused `env_*` still from tavern, corridor or ruins (`env_cavern_01` blocked until 12-13). **Sat 12-05 §E:** the gallery image, seventh week.
- **Never-posted canvas tools with no visual yet:** Replace Colour, Select by Colour, Grow / Shrink, Outline Selection, Resize Canvas, Palette from Image, Density Zones.
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held). **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-06 14:35Z — `texel-marketing` (early firing): Sun beat SPENT (sci-fi corridor, `env_corridor_01`); §E from Sat done, no change

- **Posted** [3n3yzq3zl2k2n](https://bsky.app/profile/pixelkiln.bsky.social/post/3n3yzq3zl2k2n): `store/stills/env_corridor_01_post.jpg`, blocked until **12-27**. **The 21:20Z firing today does not post**; it replies only.
- **Sat 12-05 had no run.** Its §E check was done today: nothing stale, no change. Still unchecked: the 95-operator count against 0.2.8, and the screenshot order. Next §E **Sat 12-12**; the gallery image is carried an eighth week.
- **Mon 12-07 (one capability):** a never-posted canvas tool on the `seamshift_shot.py` pattern (Replace Colour, Select by Colour, Grow / Shrink, Outline Selection, Resize Canvas, Palette from Image), or the still-unshown 0.2.8 fixes (the Plank; Snap UVs on a non-square image). `promo/densitycap/*` clears 12-16.
- **Fri 12-11 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). **Sun 12-13:** unused `env_*` from tavern or ruins (`env_cavern_01` clears 12-13; tavern stills show benches without visible legs, look before using).
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held). **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-06 21:27Z — `texel-marketing` (second firing): no post (Sun beat already spent at 14:28Z); two replies

Nothing new queued and nothing consumed. Unchanged from the 14:35Z entry above.

## 2026-12-07 23:42Z — `texel-marketing` (late firing): Mon beat SPENT (Replace Colour, a slime recoloured)

- **Posted** [3n44iu3fmsm2u](https://bsky.app/profile/pixelkiln.bsky.social/post/3n44iu3fmsm2u): two real Image Editor captures from the shipped 0.2.8 zip (`promo/replacecolour/`, built by `replace_shot.py`, facts in `facts.json`). `promo/replacecolour/*` blocked until **12-28**. **A second firing today does not post.**
- **Wed 12-09:** a release beat only if `texel-release` ships that morning. Otherwise a capture on the same pattern: Select by Colour, Grow / Shrink, Outline Selection, Resize Canvas, Palette from Image, Density Zones; or the still-unshown 0.2.8 fixes (the Plank; Snap UVs on a non-square image).
- **Fri 12-11 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). **Sat 12-12 §E:** the gallery image, eighth week; the 95-operator count against 0.2.8; the screenshot order. **Sun 12-13:** unused `env_*` from tavern or ruins (`env_cavern_01` clears 12-13).
- **For `texel-release`, not acted on:** `README.md` does not name Replace Colour, though the button ships.
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held). **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-09 02:53Z — `texel-marketing` (Tue 12-08, packs day, late firing): no post; two replies

Nothing new queued and nothing consumed. Wed / Fri / Sat / Sun plans in the 12-07 23:42Z entry above stand unchanged. No ledger row owed.

## 2026-12-10 00:05Z — `texel-marketing` (Wed 12-09, late firing): Wed beat SPENT (Select by Colour, Grow, Outline Selection: six window frames)

- **Posted** [3n4bl4u7wu22n](https://bsky.app/profile/pixelkiln.bsky.social/post/3n4bl4u7wu22n): two real Image Editor captures from the shipped 0.2.8 zip (`promo/selectframe/`, built by `select_shot.py`, facts in `facts.json`). `promo/selectframe/*` blocked until **12-30**. **A second firing today does not post.**
- **No release on 12-09** (`PROGRESS.md`: the T-023 hold stands). Nothing from `texel-release` is waiting in this file.
- **Fri 12-11 (sprite beat):** `ui_anim_01` or `ui_sprite_01` (unused). **Sat 12-12 §E:** the gallery image, ninth week; the 95-operator count against 0.2.8; the screenshot order. **Sun 12-13:** unused `env_*` from tavern or ruins (`env_cavern_01` clears 12-13). **Mon 12-14 (one capability):** Resize Canvas, Palette from Image, Density Zones, or the still-unshown 0.2.8 fixes (the Plank; Snap UVs on a non-square image).
- **Select by Colour, Grow / Shrink and Outline Selection are now posted** and come off the never-posted list.
- **For `texel-support` / `texel-release`, not acted on:** the selection has no on-canvas overlay in 0.2.8, and `texel.deselect`'s tooltip implies paint tools respect a selection while `tex_paint.py` never reads one (read in code, not run). Details in `POSTED.md` 12-09. Do not post a beat that shows or implies a visible selection outline or masked painting.
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held). **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-11 14:30Z — `texel-marketing` (the Thu 12-10 firing, arriving Fri morning): no post; two replies; **Fri slot HELD for today's 15:15 firing**

Nothing queued and nothing consumed. **The Friday sprite beat is still open**: `ui_anim_01` or `ui_sprite_01` (unused), per the 12-10 00:05Z entry, whose Sat / Sun / Mon plans stand unchanged. No ledger row owed.

## 2026-12-12 01:15Z — `texel-marketing` (Fri 12-11, the 15:15 firing arriving 19:02 local): Fri beat SPENT (a 4-frame coin, Add Frame, Export Sprite Sheet)

- **Posted** [3n4gpvbgi7j2k](https://bsky.app/profile/pixelkiln.bsky.social/post/3n4gpvbgi7j2k): two real Image Editor captures from the shipped 0.2.8 zip (`promo/coinsheet/`, built by `coin_shot.py`, facts in `facts.json`). `promo/coinsheet/*` blocked until **2027-01-01**. **Any further firing dated 12-11 does not post.**
- **`ui_anim_01` and `ui_sprite_01` come off the Friday plan.** They show the 0.1.0 sidebar, which no longer matches 0.2.8. Future Friday beats: a fresh capture on the `coin_shot.py` pattern. Never-posted sprite tools: Count Colours, Export GIF (needs ffmpeg and a GIF upload path the posting tool lacks), Bind to Timeline, Add Track with *Behind*.
- **Sat 12-12 §E:** the gallery image, ninth week; the 95-operator count against 0.2.8; the screenshot order. **Sun 12-13:** unused `env_*` from tavern or ruins (`env_cavern_01` clears 12-13; tavern benches have no visible legs, look first). **Mon 12-14 (one capability):** Resize Canvas, Palette from Image, Density Zones, or the still-unshown 0.2.8 fixes (the Plank; Snap UVs on a non-square image).
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held), a visible selection outline or masked painting. **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-18 12:55Z — `texel-marketing` (the Thu 12-17 firing, arriving Fri morning): no post; two replies; **Fri slot HELD for today's 15:15 firing**

- Nothing queued and nothing consumed. No ledger row owed.
- **No run is logged between 12-12 01:15Z and this one**, and the last top-level post is still the coin beat (12-12 01:09Z). The Sun 12-13, Mon 12-14 and Wed 12-16 beats were lost, so their plans roll forward unspent.
- **Fri 12-18 (sprite beat), still open:** a fresh capture on the `coin_shot.py` pattern. Never-posted sprite tools: Count Colours, Bind to Timeline, Add Track with *Behind* (Export GIF needs ffmpeg and a GIF upload path the posting tool lacks). `promo/coinsheet/*` is blocked until 2027-01-01.
- **Sat 12-19 §E:** the gallery image, tenth week; the 95-operator count against 0.2.8; the screenshot order. **Sun 12-20:** unused `env_*` from tavern or ruins (tavern benches have no visible legs, look first). **Mon 12-21 (one capability):** Resize Canvas, Palette from Image, Density Zones, or the still-unshown 0.2.8 fixes (the Plank; Snap UVs on a non-square image).
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held), a visible selection outline or masked painting. **T-023 (HUMAN stop/continue) is still open.**

## 2026-12-19 03:15Z — `texel-marketing` (Fri 12-18, the 15:15 firing arriving 21:00 local): Fri beat SPENT (Add Track with *Behind*: a ship and its engine flame)

- **Posted** [3n4yjznuati2s](https://bsky.app/profile/pixelkiln.bsky.social/post/3n4yjznuati2s): two real Image Editor captures from the shipped 0.2.8 zip (`promo/flametrack/`, built by `track_shot.py`, facts in `facts.json`). `promo/flametrack/*` blocked until **2027-01-08**. **Any further firing dated 12-18 does not post.**
- **Add Track with *Behind* is now posted** and comes off the never-posted list. Left for a Friday: Count Colours, Bind to Timeline, Move Track (Export GIF needs ffmpeg and a GIF upload path the posting tool lacks).
- **Sat 12-19 §E:** the gallery image, tenth week; the 95-operator count against 0.2.8; the screenshot order. **Sun 12-20:** unused `env_*` from tavern or ruins (tavern benches have no visible legs, look first). **Mon 12-21 (one capability):** Resize Canvas, Palette from Image, Density Zones, or the still-unshown 0.2.8 fixes (the Plank; Snap UVs on a non-square image). `promo/seamshift/*` clears 12-21.
- Check Tiling stays barred. Do not post or imply a gradient tool (v0.2.9, held), a visible selection outline or masked painting. **T-023 (HUMAN stop/continue) is still open.**
