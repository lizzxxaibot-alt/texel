"""Wed beat 2026-12-09: Select by Colour, Grow, Outline Selection (none posted before).

  blender --factory-startup --enable-event-simulate -p 0 0 1500 900 --python select_shot.py -- <dir holding the extracted texel/>

The replace_shot.py mechanism: the SHIPPED add-on in a real window, painted
with simulated mouse input. A 24x24 brick house-front tile with six lit window
panes is painted run by run with the Pencil. Screenshot 1. Then three shipped
operators run once each:
  texel.select_colour      (current colour = the pane colour)
  texel.select_grow        (amount=1)
  texel.selection_outline  (current colour = the frame colour)
then texel.deselect. Screenshot 2.

Checked off the canvas AND off the Blender image's pixels, exit 1 on any miss:
  * the painted canvas equals the tile map, texel for texel
  * Select by Colour selects exactly the pane texels (all six panes, one call)
  * after Grow 1 the selection is the panes plus their 4-neighbour ring
  * the texels the outline changed equal an independent 4-neighbour ring of the
    panes; none of them was a pane texel; every pane texel is unchanged
  * the changed texels carry one new palette index, the frame colour
  * in the image's pixels: exactly the ring texels changed, all to one colour
"""
import json, os, sys, time
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[sys.argv.index("--") + 1]
sys.path.insert(0, ROOT)
import texel
texel.register()
from texel import tex_doc, tex_paint as TP
from texel.tex_props import rgba_bytes

try:
    bpy.context.preferences.view.show_splash = False
except Exception:
    pass

N = 24
WIN_COLS = [(3, 6), (10, 13), (17, 20)]
WIN_ROWS = [(3, 7), (14, 18)]


def build_map():
    rows = []
    for r in range(N):
        line = []
        for c in range(N):
            if any(a <= c <= b for a, b in WIN_COLS) and any(a <= r <= b for a, b in WIN_ROWS):
                line.append("G")
            elif r % 4 == 0:
                line.append("M")
            elif (c + ((r // 4) % 2) * 3) % 6 == 0:
                line.append("M")
            else:
                line.append("B")
        rows.append("".join(line))
    return rows


TILE = build_map()
COL = {
    "B": (0.62, 0.30, 0.24, 1),   # brick
    "M": (0.40, 0.19, 0.18, 1),   # mortar
    "G": (1.00, 0.82, 0.36, 1),   # lit pane
}
FRAME = (0.13, 0.09, 0.12, 1)

win = bpy.context.window
area = max(win.screen.areas, key=lambda a: a.width * a.height)
S = {"fails": [], "strokes": 0}
T0 = time.time()


def region(t):
    return next(r for r in area.regions if r.type == t)


def doc():
    return tex_doc.get(S["img"])


def flat():
    return bytes(doc().canvas.flatten())


def pixels():
    """Blender image pixels as rounded 0-255 RGBA tuples, row 0 = bottom."""
    p = list(S["img"].pixels[:])
    return [tuple(round(v * 255) for v in p[i:i + 4]) for i in range(0, len(p), 4)]


def sim(t, v, x, y):
    win.event_simulate(type=t, value=v, x=int(x), y=int(y))


def at(col, row):
    w = region("WINDOW")
    rx, ry = w.view2d.view_to_region((col + 0.5) / N, 1 - (row + 0.5) / N, clip=False)
    return w.x + rx, w.y + ry


def force_tab():
    for r in area.regions:
        if r.type == "UI":
            try:
                if r.active_panel_category != "Texel":
                    r.active_panel_category = "Texel"
            except Exception:
                pass
    area.tag_redraw()


def setup():
    area.type = "IMAGE_EDITOR"
    img = bpy.data.images.new("house_front", N, N, alpha=True)
    img.pixels.foreach_set([0.0] * N * N * 4)
    sp = area.spaces.active
    sp.image = img
    sp.show_region_ui = True
    force_tab()
    S["img"] = img
    s = bpy.context.scene.texel
    s.tool, s.brush_size, s.brush_shape = "PENCIL", 1, "SQUARE"
    s.dither, s.mirror_x, s.mirror_y, s.symmetry, s.use_pressure = "OFF", False, False, 1, False
    s.colour = COL["B"]
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW")):
        bpy.ops.image.view_all(fit_view=True)


def enter():
    with bpy.context.temp_override(window=win, area=area, region=region("UI")):
        r = bpy.ops.texel.paint("INVOKE_DEFAULT")
    if not (r == {"RUNNING_MODAL"} and TP.paint_mode_on(area)):
        S["fails"].append(f"enter: {r}")


def stroke(colour, pts):
    def go():
        s = bpy.context.scene.texel
        s.colour, s.brush_size = colour, 1
        sim("MOUSEMOVE", "NOTHING", *at(*pts[0]))
        sim("LEFTMOUSE", "PRESS", *at(*pts[0]))
        for p in pts[1:]:
            sim("MOUSEMOVE", "NOTHING", *at(*p))
        sim("LEFTMOUSE", "RELEASE", *at(*pts[-1]))
        S["strokes"] += 1
    return go


def runs():
    out = []
    for r, line in enumerate(TILE):
        c = 0
        while c < len(line):
            ch = line[c]
            e = c
            while e + 1 < len(line) and line[e + 1] == ch:
                e += 1
            out.append((ch, [(k, r) for k in range(c, e + 1)]))
            c = e + 1
    return out


def letter_map():
    return {(c, r): ch for r, line in enumerate(TILE) for c, ch in enumerate(line)}


def fidx(x, y):
    """index into flat()/mask for a top-down (x, y)."""
    return y * N + x if S["flat_top_down"] else (N - 1 - y) * N + x


def ring_of(cells):
    out = set()
    for x, y in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (x + dx, y + dy)
            if 0 <= p[0] < N and 0 <= p[1] < N and p not in cells:
                out.add(p)
    return out


def snap_before():
    f = flat()
    S["before"] = f
    lm = letter_map()
    if any(v == 0 for v in f):
        S["fails"].append("an unpainted texel is left on the tile")
    # orientation: row 0 of the map is all mortar, row 1 is not
    top_first = len({f[x] for x in range(N)}) == 1
    S["flat_top_down"] = top_first
    idx = {}
    for (x, y), ch in lm.items():
        idx.setdefault(ch, set()).add(f[fidx(x, y)])
    if any(len(v) != 1 for v in idx.values()) or len({min(v) for v in idx.values()}) != 3:
        S["fails"].append(f"letters do not map to 3 distinct indices: {idx}")
    S["letter_index"] = {k: min(v) for k, v in idx.items()}
    S["letter_texels"] = {k: sum(1 for c in lm.values() if c == k) for k in COL}
    S["palette_len_before"] = len(doc().canvas.palette)
    S["px_before"] = pixels()


def shot(name):
    def go():
        for a in win.screen.areas:
            a.tag_redraw()
        p = os.path.join(HERE, name)
        with bpy.context.temp_override(window=win, screen=win.screen):
            bpy.ops.screen.screenshot(filepath=p)
    return go


def leave():
    x, y = at(N // 2, N // 2)
    sim("ESC", "PRESS", x, y)
    sim("ESC", "RELEASE", x, y)


def op(name, colour=None, **kw):
    def go():
        if colour is not None:
            bpy.context.scene.texel.colour = colour
        with bpy.context.temp_override(window=win, area=area, region=region("WINDOW"),
                                       space_data=area.spaces.active):
            r = getattr(bpy.ops.texel, name)("EXEC_DEFAULT", **kw)
        S.setdefault("op_results", {})[name] = list(r)
        if r != {"FINISHED"}:
            S["fails"].append(f"{name}: {r}")
        sel = doc().canvas.selection
        if sel is not None:
            S.setdefault("selected_after", {})[name] = sel.count()
            S.setdefault("masks", {})[name] = bytes(sel.mask)
    go.__name__ = name
    return go


def check_after():
    lm = letter_map()
    panes = {p for p, ch in lm.items() if ch == "G"}
    ring = ring_of(panes)
    S["pane_texels"] = len(panes)
    S["ring_texels_independent"] = len(ring)

    def mask_cells(m):
        return {(x, y) for x in range(N) for y in range(N) if m[fidx(x, y)]}

    m = S["masks"]
    if mask_cells(m["select_colour"]) != panes:
        S["fails"].append("Select by Colour did not select exactly the pane texels")
    if mask_cells(m["select_grow"]) != panes | ring:
        S["fails"].append("Grow 1 is not panes + 4-neighbour ring")

    b, a = S["before"], flat()
    changed = {(x, y) for x in range(N) for y in range(N) if a[fidx(x, y)] != b[fidx(x, y)]}
    S["texels_changed"] = len(changed)
    if changed != ring:
        S["fails"].append(f"changed texels != independent ring ({len(changed)} vs {len(ring)})")
    if changed & panes:
        S["fails"].append("a pane texel was changed")
    new_idx = {a[fidx(x, y)] for x, y in changed}
    pal = doc().canvas.palette
    S["palette_len_after"] = len(pal)
    if len(new_idx) != 1 or tuple(pal[min(new_idx)]) != rgba_bytes(FRAME):
        S["fails"].append(f"frame texels are not one new index in the frame colour: {new_idx}")
    if S["palette_len_after"] != S["palette_len_before"] + 1:
        S["fails"].append("palette did not grow by exactly one colour")
    S["frame_replaced"] = {k: sum(1 for p in changed if lm[p] == k) for k in COL}

    # the shipped pixel: Blender's image buffer, row 0 = bottom
    pb, pa = S["px_before"], pixels()
    img_changed = set()
    cols = set()
    for y in range(N):
        for x in range(N):
            n = (N - 1 - y) * N + x
            if pa[n] != pb[n]:
                img_changed.add((x, y))
                cols.add(pa[n])
    S["image_texels_changed"] = len(img_changed)
    S["image_frame_colours"] = sorted(map(list, cols))
    if img_changed != ring:
        S["fails"].append(f"image pixels changed != ring ({len(img_changed)} vs {len(ring)})")
    if len(cols) != 1:
        S["fails"].append(f"frame is not one colour in the image: {cols}")
    sel = doc().canvas.selection
    S["selected_at_end"] = 0 if sel is None else sel.count()
    S["windows"] = len(WIN_COLS) * len(WIN_ROWS)
    S["pane_wh"] = [WIN_COLS[0][1] - WIN_COLS[0][0] + 1, WIN_ROWS[0][1] - WIN_ROWS[0][0] + 1]
    S["operator_calls"] = 3
    S["canvas"] = N
    S["window"] = {"w": win.width, "h": win.height}
    S["blender"] = bpy.app.version_string
    S["texel_from"] = texel.__file__
    S["texel_version"] = list(getattr(texel, "bl_info", {}).get("version", []))
    S["tab"] = region("UI").active_panel_category


def done():
    for k in ("img", "before", "px_before", "masks"):
        S.pop(k, None)
    with open(os.path.join(HERE, "facts.json"), "w") as f:
        json.dump(S, f, indent=2)
    print("FACTS", json.dumps(S), flush=True)
    os._exit(1 if S["fails"] else 0)


STEPS = [setup, enter]
for ch, pts in runs():
    STEPS.append(stroke(COL[ch], pts))
STEPS += [snap_before, shot("before_full.png"), shot("before_full.png"), leave]
STEPS += [op("select_colour", COL["G"]), op("select_grow", amount=1),
          op("selection_outline", FRAME), check_after, op("deselect"),
          shot("after_full.png"), shot("after_full.png"), done]


def step():
    if time.time() - T0 > 400:
        S["fails"].append("watchdog")
        done()
    fn = STEPS.pop(0)
    try:
        if area.type == "IMAGE_EDITOR":
            force_tab()
        fn()
    except Exception as e:
        import traceback
        traceback.print_exc()
        S["fails"].append(f"{getattr(fn, '__name__', fn)}: {e!r}")
        done()
    return 0.3


bpy.app.timers.register(step, first_interval=2.0)
