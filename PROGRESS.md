# TEXEL (working name) — where the build is up to

A **re-implementation** of the pixel-art-texture-painting category for Blender,
for the Pixelkiln line. Same method as `App_generation/obscura` (a
re-implementation of Pixel Pumper): the user owns the reference, we extracted a
behavioural spec from it, and we write our own code against that spec.

**Reference:** Pixel Art Studio v1.1.1–1.1.5 by Alfred Reinold Baudisch
(GPL-3.0-or-later). Owned by the user. **No implementation is copied** — the
evidence is `reference/api-surface.txt`, the API surface only (what it does, not
how), extracted by AST walk. Our add-on is GPL-3.0 because every Blender add-on
using `bpy` must be, exactly like AssetDrop.

> **2026-09-09 — settled.** The comparison *harness* was stripped on the user's
> instruction: `compare.py` (which loaded the reference's rasteriser and diffed
> its output against ours), `compare_run.py` (which installed and enabled it
> inside Blender), both run logs, and `count_ops.py`'s second column. The
> `LISTING.md` lines that anchored our operator count and our price to that
> product went too; neither had ever been published.
>
> **`reference/api-surface.txt` was restored and is kept as the record** — it is
> the evidence for the "no implementation is copied" claim above, and deleting it
> would leave that claim standing with nothing behind it. It is frozen, it never
> ships (verified: 0 files and 0 mentions across both shipped zips), and it must
> never feed a comparison again. See `reference/README.md`.
>
> Texel is not positioned against anything and is not derived from anything
> (standing rule, `promo/POSTED.md`). This paragraph is a **provenance record**,
> not a marketing frame, and that is why it stays.

## Run the tests

```
py -3 test_raster.py
py -3 test_canvas.py
"C:\Users\opule\tools\blender-4.5.9-windows-x64\blender.exe" --background --factory-startup --python test_blender.py
```

## Status: BUILT AND VERIFIED. Not uploaded.

**1,597 lines of our own code. Six test suites, all green.**

| Suite | Where | Covers |
|---|---|---|
| `test_raster.py` | plain python | line, pixel-perfect, rect, ellipse, flood fill, UV/texel maths |
| `test_canvas.py` | plain python | indexed canvas, layer stack, merge/move, Blender float export |
| `test_palette.py` | plain python | .gpl / .hex / Lospec JSON parsing, round trip, frequency ranking |
| `test_blender.py` | Blender 4.5.9 | the core drives a live bpy Image, orientation, palette swap, 512x512 in 80 ms |
| `test_addon.py` | Blender 4.5.9 | registers, all 15 operators, canvas ops, density maths against a real cube |
| `test_install.py` | Blender 4.5.9 | **the built zip installs and paints** - the only test that proves what a buyer does |

Run them all:
```
py -3 test_raster.py && py -3 test_canvas.py && py -3 test_palette.py
blender --background --factory-startup --python test_addon.py
blender --background --factory-startup --python test_install.py
```

### Density maths verified against ground truth
A 2 m cube on a 64 px texture measures **8.0 px/unit**; asking for 16.0 and
re-measuring returns **16.0**; snapping puts all 24 UVs on the texel grid.

## Shipping artefacts
- `dist/texel-0.1.0.zip` - 23.3 KB, 17 files, install-verified
- `store/cover_630x500.png` - house pipeline (HTML/CSS -> render.mjs, brand fonts), checked at 315 px browse size
- `shots/hero.png` - Cycles render, textured **through Texel's own core** - if the add-on could not paint, that image could not exist
- `README.md` (ships in the zip) · `LISTING.md` (store copy)

## The architectural bet
**Indexed canvas** - one byte per pixel into a palette, not RGBA per layer.
Palette swap is O(palette) and exact; a 512x512 layer is 256 KB not 1 MB.

## Why we beat the reference on structure
Their `ps_session.py` is **5,067 lines - 29% of the add-on - and changed in
every one of five releases**. They added a 606-line hot-reload harness to fight
Blender. Our largest module is 203 lines and `core/` has no `bpy` in it at all,
which is why three of six suites run without launching Blender.

## Bugs the tests caught (all would have shipped silently)
1. `pixel_perfect` is for freehand strokes, not `line()` output - our Bresenham
   steps diagonally and emits no L-corners.
2. **Layer stack order was inconsistent** - `flatten()` said index 0 was top,
   `add_layer`/`merge_down` said bottom. Would have corrupted every merge.
3. The raster test's summary ran before an appended block, so those failures
   could not fail the build.
4. Store cover clipped "CRISP IN THE VIEWPORT" at the frame edge.

## Advertising: five shots, one capability each
The first cut of the promo material had a logic hole worth writing down: a
character sprite was mapped onto a cube as if it were a tile. Nobody wraps a man
with a torch around a crate. The set was rebuilt so each shot looks like a genre
our buyers actually ship, and argues one capability:

| shot | genre | what it proves |
|---|---|---|
| `dungeon` | side-scroller corridor | ANIMATION - the walk cycle as a sprite moving through the tiles |
| `temple` | isometric ARPG chamber | SEAMLESS TILING - one tile across a whole room, seam score printed |
| `hangar` | sci-fi bay | PALETTE SWAP - one texture, three palettes, no repainting |
| `market` | top-down exterior | TEXEL DENSITY - huge ground and hand-sized props at one px/unit |
| `shrine` | symmetric facade | MIRROR SYMMETRY - drawn as one half |

Every texture in every shot is painted by Texel's operators inside
`gameshots.py`, and each tile's seam score is measured and printed at build
time rather than assumed.

## Bugs the promo work caught in the PRODUCT
Making the advertisement is the only reason these were found - all four were
real defects a buyer would have hit on day one.
1. **A track added after a character painted over it.** `add_track` appended
   cels, so a background landed on top of the thing it was meant to sit behind.
   Fixed with `_sort_cels()`, a `bottom=` option and a new `texel.track_move`
   operator with arrows in the cel grid.
2. **Onion skin ghosted every track.** Two translucent copies of an opaque
   backdrop over the drawing turned the canvas to soup. Now it ghosts only the
   track being edited - you want to see where the character was, not where the
   wall was.
3. **The Layers panel listed every cel.** Four tracks across eight frames is
   thirty-two rows, thirty-one of them about a moment you are not looking at.
   It now lists the current frame's cels plus static layers.
4. **The cel grid's frame numbers did not line up with its columns**, because
   the track rows carried two extra arrow buttons. Both rows now use identical
   splits.

## Mistakes made while shooting, recorded so they are not repeated
- **Area lights left visible to camera** render as flat white rectangles. The
  hangar shot was a blank wall until `visible_camera = False`.
- **A corridor with no end bulkhead** sends the camera at empty space. Second
  time this exact mistake has been made on this product.
- **A 64px tile at 26 px/unit spans 2.5 world units**, so every pattern read
  enormous next to a crate. Pixel-art games put a tile at roughly a metre;
  40-50 px/unit is the usable band here.
- **Blender's default cube unwrap lays side faces on their side**, so a 16x8
  brick renders as an 8x16 plank and a stone wall reads as fencing.
- **A palette swap that only touches the datablock renders as the original**,
  because the PNG was already written and Cycles reads the file. Re-save.
- **A lamp next to a sprite card blows the flame past 1.0** before the view
  transform sees it. Sprites are unlit billboards - emission plus a transparent
  BSDF - which is also how they work in the games this is sold into.

## The worst defect found so far, and it was found by writing the manual

Writing the buyer's getting-started guide meant naming the buttons. There was no
button. **56 of the 92 operators were registered but drawn in no panel** — a
buyer could only reach 39% of what they had paid for, and only through F3 search
if they knew the operator existed at all.

Registered but invisible: the entire Setup group (Add 1m Cube, Pixel Art Unwrap,
Texel Workspace, viewport setup, the pixel grid), the entire selection and
clipboard group, the entire Density Zones group, canvas flip/rotate/resize,
Check Tiling, Generate Ramp, palette sort/clear, layer duplicate/group, custom
brushes, dither fill, outline, file round-trip. All of it built, tested and
shipped; none of it findable.

**Fixed by adding five panels** — Select, Canvas and File in the Image Editor;
Setup and Density Zones in the 3D viewport — and folding the rest into the
panels that already existed. **92 of 92 operators now have a button.** A phantom
reference to a non-existent `texel.save_canvas` was found and removed in the
same pass.

### Why every existing suite missed it
All eleven of them registered operators and called them. **Not one drew a
panel.** Blender does not hand a `draw()` exception to Python — it catches it,
prints a traceback to stderr and renders an error box on screen — so a panel
referencing a property that does not exist leaves every test green.

`test_panels.py` is the twelfth suite. It runs a real GUI, opens both sidebars,
forces the Texel tab, and steps through nine UI states that change what gets
drawn (frames present, onion skin on, brush > 1, rect vs fill tool, a status
line to dismiss). The gate is the console:

    blender --factory-startup --python test_panels.py 2>&1 | grep -i traceback

An empty grep plus `TEXEL PANELS: ALL PASS`, and the screenshots in
`shots/panels/` looked at by eye.

## After-sale material, added 2026-09-09
- **`START-HERE.html`** ships inside the zip. Self-contained, no internet, system
  fonts — because the moment a buyer needs it is the moment the download finished
  and nothing has worked yet. Install, first five minutes, the seven things that
  actually trip people up, what is in the download, updates, how to get help.
- **`mintworks_site/texel/index.html`** is the canonical support hub: the same
  guide plus the full FAQ, the roadmap and the changelog, kept current so a buyer
  on v0.1 reading it in March gets March's answers. **Built, not deployed** — it
  goes live with the launch, not before.
- The listing FAQ answers the questions the reference product's own buyers ask
  (standalone? dependencies? Blender version? shortcuts? tablet? custom shaders?
  undo? do I still unwrap?) plus the ones this product raises (GPL, refunds, the
  255-colour ceiling, no tweening, no engine importers yet).

## Keyboard shortcuts, and a measurement that nearly went the wrong way

Shortcuts were planned for v0.2 and are now in v0.1: a paint tool that makes you
reach for a sidebar button reads as a prototype in the first thirty seconds, and
registering a keymap is a small job. They go into **Blender's own keymap editor**,
so every one is rebindable by the user without code from us.

**Which keys are safe was measured, not guessed — and the first measurement lied.**
Probing `keyconfigs.default` in `--background` reported every letter free. It was
not: background Blender populates ~12 keymap items instead of **3,017**, so the
check passed by knowing nothing. Re-run in a GUI it showed `B` is
`view3d.select_box`, `C` is `view3d.select_circle`, `W` is `wm.tool_set_by_id`,
and Object Mode also owns `I`, `M`, `K`, `X`.

So the Image Editor gets the full set (B E L U C F I M D, all verified free) and
**the 3D viewport gets exactly one binding, D**, keeping every Blender default
intact. Nothing is bound to a mouse button — LEFTMOUSE is select in both editors
and an add-on that takes it is a bug report we would deserve.

`test_keys.py` re-runs that measurement on whatever Blender is installed, so a
future version that claims one of our letters fails the build instead of quietly
stomping the user.

## Two corrections to our own documentation

1. **Undo was under-sold.** Every buyer-facing document said undo is "per
   operator, not per stroke". `texel.paint` is a *modal* operator with
   `bl_options = {"REGISTER", "UNDO"}` — one drag is one undo push, so **undo is
   already per stroke**. "Per-stroke undo" came off the roadmap; it was never
   missing. Under-claiming is as wrong as over-claiming and costs sales.
2. **The panel-coverage check is now a gate**, inside `test_panels.py`: every
   non-INTERNAL operator must have a button, and no panel may reference an
   operator that does not exist. It immediately caught `texel.mirror_toggle`,
   which is shortcut plumbing and is now correctly marked INTERNAL.

## Roadmap reordered: easiest first, hardest last
v0.2 Brush · v0.3 Tileset · v0.4 Handoff · v0.5 Lit · v1.0 Studio. Ordered by
build difficulty rather than demand, because a young tool has to prove it ships —
two releases that land beat one ambitious release that slips twice — and because
stalling at v0.3 still leaves buyers with three real releases instead of half a
dope sheet.

## The end-to-end suite, and the data loss it found

Fifteen suites now. The fifteenth, `test_e2e.py`, exists because of a number:
**fourteen suites were green with 100% coverage of `core/`, and 20 of the 94
operators had never been called by any of them.** The pure-Python half was
proved and the Blender half was assumed.

It walks the product in a real GUI — setup, paint, palettes, layers, selection,
density, zones, animation, export, showcase — then stresses it, and **fails if
any registered operator goes uninvoked**. A new operator with no test now breaks
the build the day it is written.

### What it found

1. **`canvas_resize` destroyed the animation.** It rebuilt every layer as
   `Layer(name, w, h, group)` and never passed `track` or `frame` — the two
   arguments the cel model lives in. Measured before the fix:
   `frames=3 tracks=['BG','Main'] cels=6` → `frames=0 tracks=[] cels=0`.
   Silent, no error, no sensible undo. A buyer resizes a sprite, does not look
   at the frame grid for ten minutes, and has lost the afternoon. It now carries
   `tracks`, `frame_holds` and per-layer `track`/`frame`, with a regression test.
   **`canvas_resize` was one of the 20 operators nothing had ever called** — it
   was written, shipped in the zip, and never once executed.
2. **Three pixel-grid buttons could never be pressed.** Added to the 3D Setup
   panel; all three poll for an Image Editor. Moved to the Canvas panel.
3. **`palette_lospec` fetched 32 colours and said nothing.** The sidebar status
   line is the only feedback left after the toast fades.

### Eight of the twelve first-run failures were the test's own fault
Worth recording, because taking them at face value would have meant "fixing"
correct code: `flip_canvas` is `H`/`V` not `X`/`Y`; `canvas_resize` takes one
square `size`; `replace_colour` takes an index and reads the colour from the
scene; `export_layers` makes Blender images rather than files; `merge_down`
takes an index; `flood_fill` takes a `get_px` callable; and **the palette
ceiling is 255 *usable* colours plus transparent — 256 entries, one byte,
exactly right.** That last one I nearly filed as a product bug. Same failure
mode as the ellipse metric that first reported "theirs wins 5-0".

Timings on a 1024×1024 canvas: fill 0.18s, `to_rgba` 0.16s, full-canvas flood
fill 0.60s over a million texels.

## Compatibility: a claim turned into a fact

The manifest said `blender_version_min = "4.2.0"` and the store page repeated
it. That claim had been tested against exactly one build - 4.5.9 - which makes
it a claim, not a fact, and CLAUDE.md is explicit: never claim compatibility
that was not tested.

Blender 4.2.23 and 5.2.1 were downloaded (from the dotsrc mirror; blender.org
itself refuses scripted requests behind Cloudflare) and the whole gate was run
against all three:

| | 4.2.23 | 4.5.9 | 5.2.1 |
|---|---|---|---|
| 6 headless suites | pass | pass | pass |
| install test | pass | pass | pass |
| 4 GUI suites | pass | pass | pass |

**33 of 33.** Oldest supported LTS, current LTS, newest release. `test_keys` is
the one worth noting: it measures our shortcuts against each Blender's own
~3,000-item keymap, and those change between releases, so it passing on all
three is not a given. `test_e2e` - all 94 operators - is green on all three too.

`test_versions.sh` and `run_gui_versions.sh` make it repeatable, and both are
now part of `texel-release`'s gate. Adding a version is dropping a portable
folder in `tools/`.

**Still one operating system.** Windows only. The page now says exactly that
rather than implying more.

## The Microsoft Store build is no longer untested

It was the last untested install path, and a common one. `blender.exe --python`
answers **"Access is denied"** - the WindowsApps ACL - which is why every script
here skipped it.

The way in is Blender's own startup folder: it imports every `.py` in the user
`scripts/startup/`, and the app *can* be launched through the shell app alias.
`store_check.py` drops a runner there, launches, runs one suite, quits, reads
the report, repeats, and deletes the runner afterwards.

The first attempt found nothing at all, which turned out to be the useful part:
the Store build is an **MSIX package, so its `%APPDATA%` is redirected** into
`%LOCALAPPDATA%\Packages\BlenderFoundation.Blender_*\LocalCache\Roaming\`.
A buyer on the Store build has their add-ons somewhere other than where every
"where are my add-ons" answer online points. That is now in START-HERE.html.

**11 of 11 pass in the Store build**, GUI suites included, `test_install`
included. With the three portable versions that is **44 Blender suite-runs
across 4 builds**, all green.

## Launch decisions - settled 2026-09-09
1. **Price: $9.95** launch, escalating to $14.95 at v0.4 and $19.95 at v1.0,
   announced in advance. Every update free to everyone who ever bought.
2. **AI disclosure: Yes**, ticking **Code and Graphics** on itch's form. The
   written line is one sentence and never explains itself:
   *"Mintworks is an AI company - Texel's code and artwork were built with AI
   assistance."*
3. **Name: Texel**, slug `texel`, product "Texel by Pixelkiln".

## Marketing assets

**135 publishable files, 142 MB, 34 videos (4.5 minutes).** `marketing_index.py`
measures every one and writes `MARKETING.html` - the whole library on one page,
grouped by destination, videos playable with poster frames. Regenerate it rather
than keeping a list by hand.

| | files | |
|---|---|---|
| Store listing | 15 | cover, thumbnail, five gallery scenes, the stroke GIF |
| Product page | 13 | already live on mintworks.cc/texel |
| Cinematic video | 13 | the 30s reel plus ten scene clips |
| How it is made | 11 | screen-recorded build-ups |
| Asset turntables | 22 | ten objects, each spinning - two weeks of posts |
| Still library | 57 | harvested frames for ads and thumbnails |

154 working intermediates are excluded on purpose. One dead file:
`promo/texel-walkthrough.mp4` is 2 frames long - `walkthrough.py` produced a
truncated clip and nothing links to it.

## The marquee feature was a no-op, and 16 green suites did not notice

Building the promo GIF meant replaying a real freehand drag through the shipped
code. It painted **the same 69 texels with Pixel Perfect on as with it off**,
when the filter says 47.

`pixel_perfect` needs one point of lookahead, so its last point is provisional -
the next mouse event can prove it a corner. But `tex_paint._commit` only ever
stamps; it cannot take a texel back. So the provisional point was painted
immediately and, by the time the filter knew better, it was permanent. Every
corner survived. The filter's own tests passed the whole time, because they
tested the filter, not the loop calling it.

Fixed by moving the incremental discipline into the tested layer:
`core.raster.PerfectStroke` hands out only points that can no longer change and
releases the held one on mouse-up. The stroke now trails the cursor by one
texel while drawing, which is what pixel-perfect mode does in every editor that
has one. `test_raster` drives the shipped object over a 460-event drag; the
prefix-stability the fix rests on was checked over every prefix of 4,000 random
walks.

Third data-loss-class bug found by looking at output rather than exit codes,
after `canvas_resize` and the workspace rename.

## Remaining before upload
- a still of the density readout mid-measurement

---

## v0.2.0 — selection transforms, shipped 2026-09-09

The first release after launch, and a **partial** one on purpose: the selection
transform slice of "Brush" was finished and gated, so it went out seventeen days
before the v0.2 target instead of waiting for dither, stamps, symmetry and
tablet pressure. Those moved to v0.2.1, which keeps the original 26 Sep date.

**What it is.** `core.tools.scale_nearest` and `core.select.transform_region`,
plus one operator, `texel.selection_transform`, with five buttons in the Select
panel. 94 operators became 95.

Three decisions inside it that are visible to the user:

1. **The result is centred on the box it replaced.** Anchoring at a corner makes
   a rotated sprite walk across the canvas every time the button is pressed.
   Four rotations now return the art to where it started, and `test_select`
   checks the CW/CCW round trip on both the texels and the mask.
2. **The mask is transformed with the art**, not reset to the new bounding box.
   A magic-wand selection that survives a flip as a rectangle is a different
   selection, and the next operation would spill outside the shape.
3. **Downscaling samples texel centres, not corners.** Corner sampling biases
   the whole image half a destination texel toward the origin - a visible
   one-texel shift on a 16px sprite. The test that catches it is one line:
   a 4-wide row halved must be `[2, 4]`, not `[1, 3]`.

### Dead code, found by the coverage gate rather than by reading

`core/` came back at **99.5%** on the first gated run, and the missing line was
not new: `PerfectStroke.last` was a property **nothing in the product, the tests
or the promo scripts had ever called**. So the coverage gate was already red at
HEAD and v0.1.0 shipped without anyone noticing. Deleted rather than tested,
which the release brief says is the preferred answer. Back to 100%.

### The panel shipped once with two unlabelled buttons

The first layout put all five transforms in one row, which made Rotate CW and
Rotate CCW icon-only - two small arrows wedged between labelled buttons, where
the only way to tell them apart is to hover. **Every automated gate passed on
that layout**, because a button with no text is not a broken button. It was
found the way these always are: by taking a screenshot of the real sidebar and
looking at it. Relaid out as two-per-row with every button labelled, matching
the rhythm the rest of that panel already used, and the whole gate was re-run
from scratch on the corrected code before anything was uploaded a second time.

### An automation bug that took the page's download offline

`itch_upload.mjs --hide <name>` hides a superseded build. Re-uploading a
corrected zip under the **same filename** made `--hide texel-0.2.0.zip` match the
row that had just been created: itch replaces a same-named upload rather than
keeping both, so the new build was hidden and the product page briefly offered
**no download at all**. Caught by the script's own post-save reload, and by
re-fetching the public page - the check that exists precisely because a UI
success message is not evidence. `itch_upload.mjs` now refuses `--hide` for any
filename uploaded in the same run and says why.

### The gate, in full, on the code that shipped
5 headless suites · `core/` at 100.0% (997 statements, 0 missed) · 6 headless
Blender suites · the panel-draw traceback check (empty) · 4 GUI suites ·
`test_e2e` reporting **95 registered, 95 invoked** · `build.py` · `test_install`
against the built zip - all of it green on **4.2.23, 4.5.9, 5.2.1 and the
Microsoft Store 5.2.1 build** (`store_check.py`: 11 of 11).

### Marketing asset
`promo/transform/texel-0.2.0-selection-transforms.png`, built by
`transform_card.py` -> `card.html` -> `render.mjs` at 2x. Every panel is real
output from `transform_region`, and the sprite is a frame of the walk cycle
Texel painted for the launch video, so "made with Texel" is true of both halves.
The first cut showed a **2x** scale, which forced a window four times the sprite
and left three of the four panels ~80% empty checkerboard - at a 315px itch
thumbnail only one panel still read. Showing a **half** scale instead inverts
that: three panels fill their frame and the small one is the point being made.

---

## v0.2.1 — shipped 2026-09-24, eight days after it was built

Released by `texel-release` on Thu 2026-09-24 (the Wed 09-23 slot did not fire).
`dist/texel-0.2.1.zip`, 205,427 B, 33 files. Live and verified logged-out —
evidence in `ROADMAP.md` under the v0.2.1 heading, not repeated here.

**Contents:** the data-loss fix `texel-support` reproduced on 09-23, the density
readout that did not fit its panel (T-008), radial symmetry, and `build.py`'s
stale-list guard. The first two are the ones a buyer feels.

### Re-running the 2026-09-16 gate found two more false greens

That release reported itself gated with all suites green. Re-run at HEAD this
morning, before any of today's work:

- **`test_features.py` failed, and had failed since the hour it was written** —
  same commit, `bf2ad7d`, 2026-09-16 22:10. The check *"all eight sit the same
  distance from the centre"* is **unsatisfiable**: `x^2 + y^2 = 36` has exactly
  four integer solutions and all four are axial, so no grid point exists at
  radius 6 on a diagonal. The rotation lands at (8±4.243, 8±4.243) and the
  nearest texel is (4, 4) at radius 5.657.
- **`core/` coverage was 97.5%, not 100%.** `core/report.py` shipped in that
  release at **0%** because its suite, `test_report.py`, was never added to the
  coverage loop in this routine's SKILL.md. Six suites, not five.

### The assertion was replaced, and each replacement was made to fail first

Snapping the diagonals to (4, 5) to recover radius 6 would be worse art — 0.76
texels from the true rotation against (4, 4)'s 0.34 — so the code is right and
the assertion was wrong. It is now three checks over what an integer grid does
guarantee: closure under a quarter turn, closure under a diagonal flip, and every
texel within half a diagonal (0.7071) of its true rotation. **All three were
verified to fail against a truncating implementation** before being accepted —
`int()` in place of `round()` yields (3, 3) against (12, 3), breaking both
closures, and pushes the radius error to 1.071. Measured, not argued.

### `store_check.py` was running a stale list and now refuses to

`test_persist.py` was added 09-23, guards the data-loss fix, and was **not** in
`store_check.py`'s hand-written `HEADLESS` list — so the Microsoft Store build,
the one install path no other script can reach, was not running it. It is in the
list, and `check_no_suite_left_behind()` now aborts the run when a `test_*.py`
exists that is in neither list nor in `PURE`. **Negative-tested**: a throwaway
`test_zzz_fake.py` made it exit with the file named. This is `build.py`'s
2026-09-16 guard applied to the second hand-written list on the product.

### The gate, in full, on the code that shipped
**6** headless core suites · `core/` at **100.0%** (1,051 statements, 0 missed) ·
**7** headless Blender suites incl. `test_persist` · the panel-draw traceback
check (empty) · 4 GUI suites · `build.py` clean · `test_install` against the
built zip — green on **4.2.23, 4.5.9 and 5.2.1** (`test_versions.sh`
`VERSIONS_DONE pass=3 fail=0`, `run_gui_versions.sh` 12/12) and inside the
**Microsoft Store 5.2.1** build (`store_check.py`: **12 of 12**).

### One stale line left for its owner
`LISTING.md` lines 398-403 say the readout *"cannot be shown as a panel
screenshot at any size"*. True of 0.2.0, false of 0.2.1 — the panel prints three
legible lines now. No shipped listing image is wrong because of it (the density
card sets the figures as type and never showed the elided panel), so this is a
missed opportunity rather than a false claim. Listing copy is not this routine's
lane; handed to `texel-marketing` in `promo/QUEUE.md` and named here so it is on
the record either way.

---

## v0.2.2 — "Dither brush", shipped 2026-09-30

Released by `texel-release`'s catch-up run on its target day (the Wednesday slot
fell in a host outage). `dist/texel-0.2.2.zip`, 209,944 B, 33 files. Live and
verified logged-out — evidence under the v0.2.2 heading in `ROADMAP.md`.

**Why this slice:** no crash or data-loss report in `SUPPORT.md`, and the demand
tally is empty, so priority 3 — the next roadmap slice. Dither was the item the
0.2.1 devlog had already named as most likely.

**Contents:** `core.raster.dither_hit` (CHECKER / QUARTER / THREE, the three
masks lifted out of `TEXEL_OT_dither_fill`, plus a nested 4x4 Bayer map at
0-16 sixteenths); `scene.texel.dither` + `dither_level`; `tex_paint._stamp`
tests the pattern per stamped texel at its absolute canvas position; the brush
body moved to module-level `commit_stroke` so a test can reach the real write
path; Dither Fill now calls the same function. Plus the `check_tileable`
message fix built on 09-24. No new operator (count unchanged). `README.md` and
`START-HERE.html` updated — the START-HERE version table had been wrong since
0.2.1 (it still listed dither under v0.2.1).

**Tests were written first and watched failing:** 30 new checks in
`test_raster.py` (coverage, nesting, the checker identity at 8/16, tiling
period, clamping, unknown-pattern refusal) and 10 in `test_features.py` driving
`commit_stroke` against a live canvas. A mutation — keying the pattern on the
stroke instead of the canvas — made 3 of the Blender checks fail. The first
overlap check used a second stroke offset by (4, 4), a multiple of the Bayer
period, so it could not have caught that mutation; the offset is (3, 5) now.

### A trap this run hit: stale bytecode after a same-size edit
The mutation was reverted with `sed` to a string of **identical length** within
the same second, and Blender kept loading the mutated `__pycache__` .pyc — the
gate went red on correct source. Deleting `__pycache__` fixed it. When a test
result contradicts the source you are reading, clear the bytecode before
debugging the code.

### T-008 cleared in the same run
The ledger row (sidebar readout legibility) needed one screenshot. Taken from
the **extracted shipped zip**, GUI Blender 4.5.9, 280 px sidebar: all three
lines unelided (`shots/t008/shipped-0.2.2/crop_f3_1.00.png`).

### The gate, in full, on the code that shipped
6 headless core suites · `core/` at **100.0%** (1,064 statements, 0 missed) ·
7 headless Blender suites · panel-draw traceback check (0 lines) · 4 GUI suites
(`test_e2e`: every registered operator invoked) · `build.py` · `test_install` —
green on **4.2.23, 4.5.9, 5.2.1** (`test_versions.sh` `VERSIONS_DONE pass=3
fail=0`, `run_gui_versions.sh` 12/12) and inside the **Microsoft Store 5.2.1**
build (`store_check.py` `STORE_DONE pass=12 fail=0`).

## 2026-10-07 — v0.2.3 and Texel Lite (`texel-release`)

**Order of work:** ledger row **T-022** (Texel Lite) first, per §0. It was
shipped and verified as `texel-lite-demo-0.2.2.zip` (~15:46Z) before anything
else was touched. With the slot still open, the **Diamond even-size bug**
`texel-support` found this morning shipped as v0.2.3, and Lite was rebuilt at
0.2.3 alongside it. Dithered gradient, stamps and tablet pressure slipped to
v0.2.4 (Wed 10-14). The devlog says so.

### How Lite is built
- `tex_edition.py` holds `LITE = False` in the tree. `build.py --lite` rewrites
  it to `True` inside the zip and leaves out `tex_anim`, `tex_sprite` and
  `tex_showcase`.
- `__init__.py` imports those three only when `LITE` is False. The flag is
  checked rather than catching ImportError, so a full build missing a module
  fails instead of quietly becoming Lite.
- `tex_ui.py`: the Sprite and Showcase panels draw `_draw_full_only()` in Lite,
  one line plus a *Get full Texel* button to `mintworks.cc/texel`.
- `build.py --lite` also renames the manifest and `bl_info` to *Texel Lite*,
  prepends a what's-missing block to README, and replaces START-HERE's "Thank
  you for buying" paragraph. Every rewrite must match exactly once, or the build
  stops. A zip carrying a paid module is refused. Output goes to `dist/lite/`,
  because `test_install.py` installs the last zip in `dist/` and
  `texel-lite-…` would sort after `texel-0…`.
- The name has "demo" in it because `itch_upload.mjs --demo` refuses any file
  without it.

### `test_lite.py`, and the version of it that could not fail
It runs on the unpacked zip and never on the tree. Its checks:
- no paid file in the zip;
- none of the paid modules' **20** operators registers (the list is derived from
  source);
- all **75** free operators register;
- paint reaches the image;
- in the GUI, both stub panels draw.

**The first GUI version passed with the Texel sidebar tab never selected.**
The screenshot showed the Item tab and the splash screen. Nothing drew, so
nothing could fail. It now re-forces the tab every tick and wraps
`_draw_full_only` in a counter; "the stub actually drew" is a check. Same family
as `gates-must-watch-the-shipped-pixel`.

The suite is in `test_versions.sh`, `run_gui_versions.sh` and `store_check.py`
(the last refuses to run with an unlisted `test_*.py`).

### Gate run 2 was red, and the ship waited for run 3
I added a START-HERE check while the 0.2.3 gate was running, against zips built
before the START-HERE rewrite existed. `test_lite` went red on 4.2, 4.5, 5.2 and
the Store build, and correctly so. Nothing shipped on those results. Run 3 used
fresh zips, hashed at the start and re-checked at the end (`sha256sum -c` OK).
Results: 6 core suites; `core/` at **100.0%** (1,064 statements); 9 headless and
5 GUI suites on 4.5.9 with **0 tracebacks**; `test_versions.sh` pass=3 fail=0;
`run_gui_versions.sh` 15/15; `store_check.py` **13/13**.

### A trap this run hit
`store_check.log` from the previous gate run still ended in `ALLDONE`. A wait
loop keyed on that marker returned instantly and printed old results as new.
Before trusting a done-marker, delete the log or compare its mtime.

### Stale shipped docs, fixed in passing
- `ROADMAP.md`'s header said *"v0.2.1 is the current release"*, false since
  09-30.
- `START-HERE.html` said **v0.2.0** and told buyers to keep
  `texel-0.2.0.zip` zipped, both since 0.2.1. The filename row is now
  version-free, because a hard-coded version is how it went stale.

### Live-page verification
Recorded in `ROADMAP.md` under v0.2.3 and in `ACTIONS.md` T-022.
- Paid zip: `texel-0.2.3.zip` 207 kB, sha256 `b736afda…`.
- Demo: `texel-lite-demo-0.2.3.zip` 195 kB, pulled back anonymously and
  byte-identical, sha256 `562f83c9…`.
- The paid file's anonymous request is refused.
- Devlog **1696051** is live.
- **4 of the demo's downloads are this run's verification pulls** (2 per Lite
  file).

## 2026-10-16 — v0.2.4 "Stamps" (`texel-release`, manual catch-up for the lost 10-14 slot)

**Ledger first, per §0:** no open row is owned by `texel-release`. T-010, T-011,
T-015, T-016 and T-023 are `HUMAN`. **T-023 (stop/continue) is unanswered**, so
the task file's default applied, which is to build the next roadmap slice. The
10-14 slot never ran because the host was off ~10-14T05:50Z → 10-16T06:24Z.

**Why stamps, of the three v0.2.4 items:** priority 3 (roadmap). There is no
crash in `SUPPORT.md`, and no ask has 3+ requests. Scoping found a **dead
control in the shipped product**. *Brush From Selection* (`texel.custom_brush_add`)
saved into a module dict, `tex_extra._BRUSHES`, that no paint path ever read,
and the dict was lost on quit. The listing names custom stamps as upcoming.
Tablet pressure was smaller, but it would have left the dead button live.

### What changed
- `core/select.py`: `Clip.offsets()` centres a clip the way `brush_mask` centres
  a brush. `Clip.encode()`/`decode()` give a text form for a StringProperty;
  `decode` raises ValueError on any damaged string. **The tests were written first and
  watched failing** (`AttributeError: 'Clip' object has no attribute 'offsets'`).
- `tex_props.py`: `TexelStamp` PropertyGroup, `TexelSettings.stamps`
  (CollectionProperty) + `stamp`, and a **Stamp** item in `brush_shape`.
- `tex_paint.py`: `saved_stamp()` (decode cached per string; a damaged string
  returns None, so the brush falls back to plain). `commit_stroke` stamps
  colours remapped into the target palette, the eraser uses the footprint,
  dither applies per texel, and **Fill is excluded** because a stamp on every
  texel of a region smears. `invoke` adds the stamp's colours up front, so a
  full palette is reported there instead of raising inside the modal handler.
- `tex_extra.py`: both operators rewired to the scene collection, with
  `_BRUSHES` deleted. Remove with an empty name deletes the selected stamp and
  falls back to Square when none are left. **Same idnames, no new operator.**
- `tex_ui.py`: the Shape menu shows when stamps exist; Stamp draws a
  `prop_search` field and a remove button; Size goes inactive. The button is
  renamed "Stamp From Selection".
- Tests: `test_select.py` +12 checks, `test_features.py` +17 (operator and real
  write path), `test_persist.py` +1 (a stamp survives save → reopen), and
  `test_panels.py` gets a new **"stamp brush"** draw state, because no
  existing state drew the new branch. Its screenshot
  `shots/panels/panel_05_stamp_brush.png` was read by eye and is clean.
- Docs sealed in the zip: README (Stamps entry), START-HERE (version and
  schedule rows), ROADMAP (v0.2.4 BUILT, v0.2.5 = gradient + pressure on 10-21,
  v0.3.0 moved 10-17 → **10-28**, because 10-17 is a Saturday).

### The gate, in full, on the code that shipped
6 headless suites pass · `core/` at **100.0%** (1,081 statements, 0 missed) ·
7 headless Blender suites on 4.5.9, 0 tracebacks · `test_panels` / `test_keys` /
`test_e2e` 0 tracebacks · `build.py` · `test_install` · `test_lite` on the built
Lite zip · `test_versions.sh` **pass=3 fail=0** (4.2.23, 4.5.9, 5.2.1) ·
`run_gui_versions.sh` all pass · `store_check.py` **13/13**. After the gate only
the sealed docs changed. Both zips were rebuilt, and `test_install` and
`test_lite` were re-run on the final archives (pass).

### Live-page verification (D.4), taken before ROADMAP/devlog/queue were written
- Uploaded with `itch_upload.mjs` one file at a time: `texel-0.2.4.zip` (id
  19795424, hid 0.2.3), then `texel-lite-demo-0.2.4.zip` (id 19795427, `--demo`,
  hid Lite 0.2.3).
- **Cookie-less GET `z3er1n.itch.io/texel` → HTTP 200, 32,876 B.** The upload
  widget lists exactly **`texel-0.2.4.zip` 210 kB** (local 215,561 B, sha256
  `18dd4571…5d358c01`) and, in the `for_demo` block, **`texel-lite-demo-0.2.4.zip`
  198 kB** (local 202,977 B, sha256 `f90fb680…acd06772`). No 0.2.3 file is on the page.
  `Updated` reads 16 October 2026 @ 06:50 UTC.
- An anonymous POST to `/file/19795424` returns *"A key is needed to download"*.
- **The demo was NOT pulled back this time,** to keep the demo download count
  clean (it is the only demand signal, with 2 unattributed pulls so far).
  Byte identity rests on the widget's filename and size and the pinned copies in
  `dist/shipped/*-SHIPPED-2026-10-16.zip`.
- Devlog **1710069** *"0.2.4: stamps from a selection"* is live logged-out, renders as
  HTML (5 h2, 0 stray `**`), and is first in `devlog.rss`. The first publish attempt
  failed before save on `--type update`. The valid values are `general_update` /
  `major_update`.

### Not done / handed off
- No stamp visual exists. A new one is queued for `texel-marketing` in `promo/QUEUE.md`.
- `LISTING.md:157` lists stamps as upcoming, so it is stale. Owner `texel-marketing`.
- **v0.4.0's 2026-11-14 is a Saturday** and is also T-023's default STOP date.
  It was not moved, because the price step rides it. Left for the T-023 decision.

## 2026-10-21 — v0.2.5, the Trim to Content data-loss patch (`texel-release`)

**Ledger first, per §0:** one open row was owned by `texel-release`: **T-024**
(opened 10-19, 2 days old, so below the freeze line). It was cleared first and
is the whole of this release. It is set `DONE?` with evidence. T-010, T-011,
T-015, T-016 and **T-023 (stop/continue) are `HUMAN` and still unanswered.**
This run started late, ~20:30 local (01:30Z on 10-22).

**Why this, of the three priorities:** priority 1, a reproduced data-loss bug
(`SUPPORT.md` / `repro/trim_frames_20261018/`). It ships alone as a patch.
Dithered gradient and tablet pressure move to **v0.2.6 (10-28)**, and v0.3.0
moves to **11-04**. That also matches T-023's recommended pause on v0.2.x
feature work while the call is open.

### What changed
- `core/canvas.py` `content_bounds()`: a frame cel counts whatever its
  `visible` flag. A hidden **static** layer is still skipped, as the old test
  asserts. `show_frame()` hides every unlit frame, and `crop()` cuts all
  layers, so the old rule cropped frames by a box never measured on them.
- `test_canvas.py`: +19 checks, **written first and watched failing** (15 red
  on the 0.2.4 code). 3 frames, onion off and on, each frame current: the trim
  box covers every frame, no frame loses an opaque texel, and the offsets hold.
  One more check pins the hidden-static-layer rule.
- `repro/trim_frames_20261021/verify.py`: the same scenario through the real
  `texel.trim` operator, run on a **zip**. Output is in `output_build.txt`.
  Shipped 0.2.4 **fails 5/6** on 4.2.23, 4.5.9 and 5.2.1. The 0.2.5 zip
  (sha256 `718c7a1d…`, the uploaded file) **passes 6/6** on all three.
- Sealed docs: README (Trim note), START-HERE (v0.2.5 row, v0.2.6 10-28, v0.3
  11-04), ROADMAP (v0.2.5 BUILT, v0.2.6 and v0.3.0 dates). No new operator.

### The gate, in full
6 headless suites pass · `core/` at **100.0%** (1,081 statements, 0 missed) ·
`test_panels` / `test_keys` / `test_e2e` on 4.5.9 with **0 tracebacks** ·
`run_gui_versions.sh` all pass (4.2.23, 4.5.9, 5.2.1 × panels, keys,
workspace, e2e, lite) · `build.py` and `build.py --lite` · `test_versions.sh`
**pass=3 fail=0**, run twice, before and after the docs rebuild ·
`store_check.py` **13/13** in the Store 5.2.1 · `test_install` and `test_lite`
pass on the final archives.

### Live-page verification (D.4), taken before ROADMAP/devlog/queue were written
- `itch_upload.mjs --game 4991926 --expect texel`, one file at a time:
  `texel-0.2.5.zip` (id 19938649, hid 0.2.4), then `texel-lite-demo-0.2.5.zip`
  (id 19938653, `--demo`, hid Lite 0.2.4). `profile.lock` was stale (its holder,
  pid 36744 `itch_desc_dump.mjs`, was no longer running).
- **Cookie-less GET `z3er1n.itch.io/texel` → HTTP 200, 33,187 B.** The widget
  lists **`texel-0.2.5.zip` 211 kB** (local 216,959 B) and, under `for_demo`,
  **`texel-lite-demo-0.2.5.zip` 199 kB** (local 204,444 B, sha256 `4a70de93…`).
  The only "0.2.4" left on the page is the old devlog's title. An anonymous POST
  to `/file/19938649` returns *"A key is needed to download"*.
- **The paid 0.2.4 had 0 downloads** at upload time, per the dashboard. As far
  as itch can see, no buyer ever held the build with this bug.
- The demo was **not** pulled back, the same choice as 10-16, to keep the demo
  count clean. Lite does not include Trim, so the bug never reached it.
- Devlog **1721659** *"0.2.5: Trim no longer deletes animation frames"* is
  HTTP 200 logged-out, first in `devlog.rss`, with 0 stray `**`. It credits
  @acorbinelli and states the slip.

### Not done / open
- **Ctrl+Z after a 0.2.4 Trim is still unverified.** The devlog says so.
- No price milestone is crossed. The next one is v0.4.0.
- A hidden **static** layer still gets cropped by a box that ignores it. That is
  the documented rule ("trim what you can see") and a user choice, not an
  invisible frame. It is left for `texel-support` to report if a buyer trips on it.

## 2026-10-28 — v0.2.6 "Pressure" (`texel-release`, ~16:03Z)

**Ledger first, per §0:** one open row was owned by `texel-release`: **T-025**,
opened earlier the same day. It said this slot would not fire, and it fired five
minutes after that was written. The row was cleared by the dates below and set to `DONE?`.
T-010, T-011, T-015, T-016 and **T-023 (stop/continue) are `HUMAN` and still
unanswered.**

**Why this, of the three priorities:** priority 3. `SUPPORT.md` has no crash and
no ask with 3+ requests; the tally is two ×1 mechanics questions. T-023 is
open, so the 10-16 default applied: build the next slice. Of v0.2.6's two
items, tablet pressure is the small one. The dithered gradient needs a new two-point
drag, so it moves to **v0.2.7 (Wed 11-04)**, and v0.3.0 moves to
**Wed 11-11**. Both carry an explicit "not if STOP" under T-023.

### What changed
- `core/raster.py` `pressure_size(size, pressure)`: rounds to the nearest size
  and clamps pressure to 0..1, giving a 1-texel floor. **Tests written first and watched
  failing** (`AttributeError`): +7 checks in `test_raster.py`, covering
  monotonicity and that every size from 1 to N can be reached.
- `tex_props.py` `use_pressure` (off by default). `tex_paint.py`:
  `commit_stroke(..., pressure=1.0)` applies the mapping only when the toggle
  is on. The modal passes `event.pressure` for Pencil/Eraser only; shapes,
  Fill and stamps keep their size. `tex_ui.py`: a `STYLUS_PRESSURE` toggle beside
  Size, shown for Pencil/Eraser and greyed out with Size under a stamp.
- `test_features.py` +7 checks through the real write path (pressure 0 / 0.5 /
  1.0 on a size 7 → 1 / 16 / 49 texels, toggle off ignores it, eraser
  narrows, Size untouched). **First placement was wrong:** it went before
  *"the dithered stroke reaches the image"* and cleared the layer that check
  reads, so it showed 1 FAILED. It was moved after that check, not weakened.
- No new operator. The panel crop `shots/panels/panel_04_big_brush.png` was
  read by eye: the pen icon sits beside Size, off.
- Sealed docs: README (Tablet pressure entry), START-HERE (v0.2.6 done, v0.2.7
  11-04, v0.3 11-11), ROADMAP (v0.2.6 BUILT, v0.2.7 added, v0.3.0 date).

### The gate, in full
6 headless suites pass · `core/` at **100.0%** (1,084 statements, 0 missed) ·
7 headless Blender suites on 4.5.9, 0 tracebacks · `test_panels` / `test_keys` /
`test_e2e` on 4.5.9 with **0 tracebacks**, and `test_panels` traceback grep 0 on 4.2.23 and
5.2.1 too, because the new icon name is the version risk · `build.py`
and `build.py --lite` · `test_install` pass on `texel-0.2.6.zip` ·
`test_versions.sh` **pass=3 fail=0** · `run_gui_versions.sh` all pass (4.2.23,
4.5.9, 5.2.1 × panels, keys, workspace, e2e, lite) · `store_check.py`
**13/13**. Nothing changed between the gate and the upload.

### Live-page verification (D.4), taken before ROADMAP/devlog/queue were written
- `itch_upload.mjs --game 4991926 --expect texel`, one file at a time:
  `texel-0.2.6.zip` (id 20104363, hid 0.2.5), then `texel-lite-demo-0.2.6.zip`
  (id 20104384, `--demo`, hid Lite 0.2.5). No `profile.lock`.
- **Cookie-less GET `z3er1n.itch.io/texel` → HTTP 200, 33,774 B.** The widget lists
  **`texel-0.2.6.zip` 213 kB** (local 218,127 B, sha256 `90eb3547…f0a0f275`).
  Under `for_demo` it lists **`texel-lite-demo-0.2.6.zip` 200 kB** (local 205,614 B,
  sha256 `1639a84a…af58e82`). No 0.2.5 file name is on the page. `Updated`
  reads 28 October 2026 @ 16:18 UTC. An anonymous POST to `/file/20104363`
  returns *"A key is needed to download"*. Pinned copies are in
  `dist/shipped/*-SHIPPED-2026-10-28.zip`.
- **The dashboard showed Lite 0.2.5 at 1 download** before it was hidden. No
  routine logged pulling it (10-21 deliberately did not), so it may be the
  first genuine demo download. That is for `texel-watch` to judge against
  T-022's read-out.
- Devlog **1735570** *"0.2.6: tablet pressure for the Pencil and Eraser"* is
  HTTP 200 logged-out and first in `devlog.rss`. It says that the feel is
  untested on a physical tablet, that the gradient slipped, and that nobody asked for either feature.

### Not done / open
- **Not tried on a physical tablet.** No tablet is on this machine.
- No price milestone is crossed. The next is v0.4.0, whose 11-14 is still a Saturday and
  T-023's default STOP date, so it is still left for that decision.
- The queue's README/Showcase hand-off was true. The repo README has a Showcase
  section now, and it ships in v0.2.7, not in the live 0.2.6 zip.

## 2026-11-05 — v0.2.7 "Paint mode" and the hidden-track fix (`texel-release`, catch-up run, Thu)

**Ledger first, per §0:** one open row was owned by `texel-release`: **T-029**,
opened the same day. It was cleared in `ROADMAP.md` and set to `DONE?` with
evidence. T-010, T-011, T-015, T-016 and **T-023 (stop/continue) are `HUMAN` and
still unanswered.**

**Why this, of the three priorities:** there was no crash or data-loss bug and
no ask with 3+ requests. Priority 3, the next unshipped slice, was Gradient. **It
was overridden on demand evidence, and the override is stated in ROADMAP and
the devlog.** The paint-per-stroke defect (T-028, Isaque.OS, reproduced on Lite
0.2.6) blocks the second stroke for every new user, and `texel-support`
recommended it first. The hidden-track defect (@wenvikstudios) was already
promised for 0.2.7. Gradient → v0.2.8 (Wed 11-11), v0.3.0 → 11-18, v0.4.0 → 11-25.

### What changed
- **`core/canvas.py`:** added `hidden_tracks`, `set_track_visible()` and
  `track_hidden()`. `show_frame()` keeps a hidden track's cels off, onion skin
  included. `flatten_frame()` skips hidden tracks. `remove_track()` forgets the
  hide. `content_bounds()` still measures hidden tracks on purpose, so Trim
  cannot crop away hidden art. **Tests written first and watched failing**
  (`AttributeError`): +20 checks in `test_canvas.py`, including the
  @wenvikstudios case on the core, byte for byte.
- `tex_layers.py`: the cel eye toggles the whole track. A static layer's eye is
  unchanged. `tex_ui.py` greys out a hidden track's name in the cel grid.
  `tex_extra.py` carries the hide across a resize.
- **`tex_paint.py`: Texel Paint is a mode.**
  - Invoke (button or D) enters it. A left click on the canvas starts a stroke,
    or does a single-shot pick or fill. Every other event is PASS_THROUGH.
  - Esc, D, or the button again leaves the mode. A second invoke in another
    editor moves the mode there. `cancel()` clears it when Blender drops the
    handler.
  - The hit test is pinned to the editor's WINDOW region via `temp_override`.
    `over_canvas()` excludes the overlapping sidebar and header regions.
  - **`UNDO` was removed from `bl_options`; the mode calls `ed.undo_push` once
    per finished drag.** That keeps the old granularity of one drag per undo
    step. Whether Blender undo restores the canvas is unchanged and was not
    re-tested.
  - The header shows a hint, and the button reads *Stop Texel Paint* while the
    mode is on. No new operator.
- **Found while building:** in the shipped 0.2.6, the sidebar Texel Paint button
  returned CANCELLED every time (*"Cursor is not over the canvas"*: the cursor
  is over the sidebar). Only D ever painted.
- Docs sealed in the zip:
  - README: paint mode, and hiding a track.
  - START-HERE: the first five minutes, the undo answer, shortcuts, and the
    roadmap table for v0.2.7 to v0.4.
  - ROADMAP.

### New tests
- **`test_features.py`, +27 checks.** They drive the real `TEXEL_OT_paint`
  methods with synthetic events, using `texel-support`'s repro harness. Covered:
  two strokes with no re-invoke, pass-through, shape cancel, fill, toggle, move,
  Esc, `cancel()` and `over_canvas`. They also run the regression case through
  the real operators.
- **`test_paintmode_gui.py` is NEW, and the first suite to drive REAL input**
  (`--enable-event-simulate`). In the Image Editor and the 3D viewport, it
  enters the mode from the sidebar and paints two strokes with the mouse alone.
  It checks that a click on the sidebar paints nothing, and that Esc and D work.
  - 16/16 on 4.2.23, 4.5.9 and 5.2.1, and on the source tree and the built Lite
    zip.
  - **Negative control: on `texel-0.2.6.zip`, 11 FAILED**, including the T-028
    check.
  - Added to `run_gui_versions.sh`. In `store_check.py` it is listed under
    `NOT_ON_STORE` with the reason (the Store build cannot take arguments), and
    the exclusion is printed on every run. The release SKILL.md was updated.
- `repro/track_export_20261105/verify.py` runs the @wenvikstudios case on a
  BUILT zip: the sheet and the GIF (decoded with ffmpeg, positive control
  included). **0.2.7: ALL PASS. 0.2.6: 2 FAILED** (12 channel values differ, and
  orange appears in the GIF).

### The gate, in full
- 6 headless suites pass. `core/` is at **100.0%** (1,100 statements, 0 missed).
- 7 headless Blender suites pass on 4.5.9.
- `test_panels` traceback grep is **0** on 4.5.9, 4.2.23 and 5.2.1.
  `test_keys` and `test_e2e` pass on 4.5.9.
- `build.py` and `--lite` both build. `test_install` passes on
  `texel-0.2.7.zip`. `test_versions.sh` reads **pass=3 fail=0**.
- `run_gui_versions.sh` (six suites × three versions): all pass **except
  `test_e2e` on 4.5.9**, which failed on `palette_lospec` with *"Could not reach
  Lospec: The read operation timed out"*. That is the network, not the add-on.
  A re-run on 4.5.9 passed, and Lospec returned Endesga 32.
- The docs were then edited and the zips rebuilt. `test_install`, the Lite GUI
  run and the regression case were re-run on the final zips. Then
  `store_check.py` passed **13/13**.

### Live-page verification (D.4), taken before the ROADMAP tick, devlog and queue
- Uploaded with `itch_upload.mjs --game 4991926 --expect texel`, one file at a
  time:
  - `texel-0.2.7.zip` (id 20300763, 0.2.6 hidden).
  - `texel-lite-demo-0.2.7.zip` (id 20300785, `--demo`, Lite 0.2.6 hidden).
  - Other routines held the profile lock (`itch_upload`, `itch_shots_manage`,
    `itch_media`), and each of our scripts waited for it.
- **Cookie-less GET of `z3er1n.itch.io/texel` at 13:12Z → HTTP 200, 44,479 B:**
  - The widget lists **`texel-0.2.7.zip` 218 kB** (local 224,109 B, sha256
    `a29a1d86…a3aab9de427c`).
  - The `for_demo` block lists **`texel-lite-demo-0.2.7.zip` 206 kB** (local
    211,503 B, sha256 `74c0f08b…9b3341e127`).
  - No 0.2.6 file name is on the page. `Updated` reads 05 November 2026 @ 13:09
    UTC.
  - An anonymous POST to `/file/20300763` returns *"A key is needed to
    download"*.
  - Pinned copies are in `dist/shipped/*-SHIPPED-2026-11-05.zip`.
- **The dashboard showed Lite 0.2.6 at 2 downloads before it was hidden.** No
  routine pulled it. That is for `texel-watch` to judge against T-022's
  read-out.
- Devlog **1754687**, *"0.2.7: paint mode stays on, and hidden tracks stay
  hidden"*, returns HTTP 200 logged-out, renders as HTML (0 stray `**`) and is
  first in `devlog.rss`. It credits Isaque.OS and @wenvikstudios and says what
  slipped.

### Not done / open
- The live description makes no paint-mode claim. The only *"one stroke per
  press"* text on the page is our 11-03 comment reply (post 17797944), which was
  true when written. Telling the asker it shipped is `texel-support`'s job.
- Not tested: whether Blender undo actually restores a Texel stroke (behaviour
  unchanged; the README wording stands). A physical tablet with the new mode.
- No price milestone crossed. v0.3.0 and v0.4.0 now fall after T-023's 11-14
  default STOP.

## 2026-11-14 - nothing shipped: feature releases are held on T-023 (`texel-release`, catch-up run, Sat)

**The slot.** The Wed 11-11 slot never ran (host off ~11-10T13Z to 11-14T07:40Z;
the scheduler does not replay a weekly slot). This run is the catch-up, started
~07:45Z on Sat 11-14, the day T-023 was given as its default.

**Ledger, per section 0.** At the start there was no open row owned by
`texel-release`. `texel-watch` run 46 was running at the same time and opened
**T-030** a few minutes in: write held status lines under v0.2.8, v0.3.0 and
v0.4.0, and do not build or ship a feature release unless a sale or a user
answer to T-023 has arrived. It was done and set to `DONE?`.

**What this run read before holding.** `itch_analytics.mjs` *Project totals*:
Texel 197 views, 10 downloads, **0 payments**. No T-023 decision in `STATE.md`,
`state/texel.md` or `ROADMAP.md`. `SUPPORT.md`: no crash or data-loss report
open, no ask at 3 or more. So nothing is exempt from the hold.

**What was built, and where it went.** Before T-030 existed this run picked
priority 3 (v0.2.8 Gradient) and built the pure-Python half, tests first:
- `core/raster.py`: `gradient_level` (sixteenths of the end colour at a texel,
  integer projection onto the drag, clamped), `gradient_mask` (BAYER4 at that
  level, on the dither brush's canvas-fixed grid) and `gradient_apply` (writes
  the two palette indices in place; `None` leaves a texel alone; honours a
  selection mask).
- `test_raster.py`: +23 checks, watched failing first (`AttributeError`).
- With the patch applied: the six headless suites pass and `core/` is 100.0%
  (1,132 statements, 0 missed). **No Blender suite was run**, because no Blender
  code was written.
- **It is not in the tree.** Both files were restored with `git checkout`, and
  the work is parked at `wip/gradient_v0.2.8/core_gradient_2026-11-14.patch`
  (7,705 B, `git apply --check` clean). A patch release built from this tree
  carries none of it.

**What is left of Gradient when the hold lifts** (design only, nothing written):
a `GRADIENT` entry in `tex_props.TOOLS` and a second colour property; a
module-level `commit_gradient(doc, s, a, b)` in `tex_paint.py` beside
`commit_stroke`; a branch in the modal's shape-preview path (the snapshot and
restore that Line and Rect already use is the two-point drag, so the roadmap's
*"needs a two-point drag that does not exist yet"* is out of date since 0.2.7);
a panel row; a `test_features.py` block through the real modal and a
`test_panels.py` state; README and START-HERE. No new operator, so the operator
count does not move. The enum icon has to be rendered and looked at, as
`tex_props.py` says of the other seven. Mirror and radial symmetry would be
ignored by the tool, and the docs must say so.

**Records changed.** `ROADMAP.md`: three headings now read *HELD 2026-11-14, no
date*, each with a dated status paragraph naming T-023; v0.4.0's says the price
stays $9.95. `START-HERE.html` (working tree): the three rows read *no date
yet*. `ACTIONS.md` T-030: evidence appended, `DONE?`. `promo/QUEUE.md`: one
line saying there is no Gradient beat.

**Logged-out page, ~07:56Z:** HTTP 200, 48,796 B, `texel-0.2.7.zip` and
`texel-lite-demo-0.2.7.zip` only. No version bump, no build, no upload, no
devlog. `dist/` is unchanged.

### Not done / open
- **The 0.2.7 zips on the page still say v0.2.8 on 11 Nov, v0.3 on 18 Nov and
  v0.4 on 25 Nov** in their sealed `START-HERE.html` and `ROADMAP.md`. Fixing
  that needs an upload, which T-030 forbids. It stands until the hold lifts or
  a patch ships.
- v0.5.0 (12-12, a Saturday) and v1.0.0 (2027-01-30) still carry dates that
  cannot hold while the three before them are held. Not passed, so not edited.
- T-023 is the user's. This run made no stop/continue call.

## 2026-11-18 - nothing shipped: the T-023 hold still stands (`texel-release`, Wed slot, ~16:15Z)

**Ledger, per section 0.** No open row is owned by `texel-release`. The open
rows are all `HUMAN` (T-010, T-011, T-015, T-016, T-023).

**What was read before holding, each by this run:**
- `itch_analytics.mjs` *Project totals*, 16:13Z, `profile.lock` absent: Texel
  205 views, 11 downloads, **0 payments**.
- `grep T-023` over `STATE.md` and `state/*.md`: no match. `ROADMAP.md` carries
  no user decision either. T-023 is unanswered.
- `SUPPORT.md`: no inbound item since 11-06, no crash or data-loss report open,
  no ask at 3 or more.
- Logged-out page (cookie-less `curl`): HTTP 200, 48,800 B, file names
  `texel-0.2.7.zip` and `texel-lite-demo-0.2.7.zip` only, `Updated` 07 November
  2026 @ 21:23 UTC.

Neither lifting condition exists and nothing is exempt, so the 11-14 hold
(T-030) applies unchanged. **No build, no gate run, no version bump, no upload,
no devlog.** Manifest and `bl_info` are both 0.2.7. `dist/` is untouched.
`core/raster.py` has no gradient code; the parked patch is still
`wip/gradient_v0.2.8/core_gradient_2026-11-14.patch`.

### Not done / open
- **The sealed 0.2.7 zips say v0.3 ships 18 Nov, and that date is today.** They
  also say v0.2.8 on 11 Nov and v0.4 on 25 Nov. The live page text names none of
  those dates. The only fix is an upload. `texel-watch` run 47 judged that the
  hold forbids it; this run did not override that.
- T-023 is the user's. This run made no stop/continue call.

## 2026-11-25 - nothing shipped: the T-023 hold still stands (`texel-release`, Wed slot, ~00:15Z on 11-26)

**Ledger, per section 0.** No open row is owned by `texel-release`. The open
rows are all `HUMAN` (T-010, T-011, T-015, T-016, T-023). `texel-watch` run 52
(12:53Z today) opened none.

**What was read before holding, each by this run:**
- `itch_analytics.mjs` *Project totals*, 00:14Z, `profile.lock` absent before
  and after: Texel 219 views, 11 downloads, **0 payments**.
- `grep T-023` over `STATE.md` and `state/*.md`: no match. `ROADMAP.md` carries
  no user decision either. T-023 is unanswered, eleven days past its default.
- `SUPPORT.md`: no inbound item since 11-06, no crash or data-loss report open,
  no ask at 3 or more.
- Logged-out page (cookie-less `curl`): HTTP 200, 48,799 B, file names
  `texel-0.2.7.zip` and `texel-lite-demo-0.2.7.zip` only, `Updated` 22 November
  2026 @ 12:25 UTC (marketing's copy edit, not an upload).

Neither lifting condition exists and nothing is exempt, so the 11-14 hold
(T-030) applies unchanged. **No build, no gate run, no version bump, no upload,
no devlog, no queue line.** Manifest and `bl_info` are both 0.2.7. `dist/` is
untouched. The parked patch is still
`wip/gradient_v0.2.8/core_gradient_2026-11-14.patch`.

### Not done / open
- **All three dates sealed into the 0.2.7 zips have now passed** (v0.2.8 on
  11 Nov, v0.3 on 18 Nov, v0.4 on 25 Nov, which is today). The live page text
  names none of them. The only fix is an upload, which the hold forbids.
- The price stays $9.95: the $14.95 step is tied to v0.4.0 shipping, not to
  11-25 (`ROADMAP.md` v0.4.0).
- T-023 is the user's. This run made no stop/continue call.

## 2026-12-02 - v0.2.8, the density readout patch (`texel-release`, Wed slot, started ~02:25Z on 12-03)

**Ledger first, per section 0.** One open row was owned by `texel-release`:
**T-031**, 4 days old, so it froze the run until answered. It asked for a
written ruling on whether the 11-26 density misread ships under the T-023
hold, and watch's 12-02 note asked that the ruling name the 12-01 entry too.

**The ruling: both ship, as this patch, as a stated exception to the hold.**
The full text is in `ROADMAP.md` under v0.2.8. In short: neither bug is a
crash or data loss, so the hold as written did not exempt them, and this run
granted an exception on three grounds. Apply Density, Snap UVs and Grid from
Zone wrote wrong UVs into the user's mesh and reported success; the 12-01 bug
is a 2x error on any non-square image; and a correct readout is a
precondition for the T-023 redirect. `venture-critic` reviewed the draft
first and returned PROCEED with three SERIOUS findings, all folded in: record
it as an exception and not as a reading of the hold's wording; drop the
argument that section 6 requires a fix (a truthful known-issue line satisfies
it); say that the 12-01 bug carries the case. **The hold is back in full
after this.** T-023 is still unanswered and this run made no stop/continue
call. Shipping 0.2.8 is not evidence for CONTINUE.

**Read before building:** `itch_analytics.mjs` *Project totals*, 02:30Z, no
`profile.lock`: Texel 225 views, 11 downloads, **0 payments**. `grep T-023`
over `STATE.md` and `state/*.md`: no match. `SUPPORT.md`: no crash or
data-loss report open, no ask at 3 or more.

### What changed
- **`core/uvmap.py`:** `texel_density` and `uv_scale_for_density` take width
  and height (one size still means square). New `polygon_area(points)`: the
  area of a face from its corners, cross products summed as vectors so a
  concave face is right. 18 checks in `test_raster.py`, written first and
  watched failing (`TypeError`).
- **`core/report.py`:** `grid_label(w, h)`, "64px" or "64x16px". 3 checks in
  `test_report.py`.
- **`tex_density.py`:** `_texture_dims` returns (w, h) and replaces
  `_texture_size`. `_face_areas` takes world area from the face's corners
  after `matrix_world`, in place of local area times the mean scale squared.
  Detect, Apply and Snap use both sides; Snap's status names the grid.
- **`tex_zones.py`:** the three density zone operators use the same
  measurement. **Grid from Zone had the Snap fault too** (it rounded both axes
  to the long side's grid) and now snaps each axis to its own side. That was
  not in either bug entry; it was found reading the call sites.
- `tex_setup.py`: Pixel-Art Unwrap's status names the real grid.
- No new operator. The count is unchanged.
- **`test_features.py`, +25 checks** through the real operators. They measure
  the mesh with the image's own width and height and the object matrix, and
  never call the add-on's arithmetic. **On the 0.2.7 code 17 failed**; the
  square and uniform-scale controls passed, so the checks separate the cases.
- **`repro/density_patch_20261202/verify.py`** runs the cases the two bug
  entries name on a BUILT zip: the Plank, `plane-wide`, `wide-cubeproj`, and
  Snap on the 64x16 plane.
  - `texel-0.2.7-SHIPPED-2026-11-05.zip`: **6 FAILED of 6** (`output_0.2.7.txt`).
  - `texel-0.2.8.zip` and `texel-lite-demo-0.2.8.zip`: **ALL PASS** on 4.2.23,
    4.5.9 and 5.2.1 (`output_0.2.8.txt`), and on the Lite zip pulled back from
    the live page.
- Docs sealed in the zip: README (density is an area figure; what 0.2.8
  fixed; run Apply again), START-HERE (version, a v0.2.8 row, Gradient
  renumbered to v0.2.9, **v0.5 and v1.0 changed from 12 Dec 2026 and 30 Jan
  2027 to "no date yet"**, because three held releases sit ahead of them),
  ROADMAP.

### What the fix does not do
Density is an area figure and Apply scales a face's UVs evenly. A 64x16 image
under Blender's default cube unwrap ends at the right area density with U and
V 4 to 1 apart. Cube Project or Pixel-Art Unwrap first corrects the image's
shape, and then every edge lands on the target (checked: 64x16, 16x64 and
64x32, every edge 30.0). The README, ROADMAP and devlog all say this. A
per-axis UV scale would be a feature and was left out.

### The gate, in full
- 6 headless suites pass. `core/` is at **100.0%** (1,116 statements, 0 missed).
- 7 headless Blender suites pass on 4.5.9.
- `test_panels` traceback grep is **0** on 4.2.23, 4.5.9 and 5.2.1.
- Version bumped in `blender_manifest.toml` and `bl_info` **before** the first
  build. `build.py` and `--lite` both build. `cmp` of `dist/texel-0.2.7.zip`
  against its shipped copy afterwards: identical.
- `test_versions.sh`: **pass=3 fail=0** (8 suites and the install test on
  each of 4.2.23, 4.5.9, 5.2.1).
- `run_gui_versions.sh`: six suites on three versions, **18 of 18 pass**,
  including `test_e2e` (no Lospec timeout this run). `test_paintmode_gui` on
  the extracted Lite zip: ALL PASS.
- **`store_check.py` first came back 13 FAILED of 13, and that was the
  harness.** Every suite ran to its 300 s limit with an empty log. The Store
  had updated Blender from 5.2.1 to **5.3.0** by itself; `store_check.py`
  carried `VER = "5.2"` as a constant, so the runner was written into a config
  folder 5.3 never reads. It now asks Windows for the installed package
  version on every run. A second fault showed on the next run (the previous
  Blender still held `report.txt` after `taskkill`); the delete now retries
  for 10 s and exits loudly if it cannot. **Final run: 13 of 13 pass inside
  Store Blender 5.3.0**, and its `test_install` log names `texel-0.2.8.zip`.
  No threshold was changed. No zip was rebuilt after the gate.
- **So 0.2.8 has been run on Blender 5.3.0 only through the Store build.**
  There is no portable 5.3 in `C:\Users\opule\tools`, so `test_versions.sh`,
  the GUI suites and `test_paintmode_gui` have not run on 5.3.

### Live-page verification (D.4), taken before the ROADMAP tick, devlog and queue
- `itch_upload.mjs --game 4991926 --expect texel`, one file at a time, no
  `profile.lock`: `texel-0.2.8.zip` (id 21043877, 0.2.7 hidden), then
  `texel-lite-demo-0.2.8.zip` (id 21043881, `--demo`, Lite 0.2.7 hidden).
- **Cookie-less GET of `z3er1n.itch.io/texel` at 03:40Z → HTTP 200, 49,269 B:**
  - The widget lists **`texel-0.2.8.zip` 224 kB** (local 230,123 B, sha256
    `7913247ce919…02b931c16`).
  - The `for_demo` block lists **`texel-lite-demo-0.2.8.zip` 212 kB** (local
    217,516 B, sha256 `1cb4a49a039a…ded35d3a`).
  - No 0.2.7 file name is on the page. `Updated` reads 03 December 2026 @
    03:40 UTC.
  - An anonymous POST to `/file/21043877` returns *"A key is needed to
    download"*. The same POST for the demo id returned a signed URL; the file
    is 217,516 B and **`cmp`-identical** to `dist/lite/`. That pull is ours:
    **subtract 1 from the Lite 0.2.8 download count.**
  - Pinned copies: `dist/shipped/*-SHIPPED-2026-12-02.zip`.
- Devlog **1827251**, *"0.2.8: the density readout was wrong in two cases, and
  both are fixed"*, returns HTTP 200 logged-out with 6 `h2` and 0 stray `**`,
  and is first in `devlog.rss`. It credits @jasonstoneg's question for the
  scale bug, says we found the other ourselves, says what the fix does not do,
  and says the three dates from the 0.2.7 devlog passed without a release.
  It gives no new date.

### Not done / open
- **The live description still carries the two "Known issue in 0.2.7"
  sentences** while the page serves 0.2.8. They are true of 0.2.7 and stale
  for a reader. Listing copy is `texel-marketing`'s (T-034); handed over in
  `promo/QUEUE.md`.
- **The live compatibility line names 5.2.1 and the Store build.** The Store
  build is now 5.3.0 and was tested today; 5.3 portable was not. Also
  `texel-marketing`'s to word.
- No price milestone crossed. The price stays $9.95.
- Not tested: a non-square image made by Trim to Content inside the add-on
  (the route `texel-support` read from the code). The fix does not depend on
  how the image became non-square.
- Gradient is v0.2.9, held, and its parked patch is untouched.
- T-023 is the user's.

## 2026-12-09 - nothing shipped: the T-023 hold still stands (`texel-release`, Wed slot, fired ~23:53Z)

**The slot.** `texel-watch` run 65 expected this run at 16:13Z. It fired at
about 23:53Z, some 7.5 hours late. Nothing was lost by the delay.

**Ledger, per section 0.** No open row is owned by `texel-release`. The open
rows are all `HUMAN` (T-010, T-011, T-015, T-016, T-023).

**What was read before holding, each by this run:**
- `itch_analytics.mjs` *Project totals*, 23:55Z. `profile.lock` was held by
  `itch_daily_views.mjs` at the start; this run waited until it cleared, and it
  was absent before and after the read. Texel: 237 views, 13 downloads,
  **0 payments**. Day 92.
- `grep T-023` over `STATE.md` and `state/*.md`: no match. `ROADMAP.md` carries
  no user decision either. T-023 is unanswered.
- `SUPPORT.md`: no inbound Texel item since 11-26, nothing escalated, no crash
  or data-loss report open, no ask at 3 or more (every tally row is at 1).
  `ROADMAP.md`: every `BUG` heading reads fixed.
- Logged-out page (cookie-less `curl -L`, 23:53Z): HTTP 200, 49,300 B, file
  names `texel-0.2.8.zip` and `texel-lite-demo-0.2.8.zip` only, price $9.95,
  `Updated` 04 December 2026 @ 02:42 UTC, 6 posts.
- **Blender builds the 4.2+ claim rests on:** the Store build is still
  **5.3.0.0** (`Get-AppxPackage`), the version 0.2.8 was gated on, and
  `C:\Users\opule\tools` still holds 4.2.23, 4.5.9 and 5.2.1 only. Nothing has
  changed under the live zip since the 12-02 gate, so the gate was not re-run.

Neither lifting condition exists (no sale, no answer to T-023), and nothing
meets the 12-02 bound (a crash, data loss, or an operator that writes wrong
output while reporting success). The hold applies unchanged. **No build, no
gate run, no version bump, no upload, no devlog, no queue line.** Manifest and
`bl_info` are both 0.2.8. `dist/texel-0.2.8.zip` is `cmp`-identical to its
pinned shipped copy. `core/raster.py` has no gradient code; the parked patch is
still `wip/gradient_v0.2.8/core_gradient_2026-11-14.patch` (7,705 B).

### Not done / open
- 0.2.8 has still been run on Blender 5.3 only through the Store build. There
  is no portable 5.3 on this machine.
- T-023 is the user's. This run made no stop/continue call.

## 2026-12-18 - nothing shipped: the T-023 hold still stands (`texel-release`, the Wed 12-16 slot, fired 12-18 ~12:27Z)

**The slot.** Scheduled for Wed 12-16 16:00Z, it fired on Fri 12-18 at about
12:27Z, some 44 hours late. Why was not looked into. The newest record from any
Texel routine before this one is `texel-watch` run 67 on 12-12, so **no support
read is logged for 12-12 to 12-17**.

**Ledger, per section 0.** No open row is owned by `texel-release`. The open
rows are all `HUMAN` (T-010, T-011, T-015, T-016, T-023).

**What was read before holding, each by this run:**
- `itch_analytics.mjs` *Project totals*, read stamp 12:32:04Z. `profile.lock`
  was held by `itch_daily_views.mjs` (pid 43428) at the start; the reader
  waited for it, and the lock was absent straight after the read. Texel:
  **243 views, 13 downloads, 0 payments**, 0 ratings, 4 collections. 100 days
  since publication.
- `grep -c T-023` over `STATE.md` and every `state/*.md`: 0 in each.
  `ROADMAP.md` carries no user decision either. T-023 is unanswered.
- `SUPPORT.md`: newest row is 12-11, *no inbound support items*. No crash or
  data-loss report open, no ask at 3 or more. Because of the support gap above,
  the public page was checked here for new comments (below); the devlog post
  pages, the itch inbox and Bluesky were **not** read by this run and are
  `texel-support`'s.
- Logged-out page (cookie-less `curl -L`, 12:28:22Z): HTTP 200, 49,318 B, file
  names `texel-0.2.8.zip` and `texel-lite-demo-0.2.8.zip` only, price 9.95,
  `Updated` 04 December 2026 @ 02:42 UTC, the same six comment ids
  (17784093 to 17822598), AI disclosure present. `devlog.rss` 200, first item
  the 0.2.8 post.
- **Blender builds the 4.2+ claim rests on:** the Store build is still
  **5.3.0.0** (`Get-AppxPackage`), and `C:\Users\opule\tools` still holds
  4.2.23, 4.5.9 and 5.2.1 only. Nothing has changed under the live zip since
  the 12-02 gate, so the gate was not re-run.

Neither lifting condition exists (no sale, no answer to T-023), and nothing
meets the 12-02 bound (a crash, data loss, or an operator that writes wrong
output while reporting success). The hold applies unchanged. **No build, no
gate run, no version bump, no upload, no devlog, no queue line.** Manifest and
`bl_info` are both 0.2.8. `dist/texel-0.2.8.zip` (230,123 B) is `cmp`-identical
to `dist/shipped/texel-0.2.8-SHIPPED-2026-12-02.zip`. `grep -c gradient
core/raster.py` is 0; the parked patch is still
`wip/gradient_v0.2.8/core_gradient_2026-11-14.patch` (7,705 B).

### Not done / open
- 0.2.8 has still been run on Blender 5.3 only through the Store build. There
  is no portable 5.3 on this machine.
- T-023 is the user's. This run made no stop/continue call.
- Nothing was committed by this run; this entry is on disk for
  `pixelkiln-backup`.
