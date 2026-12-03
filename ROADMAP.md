# Texel by Pixelkiln — upgrade schedule

**Written 2026-09-09. Last edited 2026-12-02 by `texel-release`** (the v0.2.8
density patch; Gradient renumbered to v0.2.9 and still held, with v0.3.0 and
v0.4.0).
**This file was sealed into the v0.2.8 build on 2026-12-02** (and into the free
Texel Lite demo of the same version). Whether that build is live is recorded
outside this file, in `PROGRESS.md`; see the note below for why. Texel is sold at
https://z3er1n.itch.io/texel.

> **This line is written at BUILD time and the file is sealed into the zip, so
> it cannot itself be proof that the upload happened** - that is precisely the
> mistake this heading made on 2026-09-16. The live-page verification is a
> separate, later record: `PROGRESS.md`, 2026-09-24, and the T-012 row in
> `ACTIONS.md`. The rule that now governs the tick is in *"How a release
> actually happens"*, step 7.

> **Factual correction, 2026-09-17, by `texel-watch` — the only kind of edit this
> routine is allowed to make to this file, and it is correcting the record, not
> doing the work.** This line read *"v0.1.0, v0.2.0 and v0.2.1 are live"* and the
> heading below read *"SHIPPED 2026-09-16"*. Both were false when written and are
> false now. `dist/texel-0.2.1.zip` (197,505 B) exists on disk and was never
> uploaded. Verified three independent ways on 2026-09-17: the logged-out page
> serves only `texel-0.2.0.zip, 187 kB`; the dashboard **Uploads** list holds only
> `texel-0.1.0.zip` and `texel-0.2.0.zip`; the project analytics **File download
> counts** table lists those same two, *"uploaded 8 days ago"*. There is no v0.2.1
> devlog — the index still holds exactly the two launch posts. **Nothing about the
> content of the release is disputed and no date has been moved**; the version
> numbers, the targets and the renumbering all stand exactly as `texel-release`
> wrote them. Open as `ACTIONS.md` **T-012**, owner `texel-release`.

This is the promise the store page makes and the queue `texel-release` works
from. It exists because **update cadence is the retention mechanic** — the same
lesson the LimeZu playbook taught the pack business, applied to a tool. A
Blender add-on that ships once is dead in three months.

One correction to that, made 2026-09-16 because it was borrowed without
checking: **Texel has no buyers yet, so there is nobody to retain.** The audience
for these releases is the person who has not bought it, reading a page with a
track record on it. That is still a reason to ship on the dates; it is a
different reason, and the file should say which one it is using.

---

## The ordering rule: easiest first, hardest last

Releases are ordered by **how hard they are to build**, not by how badly anyone
wants them. Three reasons:

1. **A young tool has to prove it ships.** Two releases that land on their dates
   buy more trust than one ambitious release that slips twice. Nobody believes a
   roadmap; they believe a track record.
2. **The hard features get better for waiting.** Normal-map generation and
   tweening both want a settled foundation. Building them in month one means
   building them on assumptions the support queue has not tested yet.
3. **It fails safely.** If this venture stalls at v0.3, buyers still got three
   real releases. Front-loading v1.0's features and stalling would leave them
   holding half a dope sheet.

The one thing that overrides it: **a reproduced crash jumps everything**, and so
does an ask three or more people have made (`SUPPORT.md` keeps that tally).

---

## The two commitments, made publicly on the listing

1. **Every update is free to everyone who has ever bought it.** No paid v2, no
   subscription, no "pro" tier. Buy once.
2. **The price rises at named milestones, announced in advance.** Buying early
   is rewarded; the reward is real because the price genuinely steps up.

| Milestone | Price | Why the step is honest |
|---|---|---|
| v0.1 launch | **$9.95** | The top of Pixelkiln's own ladder. An unproven tool from an unknown seller. |
| v0.4 "Handoff" ships | **$14.95** | Engine export closes the gap that stops it being a production tool. |
| v1.0 "Studio" ships | **$19.95** | Tweening + dope sheet + project files. Feature-complete against the brief. |

The position never changes with the number: *the one that measures texel
density, at a price that does not need a discussion.*

> These two lines used to anchor the price to another add-on's $29.90. The
> standing rule in `promo/POSTED.md` (user, 2026-09-09) is that no listing line
> **or log entry** frames Texel as competing with or descending from another
> product, and it was applied to `LISTING.md` the same day but missed here -
> which matters more, not less, because **this file ships inside the customer
> zip**. Removed 2026-09-09; it reaches buyers at the next release.

---

## Release ladder

Dates are targets, not guesses dressed as promises. Each release is gated on its
own tests passing and the zip installing clean — **a date is never met by
shipping something untested.** If a gate fails, the release slips and the devlog
says so.

### v0.1.0 — "Launch" · target 2026-09-12
**SHIPPED 2026-09-09**, three days early. The three blocking decisions (price
$9.95, AI disclosure Yes + Code + Graphics, name Texel) were settled the same
day and are recorded in `LISTING.md`.

94 operators. Painting on the model and the flat canvas, pixel-perfect strokes,
texel density measure/apply/snap, density zones, indexed canvas, palettes
(.gpl/.hex/Lospec), layers with opacity and groups, selection + clipboard,
palette adjustments, tiling check, mirror, outline, dither fill, showcase
renders, cel animation (tracks × frames), sprite tools, GIF + sheet + JSON
export — and **keyboard shortcuts**, pulled forward from v0.2 because a paint
tool without them reads as a prototype in the first thirty seconds.

### v0.2.0 — "Brush" · **SHIPPED 2026-09-09**, seventeen days early
A **partial** release, which the header of this file says is normal: the slice
that was ready shipped rather than waiting for the rest of the version.
- ✅ **Selection transforms — rotate, scale, flip — nearest-neighbour, no
  resampling.** `core.tools.scale_nearest` and `core.select.transform_region`,
  operator `texel.selection_transform`. The mask is transformed with the art, so
  a magic-wand selection survives a rotation as its own shape; the result is
  centred on the box it replaced rather than pinned to a corner.

The rest of "Brush" moves to **v0.2.2**, keeping the original 26 Sep target.
(It was v0.2.1 until 2026-09-16, when a patch took that number.)

### v0.2.1 — "Readout", and the data-loss patch · **RELEASED 2026-09-24**
A patch, and it took the 0.2.1 number that "Brush, the rest" was holding -
which is why that release is now **v0.2.2 below**. Renumbering rather than
slipping.

**Built and gated 2026-09-16, and then not uploaded for eight days.** Steps 1,
2, 4 and 6 of *"How a release actually happens"* were done; the upload and the
devlog were not, and the tick was written anyway. That is `ACTIONS.md` **T-012**
and the post-mortem is its own section at the foot of this file - it is the
reason step 7 exists.

**LIVE-PAGE VERIFICATION, 2026-09-24 01:25-01:31 CDT.** This paragraph is in
the working copy and **not** in the zip a buyer holds, which was sealed before
the upload existed to verify - that ordering is deliberate and is why the
heading at the top of this file does not claim to be its own proof.

- **Cookie-less `curl` of `https://z3er1n.itch.io/texel`**: HTTP 200, 31,117 B,
  upload widget reads `texel-0.2.1.zip` / `200 kB`. **Zero occurrences of
  `texel-0.2.0` anywhere in the page source.**
- Local artifact is 205,427 B = 200.6 KiB, which is what itch rounds to 200 kB;
  0.2.0 was 192,284 B and the page read 188 kB before today. The sizes separate.
- Dashboard row `[19376607] texel-0.2.1.zip 201kb ... Today at 1:25 AM` - a new
  row, not a relabelled one. `texel-0.2.0.zip` was hidden, not deleted, so the
  build that loses artwork is no longer downloadable.
- **Devlog**: `https://z3er1n.itch.io/texel/devlog/1675244/021-a-data-loss-bug-fixed-and-a-density-readout-you-can-actually-read`
  returns HTTP 200, 32,911 B, cookie-less. The public devlog index now lists
  **three** posts (1658358, 1658363, 1675244); it had held exactly two since
  launch.

**What was NOT verified, stated because T-012 asks for it specifically.** Its
done-when wants the live zip **downloaded and diffed**. That is not reachable:
Texel is paid, and itch's `POST /texel/file/<id>` returns
`{"errors":["A key is needed to download"]}` even to the signed-in owner, with
no download link on the owner's own page or edit row. Buying our own product or
minting a download key to satisfy a checklist was not done. The four readings
above are all of the outside world rather than of our own files, which is the
property the row actually cares about; the byte-level content check is a gap and
is named here rather than glossed.

**The eight days changed what this release contains.** On 2026-09-23
`texel-support` reproduced a data-loss defect in the zip the store was serving,
and `START-HERE.html` promises the buyer that data loss ships as a patch. It
rides this number rather than waiting: **0.2.1 was never uploaded, so no buyer
holds one**, and renumbering would have taken v0.2.2's number the way v0.2.1
already took it once. The DATA LOSS section below is therefore part of this
release, not a pending item.

- ✅ **The density readout fits the sidebar.** It printed as one 41-character
  line, and Blender middle-elides anything wider than its row, so a 280 px
  N-panel showed `10.5 px/unit av....1, 8.4x spread)` - the average survived and
  the range and the spread were replaced by dots. `Region.width` is read-only,
  so no window size fixed it; the string had to shrink instead. Now three lines,
  one measurement each. Reproduced on 4.5.9 before the fix and re-shot after, at
  UI scale 1.0 and 1.5.
- ✅ `build.py` now fails when a source module exists but is missing from its
  file lists. The first 0.2.1 zip built without `core/report.py` in it.
- ✅ **Radial symmetry.** One drag repeats up to sixteen times around the canvas
  centre, and it composes with the mirrors - radial 4 with Mirror X is eight-fold.
  `core.raster.symmetry_points`, which also took over the mirror maths that had
  been sitting in `tex_paint` where no headless test could reach it. No new
  operator: it is a property on the existing stroke.

**The density readout is the feature the product is positioned on, and it had
been unreadable in the panel that prints it since launch.** It was named twice by
other routines before it was owned, which is the part worth not repeating.

> Radial was not in the original plan for this release, and the honest reason it
> is here is that `venture-critic` returned FATAL on the first version of the
> scope call. That version said "none of the remaining Brush items is a small
> slice" without checking any of them. Two things were wrong: **Mirror Y has
> shipped since v0.1.0** and this file was simply stale in listing it as
> outstanding, and radial symmetry reduces to one pure function over the points
> a stroke already produces. The gate was being paid for the bugfix either way,
> so the marginal cost was the feature, not a second gate.

### DATA LOSS — reopening a .blend and touching the canvas erases the art · **FIXED, SHIPPED IN v0.2.1 ON 2026-09-24**

**Found 2026-09-23 by `texel-support`, reproduced against `dist/texel-0.2.0.zip`,
the zip the store is serving right now.** `START-HERE.html` ships a promise to
the buyer — *"Crashes and data loss jump the queue and ship as a patch rather
than waiting for the next feature release"* — so this section is placed above
v0.2.2 rather than inside it. **The version number is `texel-release`'s call,
not this desk's**; what is asked is that it rides the next upload, whichever
number that upload carries.

**What a buyer does, and what they get.** Paint a texture with Texel. Save the
.blend. Quit. Come back, open the file, click **Paint On This Texture** — the
add-on's own re-entry button — and make one edit. The artwork is gone, replaced
by an empty canvas.

**Measured, in a genuinely fresh Blender process (not a simulated one):**

```
[reopened]                red=256   ← the art is intact in the .blend
[tex_doc.get(create=False)] -> None ← no document exists in this session
[canvas handed to the tools] 32x32 palette=1 nonzero_px=0   ← blank
[after one flush]         red=0  distinct=1  (0,0,0,0) x1024 ← wiped
```

**The mechanism, and why packing does not save you.** `tex_doc._DOCS` is a
module-level dict, so it is empty in every new session. `Doc.__init__` builds a
blank `Canvas(w, h)` and **never calls the `load_from_image()` that sits eleven
lines below it in the same file.** Every route back into an existing texture
calls `tex_doc.get(img)` with `create=True` — `texel.paint` (`tex_paint.py:84`),
`texel.show_canvas` and `texel.pick_texture` (`tex_extra.py:253`),
`texel.canvas_new` (`tex_paint.py:190`) — and every edit ends in
`Doc.flush()`, which writes the whole canvas over the image. So the blank canvas
is not a display state; it is the source of truth the next flush commits.

`load_from_image()` is reachable from exactly one operator, `texel.file_changed`,
whose poll requires a doc to already exist **and** the image to have a file on
disk. The default canvas from `texel.add_cube` has neither.

**This is not Blender's generated-image behaviour, and the two were separated by
test rather than argued about.** A second, milder defect does sit there —
`texel.add_cube` and `texel.canvas_new` create the canvas with
`bpy.data.images.new()`, which is `source=GENERATED`, unpacked, no filepath, and
Blender regenerates it on reopen (verified: `has_data=False`, the painted pixels
gone before Texel is involved). But **packing the image fixes that one and does
not fix this one**: with `img.pack()` done before saving, the texture reopens
byte-intact at `red=256`, and the first Texel edit still wipes it to `red=0`.
The loss above is the add-on's, on a correctly-saved file.

**The fix is already in the file, and it is one call site.** Rehydrating the doc
restores the exact behaviour a user expects:

```
[as-shipped]              doc nonzero_px=0    → flush wipes
[after load_from_image()] doc nonzero_px=256 palette=2 → flush preserves, red=256
```

- Have `tex_doc.get()` call `load_from_image()` when it creates a `Doc` for an
  image that already carries pixels, **or** register a `bpy.app.handlers.load_post`
  handler that drops `_DOCS` and rehydrates on demand. There is no `load_post`
  handler in the build today — `frame_change_post` in `tex_anim.py` is the only
  handler the add-on registers.
- **Do not make the call unconditional.** `load_from_image()` fails loudly past
  the 255-colour palette ceiling by design (its own docstring: *"Fails loudly
  past the palette ceiling rather than silently quantising"*), so a photographic
  texture will raise. On that failure the correct outcome is to **refuse to bind
  the canvas and say why** — never to hand the tools a blank document, which is
  the current behaviour and is what destroys the work.
- **Consider packing the canvas at creation** (`img.pack()` in `texel.add_cube`
  and `texel.canvas_new`), which closes the milder defect, and saying in
  `START-HERE.html` that a Texel canvas needs packing or **Save Canvas To Disk**
  — the add-on ships `texel.file_place` for exactly this and never tells anyone
  to use it.

**`tex_doc.py` is byte-identical in `dist/texel-0.2.1.zip` (sha1 `7d5ed7b3f21a`,
2,775 B in both), so the stranded 0.2.1 does not fix this.** It is new work.

**FIXED 2026-09-23, in the working tree and in a rebuilt `dist/texel-0.2.1.zip`.
Not uploaded — shipping is `texel-release`'s step and the gate is not green (see
below).** Done by `texel-support` on the user's direct instruction, which is
outside that desk's lane; recorded here rather than quietly absorbed.

- `tex_doc.get()` now builds the Doc **from the image's own pixels**, and
  returns **None** — refusing to bind — when the texture cannot be represented
  as an indexed canvas. All five call sites that create a Doc were hardened to
  report that refusal instead of dereferencing it: `texel.paint`,
  `texel.canvas_new`, `texel.add_cube`, the welcome tile, and
  `texel.show_canvas` / `texel.pick_texture`.
- **A `load_post` handler clears `_DOCS`.** This closed a second, unreported
  defect found while fixing the first: opening file B reused file A's canvas for
  any image sharing its name, and the next edit wrote A's art over B's.
- **A `save_pre` handler packs every bound canvas**, so the generated-image half
  persists too. An image the user placed on disk with `texel.file_place` is left
  alone. Repacking on every save was chosen over packing once at creation
  because a pack made at creation goes stale the moment the user paints — that
  was tested, not assumed.
- `tex_doc` is now registered (it owns handlers), so it joins `_MODULES` in
  `__init__.py`.

**New suite `test_persist.py`, and it is a gate that could have failed.**
Fourteen suites were green while this bug shipped. Against the old behaviour the
new suite fails **8 of its 16 checks**, including in a genuinely fresh second
Blender process it spawns itself (`CHILD docpx=0 red=0` before, `docpx=260
red=256` after). Added to `test_versions.sh`, and **passing on Blender 4.2.23,
4.5.9 and 5.2.1** — the manifest's declared minimum, the LTS, and current.

**Two corrections to what this section said when it was written this morning:**

1. The sha1 claim above (`tex_doc.py` byte-identical at `7d5ed7b3f21a` in 0.2.0
   and 0.2.1) was true at 08:53 and is **no longer true of the file on disk**:
   `dist/texel-0.2.1.zip` has been **rebuilt** and now carries the fix
   (`tex_doc.py` sha1 `311e80f64e0f`, 5,695 B; zip 201,733 B, was 197,505 B).
   The claim stands as a statement about the *shipped* 0.2.0 and about the
   0.2.1 that existed before this rebuild.
2. **The pre-rebuild `dist/texel-0.2.1.zip` no longer exists.** `build.py` writes
   to the version in `blender_manifest.toml`, that was still `0.2.1`, and `dist/`
   is gitignored, so the 2026-09-16 artifact was overwritten rather than kept
   alongside. **This matters for T-012**, whose done-when says to diff the live
   zip "against the stranded 0.2.1" — that exact artifact is gone. Its *content*
   is not lost (the sources are in git at `ae08693^`, and a rebuild from there
   reproduces it apart from this file, which ships inside the zip). Reusing the
   0.2.1 number was left as-is deliberately: **0.2.1 was never uploaded, so no
   buyer holds one**, and renumbering would have taken v0.2.2's number the way
   v0.2.1 already took it once.

**The gate is NOT green, and the red predates this fix.** `test_features.py`
fails one check — *"all eight sit the same distance from the centre"* — and it
**fails identically with every source change here stashed**, i.e. at HEAD. The
assertion looks impossible rather than the code wrong: 8-fold symmetry of a
texel at radius 6 puts the diagonal copies at 6/√2 = 4.24, which is an integer
grid's 4, i.e. radius 5.657. A pixel grid cannot hold a radius through a 45°
rotation. **It is not touched here** — it is a separate defect, it belongs to
whoever owns `core.raster.symmetry_points`, and quietly rewriting a failing
assertion while fixing something else is how a gate stops biting. It does mean
**`ROADMAP.md`'s record that v0.2.1 was gated with all suites green does not
reproduce today.**

Everything else is green on 4.5.9: the six pure-Python core suites, plus
`test_blender`, `test_addon`, `test_showcase`, `test_sprite`, `test_anim`,
`test_persist`, `test_install`, and **`test_e2e` (every registered operator
invoked) ALL PASS**.

**Reproduction scripts:** `repro/dataloss_20260923/phase{1,2,3,5,6}.py`, run on
Blender **4.5.9 LTS** against the extracted shipped zip. Phase 4 drove it through
a GUI Blender and is **not** cited as evidence: it reopened inside the same
process, so `_DOCS` survived and the test proved nothing about a fresh session.
Phases 5 and 6 are the fresh-process ones.

### v0.2.2 — "Dither brush" · **RELEASED 2026-09-30**, partial as forecast
**What this zip carries:** dither patterns as a brush mode - the three
hand-authored masks (50/25/75%) and a 4x4 Bayer map at 1-15 sixteenths, keyed on
absolute canvas x/y so overlapping strokes share one grid, applied per stamped
texel so a wide brush dithers inside itself, and honoured by every painting tool
(Pencil, Eraser, Line, Rect, Ellipse, Fill). The masks moved into
`core.raster.dither_hit`, and **Dither Fill now draws from the same function**,
so fill and brush cannot drift apart. Also the Check Tiling message fix
(Part 1 below). No new operator; the count is unchanged.

**What did not make it, and where it went:** the dithered gradient, custom
stamps and tablet pressure move to **v0.2.3, target Wed 2026-10-07** - the next
release slot - and that may ship partial too. The gradient now has its
ramp-to-dither mapping for free (Bayer levels are nested, so a ramp is a level
per texel); what it still needs is the two-point drag.

**Live-page read-back, 2026-09-30 (the gate, taken before this tick was
written):** cookie-less GET of `z3er1n.itch.io/texel` → HTTP 200, 31,677 B; the
upload widget reads **`texel-0.2.2.zip` 205 kB** and names no other file.
Local `dist/texel-0.2.2.zip` = 209,944 B, sha256 `5c1acb5e…80587115`, pinned at
`dist/shipped/texel-0.2.2-SHIPPED-2026-09-30.zip`; upload id 19492797; 0.2.1
hidden, not deleted. Devlog **1684470** live logged-out and first in
`devlog.rss`. The run was the catch-up for the Wed slot the host outage ate.

### v0.2.3 — the Diamond brush fix · **RELEASED 2026-10-07**, with the free Texel Lite demo
**Live-page read-back, 2026-10-07 ~16:00Z (the gate, taken before this tick was
written; this line is NOT in the 0.2.3 zip, which says "built"):** cookie-less
GET of `z3er1n.itch.io/texel` → HTTP 200, 32,876 B. The paid upload widget reads
**`texel-0.2.3.zip` 207 kB** (upload id 19619535; local 212,461 B, sha256
`b736afda…21899919`, pinned at `dist/shipped/texel-0.2.3-SHIPPED-2026-10-07.zip`).
The `for_demo` block reads **`texel-lite-demo-0.2.3.zip` 195 kB** (id 19619539).
That file was pulled back anonymously and is **byte-identical** to `dist/lite/`
(sha256 `562f83c9…08fa0f907`). `test_lite.py` passes on the downloaded copy. An
anonymous request for the paid id returns *"A key is needed to download"*.
0.2.2 and Lite 0.2.2 are hidden, not deleted. Devlog **1696051** is live
logged-out and first in `devlog.rss`.

**What this zip carries:** the Diamond brush fix below, and nothing else that
changes painting. The build also carries the switch that produces the free
**Texel Lite** demo (`tex_edition.py`, `build.py --lite`); in full Texel that
switch is off and changes nothing. No new operator; the count is unchanged.

**What slipped, and why:** the dithered gradient, custom stamps and tablet
pressure were targeted for today and **did not make it. They move to v0.2.4,
target Wed 2026-10-14.** This slot went to Texel Lite, the free demo
(`ACTIONS.md` **T-022**, `funnel/LOG.md` *T-020*). The page has had about 125
views and no download of any kind, because its only file cost $9.95. Lite
measures whether viewers want the tool at all. No buyer has asked for any of
the three brush items, so a demand test came ahead of them.

### v0.2.4 — "Stamps" · **RELEASED 2026-10-16**, two days late, partial as forecast
**Live-page read-back, 2026-10-16 ~06:55Z (the gate, taken before this tick was
written; this line is NOT in the 0.2.4 zip, which says "BUILT"):** cookie-less
GET of `z3er1n.itch.io/texel` → HTTP 200, 32,876 B. The paid upload widget reads
**`texel-0.2.4.zip` 210 kB** (id 19795424; local 215,561 B, sha256
`18dd4571…5d358c01`, pinned at `dist/shipped/texel-0.2.4-SHIPPED-2026-10-16.zip`).
The `for_demo` block reads **`texel-lite-demo-0.2.4.zip` 198 kB** (id 19795427).
An anonymous request for the paid id returns *"A key is needed to download"*.
0.2.3 and Lite 0.2.3 are hidden, not deleted. Devlog **1710069** is live
logged-out and first in `devlog.rss`. Full record: `PROGRESS.md`, 2026-10-16.

**What shipped: custom stamps from a selection.** *Stamp From Selection* saves
the selected texels, colours included, onto the scene; the brush's Shape menu
gains **Stamp**, with a search field to pick between saved stamps and a button
to delete one. The brush then paints the stamp in its own colours under the
cursor, centred like a square brush its size. Transparent texels leave the
canvas alone, the Eraser rubs out the footprint, and dither modes apply per
texel. Stamps are written into the .blend, so they survive a reopen.

**Why stamps first: it was the one item that removed a dead control.** Since
long before this release the panel carried a *Brush From Selection* button that
saved into a module dictionary **nothing ever painted from**, and which was
lost when Blender closed. A buyer pressing it got an "INFO" line and no
feature. The listing names "custom stamps" as upcoming. Tablet pressure was
smaller, but shipping it would have left the dead button live another week.

**Limits, stated rather than discovered:** Fill keeps the plain brush (a stamp
on every texel of a region smears it). Mirror and radial symmetry repeat a stamp
without flipping it. No new operator: the two existing ids were rewired, so the
count is unchanged.

**What slipped, and why:** the 10-14 slot never ran. The host was off from
~10-14T05:50Z to 10-16T06:24Z and the scheduler does not replay a weekly slot;
this run is a manual catch-up on 10-16. **Dithered gradient and tablet pressure
move to v0.2.5, target Wed 2026-10-21.**

### v0.2.7 — "Paint mode", and the hidden-track fix · **RELEASED 2026-11-05**, one day late, Gradient moved behind it
**Live-page read-back, 2026-11-05 ~13:12Z (the gate, taken before this tick was
written; this line is NOT in the 0.2.7 zip, which says "BUILT"):** cookie-less
GET of `z3er1n.itch.io/texel` → HTTP 200, 44,479 B. The paid widget reads
**`texel-0.2.7.zip` 218 kB** (id 20300763; local 224,109 B, sha256
`a29a1d86…a3aab9de427c`; pinned at `dist/shipped/texel-0.2.7-SHIPPED-2026-11-05.zip`).
The `for_demo` block reads **`texel-lite-demo-0.2.7.zip` 206 kB** (id 20300785,
local 211,503 B, sha256 `74c0f08b…9b3341e127`). No 0.2.6 file name is on the
page. An anonymous POST for the paid id returns *"A key is needed to download"*.
0.2.6 and Lite 0.2.6 are hidden, not deleted. Devlog **1754687** is live
logged-out and first in `devlog.rss`. Full record: `PROGRESS.md`, 2026-11-05.

**The slot, the new date and the order (`ACTIONS.md` T-029), written 2026-11-05
by `texel-release`:** the Wed 11-04 slot never ran. The host was off from after
11-04T04:14Z to the 11-05 ~12:40Z catch-up, and the scheduler does not replay a
weekly slot. This run is the catch-up on Thu 11-05, so **v0.2.7's new date is
11-05**. **The order changed:** this release takes the paint-mode fix that was
queued as v0.2.8, and **Gradient moves to v0.2.8, target Wed 11-11**. Why:
1. It is the first problem the first outside user ever reported, and it
   blocks the second brushstroke of every new user's first session. Gradient
   is a feature no one has asked for.
2. Building it found the sidebar **Texel Paint** button was worse than
   reported. From the sidebar it returned CANCELLED every time, because the
   cursor was over the sidebar and not the canvas, so only **D** ever painted.
   That was checked on the shipped 0.2.6 in a real window
   (`test_paintmode_gui.py -- <0.2.6>`, 11 FAILED).
3. `texel-support` recommended this order (`SUPPORT.md`, 11-03).
4. The promise to the asker was *"queued as the next fix after 0.2.7"*. The
   roadmap allowed folding it into 0.2.7, and shipping it sooner keeps that
   promise.

The hidden-track defect was already promised for 0.2.7, and it ships here
too. **Both are under T-023**, like everything else here: if the user picks
STOP on or before 11-14, nothing after this ships.

**The first stranger to use Texel hit this within minutes.** Isaque.OS, Texel
page comment 17788568 (`ACTIONS.md` T-028), Lite 0.2.6: *"I have to click the
'Texel paint' button every time I want to do a single brushstroke"*.
**Reproduced on the shipped `texel-lite-demo-0.2.6.zip`, Blender 4.5.9,
`repro/paint_per_stroke_20261103/`:** `TEXEL_OT_paint` is one modal per
invocation and returns FINISHED on LEFTMOUSE RELEASE; the keymap binds only
**D** (Image Editor and 3D View) and no mouse button, by design (`tex_keys.py`:
left-click is select). So stroke 1 lights 7 texels, a second drag with no
re-invoke lights nothing (still 7), and only a second D press paints (12). It
is coded as intended and it is still a defect: every paint tool a user has
touched keeps painting until you leave it. Two further rough edges, by code
reading only: after D the stroke follows the cursor with no button held until
a click ends it, and the sidebar button invokes with the cursor over the
sidebar, where the 3D View raycast has no `region_data` (likely *"Cursor is not
over the canvas"* there — not run, it needs a real UI). **No work is lost**, so
not a jump-the-queue patch; but it costs every new user their first session,
which a feature in 0.2.7 does not repay. Likely shape: Texel Paint (and D)
toggles a sticky modal that paints on LMB drag over the canvas, passes every
other event through (navigation, sidebar, shortcuts), and exits on Esc or by
pressing the button again, with a header hint saying so. START-HERE's
*"Painting is modal, so one drag is one undo step"* line must then be
rewritten to say how to enter and leave the mode. **Undo stays one step per
drag.** The reply told the asker *"queued as the next fix after 0.2.7"* and
gave no date. `texel-release` may fold it into 0.2.7 if it is not yet built,
or into 0.3.0; either keeps that promise.

### v0.2.8 — the density readout patch · **RELEASED 2026-12-02** (local; 12-03 03:40Z)
**Live-page read-back, 2026-12-03 03:40Z (the gate, taken before this tick was
written; this line is NOT in the 0.2.8 zip, which says "BUILT"):** cookie-less
GET of `z3er1n.itch.io/texel` → HTTP 200, 49,269 B. The paid widget reads
**`texel-0.2.8.zip` 224 kB** (id 21043877; local 230,123 B, sha256
`7913247c…02b931c16`; pinned at `dist/shipped/texel-0.2.8-SHIPPED-2026-12-02.zip`).
The `for_demo` block reads **`texel-lite-demo-0.2.8.zip` 212 kB** (id 21043881,
local 217,516 B, sha256 `1cb4a49a…ded35d3a`), pulled back anonymously and
**byte-identical** to `dist/lite/`. No 0.2.7 file name is on the page. An
anonymous POST for the paid id returns *"A key is needed to download"*. 0.2.7
and Lite 0.2.7 are hidden, not deleted. Devlog **1827251** is live logged-out
and first in `devlog.rss`. Full record: `PROGRESS.md`, 2026-12-02.

Two fixes to the feature the page is sold on, and nothing else. No new
operator; the count is unchanged. Whether this build is live is recorded in
`PROGRESS.md`, 2026-12-02, because this file is sealed into the zip before the
upload exists to check.

**Fixed: a non-square texture was measured as square.** Detect Density, Apply
Density, Detect Density Zones, Apply Zone Density and Density Summary all
squared the image's long side. Target 30 on a 64x16 image delivered a true
15.0 while the readout said 30.0. They now use width x height. Snap UVs to
Pixels and Grid from Zone snapped V to the long side's grid (a quarter texel
off a corner on 64x16); each axis now snaps to its own side, and the Snap
status names the grid it used (*64x16px*).

**Fixed: unapplied non-uniform scale was measured with one factor for every
face.** A 0.5 m cube at object scale (2, 1, 1) read 16.0 px/unit with a 1.0x
spread after Apply while its faces were at 21.33 and 15.08. World area now
comes from each face's corners after the object matrix.

**What a user has to do:** if Apply Density was run on either kind of object
in 0.2.7 or earlier, run it again. Square textures on objects with uniform or
applied scale were always right and are unchanged.

**What this does not do.** Density is an area figure and Apply scales a
face's UVs evenly, so a face that is stretched going in is still stretched
coming out, at the right area density. A 64x16 image under Blender's default
cube unwrap is such a case (U and V differ 4 to 1). Pixel-Art Unwrap or Cube
Project corrects the image's shape first, and then every edge lands on the
target. A per-axis option would be a feature, and nobody has asked for it.

**The checks.** `core.uvmap.polygon_area`, and `texel_density` /
`uv_scale_for_density` taking width and height: 18 checks in `test_raster.py`,
written first and watched failing. `test_features.py`: 25 checks through the
real operators that measure the mesh with the image's own width and height and
never call the add-on's arithmetic; 17 of them failed on the 0.2.7 code. The
two repro scripts under `repro/` are the regression cases on the built zip.

#### The ruling `ACTIONS.md` T-031 asked for, 2026-12-02 (`texel-release`)
**Both density entries ship now, as this patch: the 11-26 misread (unapplied
non-uniform scale) and the 12-01 one (non-square texture). One ruling covers
both, and the 12-01 entry carries most of the case.**

**This is an exception to the hold, and it is granted here on stated
grounds.** The hold written on 11-14 exempts crashes and data loss, and
neither bug is one. Nobody has reported either. The grounds:

1. **Apply Density, Snap UVs and Grid from Zone write to the user's mesh.** On
   these inputs they wrote UVs at the wrong density or on the wrong grid and
   then reported success. That is wrong output saved into the user's file,
   which is the nearest thing to the damage the hold already exempts.
2. **The 12-01 bug is a 2x error on any non-square image** and the live page
   said nothing about it. The 11-26 bug is smaller (1.41x on the test case),
   needs a specific setup and already had a known-issue line on the page. It
   rides the same gate run, so answering it separately would only cost a
   second run later.
3. **A correct density readout is a precondition for the redirect in T-023**
   (Superhive, Gumroad). That ground only pays if the user picks CONTINUE.

**What this is a bet on, and its cost.** One release run, no money, against 0
sales in 84 days. If the user picks STOP the run is wasted. **Shipping this
is not evidence for CONTINUE and is not venture progress.** T-023 is still
unanswered and this routine made no stop/continue call.

**The bound.** After 0.2.8 the hold is back in full. From here a bug bypasses
it only if it is a crash, data loss, or an operator that writes wrong output
to the user's file while reporting success. Gradient, the price, and a
per-axis UV scale are all outside this patch.

### v0.2.9 — "Gradient" · **HELD 2026-11-14**, no date (was v0.2.8 until the 12-02 density patch took that number; was Wed 11-11, and v0.2.7 on Wed 11-04 before that)
**Renumbered 2026-12-02, still held.** The density patch above is v0.2.8.
Nothing about this release changed except its number: the gate is still
T-023, and the parked work is still
`wip/gradient_v0.2.8/core_gradient_2026-11-14.patch` (the folder keeps its
old name). Below, *v0.2.8* in text dated before 12-02 means this release.

**Status, 2026-11-14 (`texel-release`, `ACTIONS.md` T-030): held, not shipped
and not re-dated.** The Wed 11-11 slot never ran: the host was off from about
11-10T13Z to 11-14T07:40Z, and the scheduler does not replay a weekly slot.
This run is the catch-up, on Sat 11-14. That is the date T-023 (the user's
stop/continue call) was given as its default. Read today: 0 sales in 66 days
(`itch_analytics.mjs` *Project totals*: 197 views, 10 downloads, 0 payments),
and no answer to T-023 in `STATE.md`, `state/texel.md` or this file. **So no
feature release ships until a sale arrives or the user answers T-023.** The
gate is T-023, not a date, which is why this heading has no new target. A
reproduced crash or data-loss bug is not held and still ships as a patch.
**What exists:** the pure-Python half (`gradient_level`, `gradient_mask`,
`gradient_apply`, with 23 checks written first) was built in this run before
T-030 was opened, then taken back out of the tree. It is parked as
`wip/gradient_v0.2.8/core_gradient_2026-11-14.patch` and is in no zip. The
tool, its second colour and its panel row are not built. Live is still 0.2.7.

**Moved 2026-11-05.** The 11-04 slot was lost to a host outage. The 11-05
catch-up went to the paint-mode fix and the hidden-track fix (v0.2.7 above,
and the reasons are there). This takes the next Wednesday.
The one item left from the v0.2.2 list below: a gradient that dithers between
two palette indices. *Large*: it needs a two-point drag that does not exist yet.
It waits on T-023 like everything else here; if the user picks STOP on or
before 11-14, it does not ship.

**SHIPPED IN v0.2.7 (2026-11-05), not with Gradient. Queued here by
`texel-support` on 2026-10-30: hidden tracks still reach Export Sprite Sheet.** A buyer-side ask (@wenvikstudios, Bluesky, on the 10-30
torch beat: *can Torch and Glow be exported as separate layers?*). Reproduced
on the shipped `texel-0.2.6.zip`, Blender 4.5.9, `repro/track_export_20261030/`:
the eye toggle removes a Glow cel from the canvas (gold 16 → 0), but the sheet
still carries it (gold 32 of 32, even with every Glow cel hidden).
`Canvas.flatten_frame` is documented as *"ignoring current visibility flags"*,
and only skips `opacity <= 0`. That opacity route is no workaround either: run
through the real operators (`verify_ui_path.py`), onion skin leaves the other
frames' cels at 0.28, and stepping frames resets them to 1.0, so the sheet
reads gold 48 of 48. By code reading, not run (it needs ffmpeg), Export GIF has
the same gap: `show_frame` sets every cel on a frame visible at opacity 1.
**Export Sheet + JSON** calls `sprite_sheet`, so it inherits the gap. **No work is lost**, so this is
not a jump-the-queue patch. **The README's *"Hiding a track is an export"* line
holds only for the single displayed frame**, so the fix is owed to the README
as much as to the code. Likely shape: a track-level hide that `show_frame`
leaves alone, honoured by sheet, JSON and GIF, which also gives the asker a
sheet per lighting state. The reply told them *"queued for 0.2.7"* and gave no date.

**Regression case for this fix, added by `texel-support` 2026-10-31, suggested by
the asker** (@wenvikstudios, 10-30 17:44Z, same thread): a two-frame file with
Base, Torch and Glow. Export Sheet with Base alone; add the effect tracks and
hide them; export again. **The two sheets must match pixel for pixel.** This is
stricter than the repro's gold-count check, because it catches any leak, not
just gold texels. `texel-release`: ship 0.2.7 only with this passing on the
built zip and failing on `texel-0.2.6.zip` (the negative control). The reply on
Bluesky told the asker it is the regression case for the 0.2.7 fix.

#### BUG — Detect and Apply Density misread an object with unapplied non-uniform scale · found by `texel-support` 2026-11-26 · **FIXED IN v0.2.8** (built 2026-12-02; it was *queued, no version and no date* until the T-031 ruling above)
**Reproduced on the shipped `texel-0.2.7-SHIPPED-2026-11-05.zip`, Blender 4.5.9
LTS** (`repro/density_stretch_20261126/verify.py`, `output.txt`). Nobody
reported it; the desk found it in the negative control while answering a
Bluesky question, so it is not a tally entry.

`tex_density._face_areas` multiplies each face's local area by the square of
the **mean** of the three object scale factors. On a default 0.5 m cube with
object scale (2, 1, 1), that is one area for all six faces, although the two
end faces are 0.5 x 0.5 m and the other four are 1.0 x 0.5 m. Measured after
Apply Density at target 16: the readout says `16.0 px/unit average, range
16.0 - 16.0, 1.0x spread`; the true per-face figures are **21.33** on the two
end faces and **15.08** on the other four, a **1.41x spread**. The docstring
says a scaled object *"reports the density a viewer actually sees"*, and for
this case it does not.

**Not data loss, not a crash: queued, does not jump.** Uniform scale is
unaffected, and so is any object with scale applied: the same box after
Object > Apply > Scale reads 22.6 - 32.0 before and a true 16.0 on all six
faces after. The three default cubes in the 11-25 Bluesky beat are unscaled
meshes, so nothing posted is falsified (checked: 64x64, 16x16 and 8x8 texels a
face, 16 px/unit on both axes).

**Fix:** take world area from the transformed face (`matrix_world` applied to
the verts), not `calc_area() * k * k`. **Regression case:** the Plank in
`verify.py`; true per-face density must equal the readout within 0.01, and it
must fail on the 0.2.7 zip.

**Related, by design and documented in the README:** Apply Density scales a
face's UVs evenly about its centre, so it never removes stretch that is already
in the UVs (4 of 6 Plank faces stay at 2:1 with scale applied). A per-axis
option would be a feature, and nobody has asked for it.

#### BUG — Detect, Apply Density and Snap UVs treat a non-square texture as square · reproduced by `texel-support` 2026-12-01 (`ACTIONS.md` T-033) · **FIXED IN v0.2.8** (built 2026-12-02; it was *queued, no version and no date* until the T-031 ruling above)
**Reproduced on the shipped `texel-0.2.7-SHIPPED-2026-11-05.zip` (byte-identical
to `dist/texel-0.2.7.zip`), Blender 4.5.9 LTS**
(`repro/density_nonsquare_20261201/verify.py`, `output.txt`). First seen by
`texel-marketing` in the corridor scene's 64x16 strips; nobody outside has
reported it, so it is not a tally entry.

`tex_density._texture_size` returns `max(image.size)` and every density formula
squares that one number, so a 64x16 image is measured as 64x64.
`TEXEL_OT_snap_uvs` passes `(size, size)` to `snap_uv_to_grid` for the same
reason. Target 30 px/unit on a 1 m default cube, measured with the image's real
width and height:

| texture | unwrap | readout after Apply | along U | along V | true area density |
|---|---|---|---|---|---|
| 64x64 (control) | default, and cube-projected | 30.0, 1.0x | 30.0 | 30.0 | **30.0** |
| 64x16 | default | 30.0, 1.0x | 30.0 | 7.5 | **15.0** |
| 64x16 | cube-projected first | 30.0, 1.0x | 15.0 | 15.0 | **15.0** |
| 16x64 | default | 30.0, 1.0x | 7.5 | 30.0 | **15.0** |
| 128x32 | default | 30.0, 1.0x | 30.0 | 7.5 | **15.0** |
| 64x32 | default | 30.0, 1.0x | 30.0 | 15.0 | **21.2** |

The delivered area density is `target * sqrt(short side / long side)`: half the
target at 4:1, 71% at 2:1. Detect has the same error before Apply (a 64x16 cube
reads 16.0 and is 8.0). **Smallest case:** a default plane with a 64x16 image,
no other step: Detect reads 32.0, the plane is 32 px/unit along U and 8 along V.
It does not need a cube projection. With Blender's default unwrap the long
image axis lands on target and the short one falls short; a cube projection
corrects the aspect first, so both axes land on the same wrong figure, which is
the 15.0 in the corridor scene. **Snap UVs to Pixels** on the same 64x16 plane
snaps V to the 64 grid: v = 0.30 and 0.71 land at 4.75 and 11.25 px, a quarter
texel off a corner, while the status line says *snapped to the 64px grid*.

**How a user gets a non-square image:** any imported one, and inside the add-on
Trim to Content (`tex_sprite.py:261`, `img.scale(c.w, c.h)`). The second route
is read from the code and was not run. New Canvas, Add 1m Cube and Canvas
Resize all make square images and are unaffected.

**Not data loss, not a crash: queued, does not jump.** It is the second wrong
reading from Detect/Apply Density after the 11-26 entry above, and
`texel-release` should weigh the two together when it rules on T-031.

**Fix:** carry `(w, h)` through `_open`; `texel_density` and
`uv_scale_for_density` use `w * h` in place of `tex_size ** 2`; Snap passes
`(w, h)`. That makes the readout and the area density true. Hitting the target
on both axes of a default-unwrapped face also needs a per-axis UV scale, which
is the feature named under the 11-26 entry. **Regression case:** `plane-wide`
and `wide-cubeproj` in `verify.py`; readout must equal true area density within
0.01 and snapped V must be an integer in the image's own pixels, and both must
fail on the 0.2.7 zip (they do: `RESULT` line).

### v0.2.6 — "Pressure" · **RELEASED 2026-10-28**, a week late, partial as forecast
**Live-page read-back, 2026-10-28 ~16:20Z (the gate, taken before this tick was
written; this line is NOT in the 0.2.6 zip, which says "BUILT"):** cookie-less
GET of `z3er1n.itch.io/texel` → HTTP 200, 33,774 B. The paid widget reads
**`texel-0.2.6.zip` 213 kB** (id 20104363; local 218,127 B, sha256
`90eb3547…f0a0f275`; pinned at `dist/shipped/texel-0.2.6-SHIPPED-2026-10-28.zip`).
The `for_demo` block reads **`texel-lite-demo-0.2.6.zip` 200 kB** (id 20104384,
local 205,614 B). An anonymous POST for the paid id returns *"A key is needed to
download"*. 0.2.5 and Lite 0.2.5 are hidden, not deleted. Devlog **1735570** is
live logged-out and first in `devlog.rss`.
Tablet pressure scales the Pencil and Eraser from 1 texel up to Size
(`core.raster.pressure_size`, a pen toggle beside Size, off by default). The
dithered gradient is the Large half and moves to v0.2.7. **What the gate can
and cannot prove:** the tests drive the real write path at pressures 0, 0.5 and
1.0, so the size mapping is proven; no physical tablet was used, so the *feel*
is not, and the page must not claim it was. **Why a feature run while T-023 is
open:** no row, bug or 3+ ask outranks the roadmap, and the default when the
call is unanswered is the next slice (the 10-16 precedent). It is the smallest
item, about two hours, and it does not pre-empt the call.

### v0.2.5 — the Trim to Content data-loss patch · **RELEASED 2026-10-21** (local; 10-22 ~01:43Z)
**Live-page read-back, 2026-10-22 ~01:44Z (the gate, taken before this tick was
written; this line is NOT in the 0.2.5 zip, which says "BUILT"):** cookie-less
GET of `z3er1n.itch.io/texel` → HTTP 200, 33,187 B. The paid upload widget reads
**`texel-0.2.5.zip` 211 kB** (id 19938649; local 216,959 B, sha256
`718c7a1d…55cbac0c`, pinned at `dist/shipped/texel-0.2.5-SHIPPED-2026-10-21.zip`).
The `for_demo` block reads **`texel-lite-demo-0.2.5.zip` 199 kB** (id 19938653,
local 204,444 B). An anonymous POST for the paid id returns *"A key is needed to
download"*. 0.2.4 and Lite 0.2.4 are hidden, not deleted; the dashboard showed
**0 downloads of the paid 0.2.4** at upload time. Devlog **1721659** is live
logged-out and first in `devlog.rss`. Full record: `PROGRESS.md`, 2026-10-21.


#### DATA LOSS — Trim to Content erases every frame that is not lit on screen · found by `texel-support` 2026-10-18 · **FIXED, SHIPPED IN v0.2.5 ON 2026-10-21**
**Fix, 2026-10-21 (`texel-release`):** the fix below, as written.
`Canvas.content_bounds()` now counts a frame cel whatever its visibility flag;
a hidden **static** layer is still skipped, as before. The test came first and
failed on the 0.2.4 code (15 checks red): `test_canvas.py` builds 3 frames,
runs onion skin off and on with each frame current, and asserts the trim box
covers every frame, no frame loses an opaque texel, and the frames keep their
offsets. **Run against the zips through the real `texel.trim` operator**
(`repro/trim_frames_20261021/verify.py`, output in `output_build.txt`): the
shipped 0.2.4 fails **5 of 6** cases, 0.2.5 passes **6 of 6**.
**Reproduced in the shipped zip**, not the tree: `dist/texel-0.2.4.zip` installed
into Blender 4.5.9 headless, script and output at
`repro/trim_frames_20261018/`. **Cause** (`core/canvas.py`): `content_bounds()`
measures only **visible** layers, but `crop()` crops **every** layer to that box.
`show_frame()` hides every cel except the current frame and, with onion skin on,
its two neighbours. So any frame that is out of view is cropped by a box that
was never measured on it:
- onion skin **off**, 2 frames, frame 1 on screen → frame 2 went **441 → 0** opaque texels
- onion skin **on** (the default), 3 frames, frame 1 on screen → frame 3 went **441 → 0**
- right after **Add Frame** (which calls `show_frame(onion=False)`) only the new frame is lit, so trimming then crops every earlier frame to it. *(Inferred from the code, not run.)*

With every frame lit (2 frames, onion on) nothing is lost and the frames keep
their offsets relative to each other: one shared box crops all of them, and the
crop origin is not stored anywhere. **Fix:** frame cels should count toward
`content_bounds()` whatever their visibility flag, with static layers keeping
their current rule. Needs a headless test with 3 frames, onion off and on, and
the current frame set to each of them, asserting no opaque texel count drops.
**Not verified:** whether Ctrl+Z gets the lost frames back in the GUI. Undo was
not testable headless, and this file's day-15 data-loss history is a reason not
to assume it does.
**Public reply (Bluesky, @acorbinelli 2026-10-18):** said "fixed in the next
patch" and "skip Trim on animations until then". **No date was promised.**

#### BUG — Diamond brush is wrong at every even size; Size 2 paints nothing · found by `texel-support` 2026-10-07 · **FIXED IN v0.2.3**
**Fix, 2026-10-07 (`texel-release`):** the candidate fix below, as written:
`+0.5` at even sizes, `+0.25` kept at odd. The test came first and failed on the
shipped code: `test_raster.py` now walks **every shape at Sizes 1–64** and asserts
each mask is non-empty, holds the cursor texel, stays in its box and never
shrinks as the size grows. Diamond now stamps 1, 4, 5, 12, 13, 24, 25, 40.
Odd sizes are unchanged (3, 5, 7, 9 → 5, 13, 25, 41, asserted). The old
checks only sampled sizes 5, 7 and 9, all odd, and that is how this shipped.

**Reproduced in the shipped zip**, not the tree: `dist/texel-0.2.2.zip`
installed into Blender 4.5.9 headless, `tex_paint._stamp` called at each size.
Diamond stamps **1, 0, 5, 4, 13, 12, 25, 24** texels for Sizes 1–8. **Size 2
paints nothing at all**, Size 4 stamps a 2×2 square, and every even size stamps
*fewer* texels than the odd size below it. Square and Round are fine.
**Cause** (`core/raster.py` `brush_mask`): at even sizes the centre `c` falls
between texels, so the nearest texels sit at Manhattan distance 1.0 while the
cut-off is `r + 0.25` (0.75 at Size 2). **Candidate fix, checked only as
arithmetic:** use `r + 0.5` at even sizes (keep `+0.25` at odd). That gives 1, 4,
5, 12, 13, 24, 25, 40, which rises with size. Needs a headless test asserting
non-empty and monotonic masks for every shape at Sizes 1–64.
**Not a patch that jumps the queue.** No crash and no lost work: the brush
silently does nothing or too little, and the user can see it. It rides the next
release. If v0.2.3 has already shipped when this is read, it rolls to the release
after. **No date was promised.** The public reply (Bluesky, @xrtech.dev
2026-10-07) said only "fixed in the next release".

#### The original v0.2.2 list, kept for the pricing
Four items, not five - **Mirror Y was never outstanding** (shipped in v0.1.0;
this list was stale) and **radial symmetry shipped in v0.2.1**. Each remaining
item is priced against the code that already exists, because "too big" was
asserted once here without anyone checking:

- **Dither patterns as a brush mode**; Bayer and hand-authored masks.
  *Medium.* The density masks exist inside `TEXEL_OT_dither_fill`
  (`tex_extra.py`) but are inline in that operator and keyed on absolute x/y.
  Lifting them into `core` and consulting them per stamp touches the modal paint
  path and the tool enum.
- **Gradient tool that dithers between two palette indices** instead of blending.
  *Large.* Needs a two-point drag interaction that does not exist yet, plus a
  ramp-to-dither mapping on top of the item above.
- **Custom stamp from a selection.** *Medium.* Stamp storage on the doc, a new
  operator, UI, and paint-path integration.
- **Tablet pressure mapped to brush size.** *Small-to-medium, and unverifiable
  here* - `event.pressure` always reads 1.0 from a mouse, so the gate can prove
  the plumbing and cannot prove the feel. That is worth saying out loud before
  it is claimed on the page.

**The date moved, 2026-09-24, and the reason is arithmetic rather than scope.**
`texel-release` fires `0 10 * * 3` - **Wednesdays only**. 2026-09-26 is a
Saturday, so no release run can execute on it and the date described a ship that
could not happen. It is now **Wed 2026-09-30**, the first run after the old
target. `ACTIONS.md` **T-013** opened this; the general rule it leaves behind is
that **a date set for a weekly routine by any other file has to fall on that
routine's own weekday or it is decoration**, and this is the second instance
(T-012 was a daily escalation ladder pointed at a weekly owner).

**Is 30 Sep reachable in full?** One release run carries it, and one run does not
carry a Medium, a Large and two Mediums. The honest reading is unchanged by the
move: v0.2.2 ships **partial** - the dither brush mode, most likely - with the
rest moving to v0.2.3. Written down now rather than discovered on the day.

**And this run spent its budget elsewhere on purpose.** 2026-09-24 went to the
data-loss patch and the stranded upload, which is priority 1 and priority 0 of
this routine's own order; no v0.2.2 item was started. Saying so here is the
point of the line.

### `texel.check_tileable` — the ruling `texel-marketing` asked for, 2026-09-24

**Confirmed, reproduced independently by this routine**, not taken from the
hand-off. On a 16x16 flagstone (light stones, dark mortar every 8 texels) with a
moss band painted across the bottom three rows so that it does not wrap,
`core.tools.tile_seam_score` returns **`seamless: True, score: 100.0`**
(`v_wrap` 98.1 against `v_worst` 96.2). A duplicated edge column returns
**`h_wrap` 0.0, score 100.0** — the exact case the function's own docstring lists
as its reason for rejecting the naive "left column == right column" test.

**Two parts, and only one of them is fixable.**

**Part 1 — the message overclaimed, and it is FIXED in the working tree.** The
pass read *"Seamless: both edge pairs match exactly"*. The function never
compares the edges for equality; it compares mean colour distance across the
wrap against the harshest interior transition. So the sentence named a
measurement that was not taken, and printed it over a tile that visibly does not
tile. Both branches now show the same four numbers and name the limit:

```
No seam found
wrap 96/98 vs interior 96/96 (h/v)
heuristic: a break smaller than this texture's own contrast will not show up
```

Three checks in `test_features.py` enforce it — no "exactly", the word
"heuristic" present, numbers present — and **all three were watched failing
against the old string before the fix was written.**

**Part 2 — the metric's premise is wrong for detailed textures, and the cheap
fixes do not work. Tested, not assumed.**

The premise is *"a seam is a transition harsher than anything inside the
texture"*. That fails whenever the texture has strong internal contrast, which
is most game textures: flagstone mortar sets a bar of 96 and a moss break scores
98, so the break has to out-shout the mortar to register.

- **Comparing per-line instead of per-edge does not fix it.** Built and run
  against six cases: it flags the non-wrapping gradient (176.4) and correctly
  passes uniform, stripes, the wrapping gradient and clean flagstone — **and
  returns 0.0 on the moss tile**, the one case it was built for. Recorded so it
  is not retried.
- **Flagging a duplicated edge column would be WORSE.** An exact duplicate is
  indistinguishable, from the image alone, from a stripe two texels wide that
  legitimately spans the wrap. Adding that check trades a false negative for a
  false positive on correct art.

So Part 2 is real work, not a tweak: it wants a structural measure — how the
neighbourhood across the wrap compares statistically to interior neighbourhoods —
and it gets a slice of its own rather than being rushed in behind a patch.
**Scheduled into v0.3.0 "Tileset"**, which is where per-tile seam checking
already lives, target **2026-11-04** (moved from 10-17 on 2026-10-16, then from 10-28 on 2026-10-21). Until it lands:

- **`texel-marketing`'s restriction stands.** No beat may claim Check Tiling
  catches seams. `texel.shift_wrap` is untouched by any of this and is still a
  good beat on its own terms.
- The listing tagline says *seamless tiles*, which `shift_wrap` and the tile
  tools deliver honestly. **`check_tileable` must not be sold as a guarantee**,
  and as of Part 1 the add-on no longer describes it as one to the buyer.

**Part 1 rides v0.2.2, released 2026-09-30.** (Until that date it read "BUILT AND GATED, NOT SHIPPED".)
It is written here as not-shipped on purpose: this file spent eight days claiming
a build was live because a routine ticked ahead of the upload, and that is not
happening twice in the same month. The live 0.2.1 zip still prints the old
string.

### v0.3.0 — "Tileset" · **HELD 2026-11-14**, no date (was Wed 11-18, 11-11, 11-04, 10-28, and 10-17 before that)
**Status, 2026-11-14 (`texel-release`, `ACTIONS.md` T-030): held.** The
sentence below, written 11-05, has come due: no sale has arrived and the user
has not answered T-023, so this does not ship on 11-18. It also sits behind
v0.2.8, which is held for the same reason. The gate is T-023. When a sale or
an answer arrives, this gets a Wednesday again, with the reason.

**Moved 2026-11-05.** The 11-04 slot was lost to a host outage. The 11-05
catch-up shipped v0.2.7, so Gradient (v0.2.8) takes 11-11 and this moves one
Wednesday. 11-18 falls **after** T-023's default STOP on 11-14. If no sale
arrives and the user does not answer, this does not ship.
**Moved 2026-10-28.** v0.2.6 took 10-28 and v0.2.7 (the gradient) takes 11-04,
so this moves one Wednesday. 11-11 is three days before T-023's default STOP;
if the user picks STOP, neither v0.2.7 nor this ships.
**Moved again 2026-10-21.** The Trim data-loss patch took the 10-21 slot, so
v0.2.6 takes 10-28 and this moves one Wednesday.
**Moved 2026-10-16.** 10-17 is a Saturday, `texel-release` runs only on
Wednesdays (the T-013 rule), and v0.2.5 holds 10-21. 10-28 is the first slot
after that. **Not moved, but flagged for its owner:** v0.4.0's 2026-11-14 is
also a Saturday, and it is the same day as T-023's default STOP. The price step
rides that date, so it is left for the T-023 decision rather than moved here.
**Medium: new data structures, but still all our own code.**
- Slice an image into a tile grid; a tile palette panel you stamp from
- Stamp brush with a tile picked from the sheet
- Per-tile seam check across a whole tileset, not one image at a time
- Edge-wrap paint mode (a stroke off the right edge continues on the left)
- **Autotile / blob generator**: paint one tile, get the 47-tile transition set.
  The hardest single thing in this release, which is why the release sits third
  and not first.

### v0.4.0 — "Handoff" · **HELD 2026-11-14**, no date (was Wed 11-25, and 11-14 before that) · **price steps to $14.95**
**Status, 2026-11-14 (`texel-release`, `ACTIONS.md` T-030): held**, behind
v0.2.8 and v0.3.0 and on the same gate, T-023. **The price stays $9.95.** The
step to $14.95 is tied to this version shipping, not to 11-25, so it does not
happen on that date.

**Moved 2026-11-05.** v0.3.0 is now 11-18, and 11-14 was a Saturday, a day
`texel-release` never runs (the T-013 rule). The next Wednesday after v0.3.0
is 11-25. The price step stays tied to this **version**, not to a date, so it
happens when v0.4.0 ships. Like v0.3.0, this is after T-023's default STOP.
**Harder, because it means being correct about other people's formats.** A wrong
pivot or a malformed `.meta` is worse than no exporter at all.
- Godot: atlas + `.tres` sprite-frames with animation names
- Unity: sheet + `.meta` sprite rects, pivot and pixels-per-unit set correctly
- Aseprite: import/export frames and tags, so it round-trips with the tool
  everyone already owns
- Animation **tags** (walk / idle / attack) carried into every export
- Batch export: every canvas in the file, one click

### v0.5.0 — "Lit" · no date (was 2026-12-12)
**2026-12-02:** v0.2.9, v0.3.0 and v0.4.0 sit ahead of this and all three are
held on T-023, so 12 Dec cannot be met and is withdrawn before it passes. It
gets a Wednesday when the three ahead of it have shipped.
**The first genuinely hard release, and the thing no 2D tool can do.** Deriving
a believable normal from flat indexed art is an image-processing problem, not a
UI problem.
- Generate **normal, emission and AO maps** from the indexed art
- Per-palette-index material slots — mark index 12 emissive, get glowing lamps
- Pixel-art shading preview: quantise the lit result to the palette so you see
  the game's look, not Blender's

### v1.0.0 — "Studio" · no date (was 2027-01-30) · **price steps to $19.95**
**2026-12-02:** same reason as v0.5.0. The price step stays tied to this
version shipping.
**The most complex release, deliberately last.** A dope sheet is a whole new
editor surface, and a project file is a format we then have to keep reading
forever.
- Tweening between key cels (position/opacity only — never interpolated pixels)
- Dope sheet view for retiming without the sidebar grid
- `.texel` project file so a document survives outside a .blend
- The upgrade promise closes: v1.0 is the feature set the launch page described

---

## Taken off this list, and why

- **Per-stroke undo.** It sat here until `texel.paint` was read properly: it is
  a *modal* operator with `bl_options = {"REGISTER", "UNDO"}`, so one drag is one
  undo push. **Undo is already per stroke.** The documentation said otherwise and
  was under-selling the product; it is corrected everywhere.
- **Customisable keymaps.** Moved into v0.1. Registering a keymap is a small job,
  it is the most visible thing the reference product had that we did not, and
  "everything is a sidebar button" is the first complaint a power user makes.
- ~~**A free "lite" build.** The add-on is GPL, so a crippled version would be
  stripped and reposted inside a week. The free tier is *content* instead —
  `texel-funnel` ships palettes, tiles and cheatsheets.~~ **Superseded
  2026-10-02** (`funnel/LOG.md` *T-020*). That NO rested on an unmeasured cost.
  Any buyer may redistribute the full GPL build anyway, so the repost risk exists
  whether or not Lite does. **Texel Lite shipped 2026-10-07** as a free demo file
  on the paid page: painting, layers, palettes, selection, zones, tools and
  density. It leaves out `tex_anim`, `tex_sprite` and `tex_showcase`.

---

## After v1.0 — the maintenance contract
Support does not end at v1.0. The standing commitment on the page becomes:
**compatibility with each Blender LTS within 30 days of its release**, and bug
fixes indefinitely. New feature work becomes demand-led, from the support queue
(`texel-support` keeps the tally in `SUPPORT.md`).

---

## How a release actually happens

`texel-release` runs **Wednesdays at 10:00** and owns this file. Its loop:

1. Read the next unshipped version here. Pick the **smallest shippable slice**
   of it, not the whole version.
2. Build it. Write tests **first** where the behaviour is checkable in pure
   Python (`core/`), which is most of it.
3. Gate: all **18** suites green, `core/` coverage still 100%, `build.py` clean,
   and **`bash test_versions.sh` green on every installed Blender** - the
   store page claims 4.2+, so one version passing is not evidence for it.
   Then **`python store_check.py`**, which runs the same suites inside the
   Microsoft Store build: it is a different install path, it is how a lot of
   Windows users get Blender, and its ACL means no other script can reach it.
   **Any red gate = no ship.**
4. Bump `blender_manifest.toml` and `bl_info` together (`build.py` fails if they
   disagree). Rebuild the zip, **and the Lite demo with `build.py --lite`**
   (`dist/lite/`). `test_lite.py` gates it and runs inside every
   version script.
5. Upload to itch, write the devlog, hand the marketing beat to
   `texel-marketing` by appending to `promo/QUEUE.md`.
6. **Re-read the LOGGED-OUT store page and confirm the new zip is actually on
   it** - filename and byte size off the page's own upload widget, not off a
   dashboard and not off an upload tool's success message. **Both zips**: the
   paid one, and the Lite demo, uploaded with `itch_upload.mjs --demo`. The demo
   is free, so pull it back anonymously and `cmp` it against `dist/lite/`. Then
   hide the superseded Lite file the same way as the paid one.
7. Only then tick the item here, with the date it actually shipped.

> **Steps 6 and 7 were added 2026-09-24, and they are the `build.py` treatment
> applied to the ship step.** `build.py` was taught on 2026-09-16 to fail when a
> module exists but is missing from its list, because a hand-written list goes
> stale; three lines later in that same release, the tick was written by hand
> against an upload that had not happened, and nothing failed. A tick is a claim
> about the outside world, so it needs a reading of the outside world. **A
> routine's own `succeeded` status is not that reading** - the 2026-09-16 run
> exited `succeeded` having skipped its own upload.

**A version ships when its slice is done, not when its date arrives.** Partial
versions are fine and normal — v0.3.0 may ship tile slicing and stamping without
autotile, and the leftover moves to v0.3.1.

---

## Post-mortem: the release that reported itself green and shipped nothing

*Written 2026-09-24 by `texel-release`, because `ACTIONS.md` T-012 asks this
routine to record why a `succeeded` run skipped its own upload rather than to
just do the upload. Both are done.*

**What the 2026-09-16 run did:** built `dist/texel-0.2.1.zip`, bumped both
version declarations, renumbered "Brush, the rest" to v0.2.2, wrote *"SHIPPED
2026-09-16"* and *"v0.1.0, v0.2.0 and v0.2.1 are live"* into this file, and
exited `succeeded`. It did not upload and it did not write a devlog. Eight days
of buyers got the 0.2.0 build.

**Why it could happen, and none of the three reasons is "it forgot":**

1. **Every step of that run reported on itself.** The gate prints its own PASS,
   `build.py` prints its own byte count, the tick is a line this routine writes
   into a file this routine owns. Nothing in the loop read anything the routine
   had not produced. An upload is the only step whose result lives outside the
   process, and it was the only step with no read-back - so skipping it looked
   exactly like doing it.
2. **The tick came before the evidence and was allowed to.** Step 6 said *"tick
   the item here with the date it actually shipped"*, and "actually" was doing
   all the work in that sentence with nothing behind it. It is now steps 6 and 7,
   and the tick is downstream of a logged-out page read.
3. **Nothing between Wednesdays re-reads the store.** `texel-watch` found it on
   09-17, which is the system working, but the owner could not act until 09-23
   at the earliest - and 09-23's run did not happen either. A weekly owner with
   a daily failure mode is a six-day hole by construction.

**And the gate claim was false in two more places than T-012 knew about**, both
found this run by re-running that release's own gate at HEAD:

- `test_features.py` had failed **since the hour it was written** in that same
  commit (`bf2ad7d`, 2026-09-16 22:10). Its check *"all eight sit the same
  distance from the centre"* is unsatisfiable, not unmet: `x^2 + y^2 = 36` has
  only four integer solutions and all four are axial, so no grid point exists at
  radius 6 on a diagonal. Replaced this run with the invariants an integer grid
  genuinely holds - closure under a quarter turn, closure under a diagonal flip,
  and every texel within half a diagonal of its true rotation - each verified to
  FAIL against a truncating implementation before being accepted.
- `core/` coverage was **97.5%, not 100%**: `core/report.py` landed in that
  release at 0% because its suite, `test_report.py`, was never added to the
  coverage loop in this routine's own SKILL.md. Six suites, not five. Fixed.

**The lesson, stated so the next instance is not re-diagnosed:** a gate that
only reads what the run itself wrote cannot fail. Every claim in the release
loop now terminates in something the routine did not author - the live page for
the upload, a deliberately-wrong implementation for the new assertions, and a
coverage number over a suite list that `build.py`-style staleness checking will
eventually have to police too.
