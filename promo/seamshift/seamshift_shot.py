"""Mon beat 2026-11-30: Shift (Wrap), the half-canvas seam test (in every zip
since 0.1.0, never posted).

  blender --factory-startup --enable-event-simulate -p 0 0 1500 900 --python seamshift_shot.py -- <dir holding the extracted texel/>

The dither_shot.py mechanism: the SHIPPED add-on in a real window, painted with
simulated mouse input. A 32x32 brick tile (16x7 bricks, 1-texel mortar, running
bond) is painted stroke by stroke, then a vine is dragged across it from the
left edge at row 2 to the right edge at row 12. Screenshot 1. Then the shipped
operator texel.shift_wrap(half=True) runs and screenshot 2 is taken.

Checked off the canvas, exit 1 on any miss:
  * the bricks alone are unchanged by a (16, 16) wrap shift (they tile)
  * the operator's result equals an independent roll of the canvas by (16, 16)
  * every texel the shift changed is a vine or leaf texel
  * the vine meets the centre column at two rows 10 texels apart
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

N = 32
BRICK = (0.60, 0.26, 0.19, 1)
SHADE = (0.42, 0.17, 0.14, 1)
LIGHT = (0.74, 0.37, 0.26, 1)
MORTAR = (0.80, 0.76, 0.68, 1)
VINE = (0.16, 0.42, 0.20, 1)
LEAF = (0.38, 0.68, 0.30, 1)


def vine_row(c):
    return 2 + round(10 * c / (N - 1))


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
    img = bpy.data.images.new("brick_tile", N, N, alpha=True)
    img.pixels.foreach_set([0.0] * N * N * 4)
    sp = area.spaces.active
    sp.image = img
    sp.show_region_ui = True
    force_tab()
    S["img"] = img
    s = bpy.context.scene.texel
    s.tool, s.brush_size, s.brush_shape = "PENCIL", N, "SQUARE"
    s.dither, s.mirror_x, s.mirror_y, s.symmetry, s.use_pressure = "OFF", False, False, 1, False
    s.colour = BRICK
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW")):
        bpy.ops.image.view_all(fit_view=True)


def enter():
    with bpy.context.temp_override(window=win, area=area, region=region("UI")):
        r = bpy.ops.texel.paint("INVOKE_DEFAULT")
    if not (r == {"RUNNING_MODAL"} and TP.paint_mode_on(area)):
        S["fails"].append(f"enter: {r}")


def stroke(colour, pts, size=1):
    """One left-drag through pts (canvas col, row), top-left origin."""
    def go():
        s = bpy.context.scene.texel
        s.colour, s.brush_size = colour, size
        sim("MOUSEMOVE", "NOTHING", *at(*pts[0]))
        sim("LEFTMOUSE", "PRESS", *at(*pts[0]))
        for p in pts[1:]:
            sim("MOUSEMOVE", "NOTHING", *at(*p))
        sim("LEFTMOUSE", "RELEASE", *at(*pts[-1]))
        S["strokes"] += 1
    return go


def hline(row):
    return [(c, row) for c in range(N)]


def vline(col, r0, r1):
    return [(col, r) for r in range(r0, r1 + 1)]


def roll(f):
    out = bytearray(N * N)
    for y in range(N):
        for x in range(N):
            out[((y + N // 2) % N) * N + (x + N // 2) % N] = f[y * N + x]
    return bytes(out)


def snap_bricks():
    f = flat()
    S["bricks"] = f
    S["brick_indices"] = sorted(set(f))
    S["bricks_tile_under_half_shift"] = roll(f) == f
    if len(set(f)) != 4:
        S["fails"].append(f"brick tile has {len(set(f))} colours, want 4")
    if not S["bricks_tile_under_half_shift"]:
        S["fails"].append("brick pattern is not invariant under the (16,16) shift")


def snap_before():
    f = flat()
    S["before"] = f
    green = set(f) - set(S["bricks"])
    S["green_indices"] = sorted(green)
    S["green_texels_before"] = sum(1 for v in f if v in green)
    rows0 = [y for y in range(N) if f[y * N] in green]
    rows31 = [y for y in range(N) if f[y * N + N - 1] in green]
    S["vine_rows_left_edge"], S["vine_rows_right_edge"] = rows0, rows31
    if len(green) != 2 or not rows0 or not rows31:
        S["fails"].append(f"vine: indices {sorted(green)}, edges {rows0} {rows31}")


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


def shift():
    S["mode_on_before_shift"] = TP.paint_mode_on(area)
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW"),
                                   space_data=area.spaces.active):
        r = bpy.ops.texel.shift_wrap("EXEC_DEFAULT", half=True)
    S["shift_result"] = list(r)
    if r != {"FINISHED"}:
        S["fails"].append(f"shift_wrap: {r}")


def check_after():
    b, a = S["before"], flat()
    green = set(S["green_indices"])
    S["after_equals_independent_roll"] = a == roll(b)
    if not S["after_equals_independent_roll"]:
        S["fails"].append("operator result != independent (16,16) roll")
    changed = [n for n in range(N * N) if a[n] != b[n]]
    S["texels_changed_by_shift"] = len(changed)
    stray = [n for n in changed if b[n] not in green and a[n] not in green]
    S["changed_texels_not_vine"] = len(stray)
    if stray:
        S["fails"].append(f"{len(stray)} changed texels are not vine/leaf")
    S["green_texels_after"] = sum(1 for v in a if v in green)
    if S["green_texels_after"] != S["green_texels_before"]:
        S["fails"].append("green texel count changed")
    vine_idx = b[vine_row(0) * N]            # the vine colour, read at the left edge
    l = [y for y in range(N) if a[y * N + N // 2 - 1] == vine_idx]
    r = [y for y in range(N) if a[y * N + N // 2] == vine_idx]
    S["vine_rows_col15_after"], S["vine_rows_col16_after"] = l, r
    S["step_at_centre"] = (min(abs(i - j) for i in l for j in r) if l and r else None)
    if S["step_at_centre"] != 10:
        S["fails"].append(f"centre step {S['step_at_centre']}, want 10")
    S["index_counts_after"] = {str(v): a.count(v) for v in sorted(set(a))}
    S["area"] = {"x": area.x, "y": area.y, "w": area.width, "h": area.height}
    S["window"] = {"w": win.width, "h": win.height}
    S["blender"] = bpy.app.version_string
    S["texel_from"] = texel.__file__
    S["tab"] = region("UI").active_panel_category


def done():
    for k in ("img", "before", "bricks"):
        S.pop(k, None)
    with open(os.path.join(HERE, "facts.json"), "w") as f:
        json.dump(S, f, indent=2)
    print("FACTS", json.dumps(S), flush=True)
    os._exit(1 if S["fails"] else 0)


STEPS = [setup, enter, stroke(BRICK, [(N // 2, N // 2)], N)]
for k in range(4):                                   # light top edge, dark bottom edge
    STEPS += [stroke(LIGHT, hline(8 * k)), stroke(SHADE, hline(8 * k + 6))]
for k in range(4):                                   # bed joints
    STEPS.append(stroke(MORTAR, hline(8 * k + 7)))
for k in range(4):                                   # head joints, running bond
    for col in ((15, 31) if k % 2 == 0 else (7, 23)):
        STEPS.append(stroke(MORTAR, vline(col, 8 * k, 8 * k + 6)))
STEPS.append(snap_bricks)
STEPS.append(stroke(VINE, [(c, vine_row(c)) for c in range(N)]))
for c, d in ((3, -1), (7, 1), (12, -1), (19, 1), (24, -1), (28, 1)):
    STEPS.append(stroke(LEAF, [(c, vine_row(c) + d)]))
STEPS += [snap_before, shot("before_full.png"), shot("before_full.png"),
          leave, shift, check_after, shot("after_full.png"), shot("after_full.png"), done]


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
    return 0.5


bpy.app.timers.register(step, first_interval=2.0)
