"""Mon beat 2026-12-07: Replace Colour (texel.replace_colour, never posted).

  blender --factory-startup --enable-event-simulate -p 0 0 1500 900 --python replace_shot.py -- <dir holding the extracted texel/>

The outline_shot.py mechanism: the SHIPPED add-on in a real window, painted
with simulated mouse input. A 16x12 slime is painted run by run with the Pencil
on a 24x24 transparent canvas. Screenshot 1. Then the shipped operator
texel.replace_colour runs once per swapped swatch (outline, body, shade,
highlight), each time with the current colour set to the new one. Screenshot 2.

Checked off the canvas AND off the Blender image's pixels, exit 1 on any miss:
  * the painted canvas equals the sprite map, texel for texel
  * the index buffer is byte-identical after the swaps (no texel repainted)
  * the four swapped palette entries equal the new colours; the eye's does not move
  * in the image's pixels: every texel of a swapped letter changed, every texel
    of one letter shares one colour, the eye texels and the empty texels did not change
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
OX, OY = 4, 6
SPRITE = [
    ".....OOOOOO.....",
    "...OOBBBBBBOO...",
    "..OBBHHBBBBBBO..",
    ".OBBHHBBBBBBBBO.",
    ".OBBHBBBBBBBBBO.",
    "OBBBBBBBBBBBBBBO",
    "OBBBKKBBBBKKBBBO",
    "OBBBKKBBBBKKBBSO",
    "OBBBBBBBBBBBBSSO",
    "OSBBBBBBBBBBSSSO",
    "OSSSSSSSSSSSSSSO",
    ".OOOOOOOOOOOOOO.",
]
COL = {
    "O": (0.07, 0.24, 0.16, 1),   # outline
    "B": (0.30, 0.72, 0.33, 1),   # body
    "S": (0.16, 0.50, 0.30, 1),   # shade
    "H": (0.78, 0.94, 0.62, 1),   # highlight
    "K": (0.06, 0.06, 0.10, 1),   # eyes
}
NEW = {
    "O": (0.36, 0.07, 0.10, 1),
    "B": (0.93, 0.42, 0.13, 1),
    "S": (0.74, 0.20, 0.12, 1),
    "H": (1.00, 0.86, 0.42, 1),
}

win = bpy.context.window
area = max(win.screen.areas, key=lambda a: a.width * a.height)
S = {"fails": [], "strokes": 0}
T0 = time.time()


def region(t):
    return next(r for r in area.regions if r.type == t)


def flat():
    return bytes(tex_doc.get(S["img"]).canvas.flatten())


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
    img = bpy.data.images.new("slime_enemy", N, N, alpha=True)
    img.pixels.foreach_set([0.0] * N * N * 4)
    sp = area.spaces.active
    sp.image = img
    sp.show_region_ui = True
    force_tab()
    S["img"] = img
    s = bpy.context.scene.texel
    s.tool, s.brush_size, s.brush_shape = "PENCIL", 1, "SQUARE"
    s.dither, s.mirror_x, s.mirror_y, s.symmetry, s.use_pressure = "OFF", False, False, 1, False
    s.colour = COL["O"]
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
    for r, line in enumerate(SPRITE):
        c = 0
        while c < len(line):
            ch = line[c]
            e = c
            while e + 1 < len(line) and line[e + 1] == ch:
                e += 1
            if ch != ".":
                out.append((ch, [(OX + k, OY + r) for k in range(c, e + 1)]))
            c = e + 1
    return out


def letter_map():
    """(x, y top-down) -> letter."""
    m = {}
    for r, line in enumerate(SPRITE):
        for c, ch in enumerate(line):
            if ch != ".":
                m[(OX + c, OY + r)] = ch
    return m


def snap_before():
    f = flat()
    S["before"] = f
    lm = letter_map()
    got = {(n % N, n // N) for n in range(N * N) if f[n]}
    S["sprite_texels"] = len(got)
    S["flat_top_down"] = got == set(lm)
    if got != set(lm):
        flip = {(x, N - 1 - y) for x, y in got}
        if flip != set(lm):
            S["fails"].append(f"painted sprite != map ({len(got)} vs {len(lm)})")
    idx = {}
    for (x, y), ch in lm.items():
        v = f[y * N + x] if S["flat_top_down"] else f[(N - 1 - y) * N + x]
        idx.setdefault(ch, set()).add(v)
    if any(len(v) != 1 for v in idx.values()) or len({min(v) for v in idx.values()}) != 5:
        S["fails"].append(f"letters do not map to 5 distinct indices: {idx}")
    S["letter_index"] = {k: min(v) for k, v in idx.items()}
    S["letter_texels"] = {k: sum(1 for c in lm.values() if c == k) for k in COL}
    pal = tex_doc.get(S["img"]).canvas.palette
    S["palette_len_before"] = len(pal)
    S["palette_before"] = {k: list(pal[i]) for k, i in S["letter_index"].items()}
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


def swap(ch):
    def go():
        bpy.context.scene.texel.colour = NEW[ch]
        with bpy.context.temp_override(window=win, area=area, region=region("WINDOW"),
                                       space_data=area.spaces.active):
            r = bpy.ops.texel.replace_colour("EXEC_DEFAULT", index=S["letter_index"][ch])
        S.setdefault("swap_results", {})[ch] = list(r)
        if r != {"FINISHED"}:
            S["fails"].append(f"replace_colour {ch}: {r}")
    return go


def check_after():
    b, a = S["before"], flat()
    S["index_buffer_identical"] = a == b
    if a != b:
        S["fails"].append("index buffer changed: a texel was repainted")
    pal = tex_doc.get(S["img"]).canvas.palette
    S["palette_len_after"] = len(pal)
    if S["palette_len_after"] != S["palette_len_before"]:
        S["fails"].append("palette length changed")
    S["palette_after"] = {k: list(pal[i]) for k, i in S["letter_index"].items()}
    for ch in NEW:
        if tuple(pal[S["letter_index"][ch]]) != rgba_bytes(NEW[ch]):
            S["fails"].append(f"palette entry {ch} is {pal[S['letter_index'][ch]]}, want {rgba_bytes(NEW[ch])}")
    if S["palette_after"]["K"] != S["palette_before"]["K"]:
        S["fails"].append("eye swatch moved")

    # the shipped pixel: Blender's image buffer, row 0 = bottom
    pb, pa = S["px_before"], pixels()
    lm = letter_map()
    changed = {k: 0 for k in COL}
    cols_after = {k: set() for k in COL}
    cols_before = {k: set() for k in COL}
    empty_changed = 0
    for y in range(N):
        for x in range(N):
            n = (N - 1 - y) * N + x
            ch = lm.get((x, y))
            if ch is None:
                if pa[n] != pb[n] or pa[n][3] != 0:
                    empty_changed += 1
                continue
            cols_before[ch].add(pb[n]); cols_after[ch].add(pa[n])
            if pa[n] != pb[n]:
                changed[ch] += 1
    S["image_texels_changed"] = changed
    S["image_texels_changed_total"] = sum(changed.values())
    S["image_empty_texels_changed"] = empty_changed
    S["image_colours_before"] = {k: sorted(map(list, v)) for k, v in cols_before.items()}
    S["image_colours_after"] = {k: sorted(map(list, v)) for k, v in cols_after.items()}
    if empty_changed:
        S["fails"].append(f"{empty_changed} empty texels changed or are not transparent")
    for ch in COL:
        if len(cols_after[ch]) != 1 or len(cols_before[ch]) != 1:
            S["fails"].append(f"letter {ch} is not one colour in the image")
        want = S["letter_texels"][ch] if ch in NEW else 0
        if changed[ch] != want:
            S["fails"].append(f"letter {ch}: {changed[ch]} image texels changed, want {want}")
    S["swapped_texels"] = sum(S["letter_texels"][k] for k in NEW)
    S["operator_calls"] = len(NEW)
    S["canvas"] = N
    S["sprite_bounds_wh"] = [len(SPRITE[0]), len(SPRITE)]
    S["window"] = {"w": win.width, "h": win.height}
    S["blender"] = bpy.app.version_string
    S["texel_from"] = texel.__file__
    S["texel_version"] = list(getattr(texel, "bl_info", {}).get("version", []))
    S["tab"] = region("UI").active_panel_category


def done():
    for k in ("img", "before", "px_before"):
        S.pop(k, None)
    with open(os.path.join(HERE, "facts.json"), "w") as f:
        json.dump(S, f, indent=2)
    print("FACTS", json.dumps(S), flush=True)
    os._exit(1 if S["fails"] else 0)


STEPS = [setup, enter]
for ch, pts in runs():
    STEPS.append(stroke(COL[ch], pts))
STEPS += [snap_before, shot("before_full.png"), shot("before_full.png"), leave]
STEPS += [swap(ch) for ch in NEW]
STEPS += [check_after, shot("after_full.png"), shot("after_full.png"), done]


def step():
    if time.time() - T0 > 240:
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
    return 0.4


bpy.app.timers.register(step, first_interval=2.0)
