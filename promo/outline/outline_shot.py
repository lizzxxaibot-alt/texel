"""Wed beat 2026-12-02: Outline Sprite (texel.outline_sprite, in every zip since
0.1.0, never posted).

  blender --factory-startup --enable-event-simulate -p 0 0 1500 900 --python outline_shot.py -- <dir holding the extracted texel/>

The seamshift_shot.py mechanism: the SHIPPED add-on in a real window, painted
with simulated mouse input. A 14x14 mushroom pickup is painted run by run with
the Pencil on a 24x24 transparent canvas. Screenshot 1. Then the colour is set
to a dark outline colour and the shipped operator texel.outline_sprite runs
(Include Diagonals off, its default). Screenshot 2.

Checked off the canvas, exit 1 on any miss:
  * the painted canvas equals the sprite map, texel for texel
  * the operator's new texels equal an independent 4-neighbour ring
  * every texel the operator changed was transparent before
  * no texel of the sprite itself changed
  * the palette grew by exactly one colour
"""
import json, os, sys, time
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[sys.argv.index("--") + 1]
sys.path.insert(0, ROOT)
import texel
texel.register()
from texel import tex_doc, tex_paint as TP

try:
    bpy.context.preferences.view.show_splash = False
except Exception:
    pass

N = 24
OX, OY = 5, 5
SPRITE = [
    "....RRRRRR....",
    "..RRRWWRRRRR..",
    ".RRRRWWRRRWRR.",
    ".RRRRRRRRRRRR.",
    "RRWRRRRRRWWRRR",
    "RRRRRRRRRWWRRR",
    "RRRRRWRRRRRRRD",
    "DRRRRRRRRRRRDD",
    ".DDDDDDDDDDDD.",
    "....CCCCCS....",
    "....CCCCCS....",
    "...CCCCCCSS...",
    "...CCCCCCSS...",
    "....CCCCSS....",
]
COL = {
    "R": (0.80, 0.16, 0.14, 1),   # cap
    "D": (0.52, 0.09, 0.13, 1),   # cap shade
    "W": (0.96, 0.93, 0.86, 1),   # spots
    "C": (0.90, 0.80, 0.62, 1),   # stem
    "S": (0.68, 0.55, 0.40, 1),   # stem shade
}
OUTLINE = (0.13, 0.07, 0.12, 1)

win = bpy.context.window
area = max(win.screen.areas, key=lambda a: a.width * a.height)
S = {"fails": [], "strokes": 0}
T0 = time.time()


def region(t):
    return next(r for r in area.regions if r.type == t)


def flat():
    return bytes(tex_doc.get(S["img"]).canvas.flatten())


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
    img = bpy.data.images.new("mushroom_pickup", N, N, alpha=True)
    img.pixels.foreach_set([0.0] * N * N * 4)
    sp = area.spaces.active
    sp.image = img
    sp.show_region_ui = True
    force_tab()
    S["img"] = img
    s = bpy.context.scene.texel
    s.tool, s.brush_size, s.brush_shape = "PENCIL", 1, "SQUARE"
    s.dither, s.mirror_x, s.mirror_y, s.symmetry, s.use_pressure = "OFF", False, False, 1, False
    s.colour = COL["R"]
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW")):
        bpy.ops.image.view_all(fit_view=True)


def enter():
    with bpy.context.temp_override(window=win, area=area, region=region("UI")):
        r = bpy.ops.texel.paint("INVOKE_DEFAULT")
    if not (r == {"RUNNING_MODAL"} and TP.paint_mode_on(area)):
        S["fails"].append(f"enter: {r}")


def stroke(colour, pts):
    """One left-drag through pts (canvas col, row), top-left origin."""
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
    """Every horizontal run of one colour in the sprite map -> one stroke."""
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


def opaque_map():
    m = set()
    for r, line in enumerate(SPRITE):
        for c, ch in enumerate(line):
            if ch != ".":
                m.add((OX + c, OY + r))
    return m


def snap_before():
    f = flat()
    S["before"] = f
    want = opaque_map()
    got = {(n % N, n // N) for n in range(N * N) if f[n]}
    S["sprite_texels"] = len(got)
    S["sprite_matches_map"] = got == want
    if got != want:
        # the canvas may be stored bottom-up; accept a vertical mirror and record it
        flip = {(x, N - 1 - y) for x, y in got}
        S["sprite_matches_map_flipped"] = flip == want
        if flip != want:
            S["fails"].append(f"painted sprite != map ({len(got)} vs {len(want)})")
    # colour check per letter: every texel of one letter shares one index
    idx = {}
    for r, line in enumerate(SPRITE):
        for c, ch in enumerate(line):
            if ch == ".":
                continue
            x, y = OX + c, OY + r
            v = f[y * N + x] if S["sprite_matches_map"] else f[(N - 1 - y) * N + x]
            idx.setdefault(ch, set()).add(v)
    S["letter_indices"] = {k: sorted(v) for k, v in idx.items()}
    if any(len(v) != 1 for v in idx.values()) or len({min(v) for v in idx.values()}) != 5:
        S["fails"].append(f"letters do not map to 5 distinct indices: {S['letter_indices']}")
    S["colours_before"] = len(set(f) - {0})
    S["palette_len_before"] = len(tex_doc.get(S["img"]).canvas.palette)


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


def outline():
    S["mode_on_before_outline"] = TP.paint_mode_on(area)
    bpy.context.scene.texel.colour = OUTLINE
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW"),
                                   space_data=area.spaces.active):
        r = bpy.ops.texel.outline_sprite("EXEC_DEFAULT", diagonal=False)
    S["outline_result"] = list(r)
    if r != {"FINISHED"}:
        S["fails"].append(f"outline_sprite: {r}")


def ring(f, diagonal):
    offs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if diagonal:
        offs += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    out = set()
    for y in range(N):
        for x in range(N):
            if f[y * N + x]:
                continue
            for dx, dy in offs:
                nx, ny = x + dx, y + dy
                if 0 <= nx < N and 0 <= ny < N and f[ny * N + nx]:
                    out.add((x, y))
                    break
    return out


def check_after():
    b, a = S["before"], flat()
    changed = {(n % N, n // N) for n in range(N * N) if a[n] != b[n]}
    S["texels_changed"] = len(changed)
    want = ring(b, False)
    S["independent_ring_4"] = len(want)
    S["independent_ring_8"] = len(ring(b, True))
    S["changed_equals_independent_ring"] = changed == want
    if changed != want:
        S["fails"].append(f"operator ring {len(changed)} != independent ring {len(want)}")
    was_opaque = [p for p in changed if b[p[1] * N + p[0]]]
    S["changed_texels_that_were_opaque"] = len(was_opaque)
    if was_opaque:
        S["fails"].append("operator touched sprite texels")
    new_idx = {a[y * N + x] for x, y in changed}
    S["outline_indices"] = sorted(new_idx)
    if len(new_idx) != 1 or (new_idx & set(b)):
        S["fails"].append(f"outline indices {sorted(new_idx)} not one new colour")
    S["colours_after"] = len(set(a) - {0})
    S["palette_len_after"] = len(tex_doc.get(S["img"]).canvas.palette)
    if S["colours_after"] != S["colours_before"] + 1:
        S["fails"].append("colour count did not grow by exactly one")
    xs = [p[0] for p in changed]; ys = [p[1] for p in changed]
    S["outlined_bounds_wh"] = [max(xs) - min(xs) + 1, max(ys) - min(ys) + 1]
    S["sprite_bounds_wh"] = [len(SPRITE[0]), len(SPRITE)]
    S["canvas"] = N
    S["area"] = {"x": area.x, "y": area.y, "w": area.width, "h": area.height}
    S["window"] = {"w": win.width, "h": win.height}
    S["blender"] = bpy.app.version_string
    S["texel_from"] = texel.__file__
    S["tab"] = region("UI").active_panel_category


def done():
    for k in ("img", "before"):
        S.pop(k, None)
    with open(os.path.join(HERE, "facts.json"), "w") as f:
        json.dump(S, f, indent=2)
    print("FACTS", json.dumps(S), flush=True)
    os._exit(1 if S["fails"] else 0)


STEPS = [setup, enter]
for ch, pts in runs():
    STEPS.append(stroke(COL[ch], pts))
STEPS += [snap_before, shot("before_full.png"), shot("before_full.png"),
          leave, outline, check_after, shot("after_full.png"), shot("after_full.png"), done]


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
