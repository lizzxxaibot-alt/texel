"""Fri beat 2026-12-18: Add Track with Behind. A ship on one row, its engine flame on a row under it.

  blender --factory-startup --enable-event-simulate -p 0 0 1500 900 --python track_shot.py -- <dir holding the extracted texel/>

The coin_shot.py mechanism: the SHIPPED add-on in a real window, painted with
simulated mouse input. A 16x16 ship is painted with the Pencil. texel.frame_add
runs four times (the first turns the painted layer into frame 1, the next three
copy it). texel.track_add(name="Flame", bottom=True) adds a row under the ship.
On each frame: texel.frame_show, texel.cel_select(track="Flame"), then the
flame for that frame is painted with the Pencil. Screenshot 1 is frame 2 with
the sidebar open. Then texel.sprite_sheet(columns=4), screenshot 2.

Checked off the canvas cels and the Blender images' pixels, exit 1 on any miss:
  * the Flame track sits below Main in the track order
  * every Main cel still equals the ship map after all the flame painting
  * every Flame cel equals its flame map, including the texels the hull covers
  * each frame as shown equals ship-over-flame, texel for texel
  * the sheet is 64x16 and each 16x16 cell equals that frame's shown pixels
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

N = 16
NAME = "ship"
COL = {
    "O": (0.10, 0.11, 0.20, 1),   # outline
    "W": (0.82, 0.86, 0.92, 1),   # hull
    "C": (0.25, 0.78, 0.95, 1),   # cockpit
    "R": (0.85, 0.20, 0.22, 1),   # wing
    "F": (0.98, 0.50, 0.10, 1),   # flame
    "Y": (1.00, 0.90, 0.35, 1),   # flame core
}

SHIP = [
    "................",
    ".......OO.......",
    "......OWWO......",
    "......OWWO......",
    ".....OWCCWO.....",
    ".....OWCCWO.....",
    "....OWWWWWWO....",
    "...ORWWWWWWRO...",
    "..ORRWWWWWWRRO..",
    "..ORROWWWWORRO..",
    "..OOO.OWWO.OOO..",
    ".......OO.......",
    "................",
    "................",
    "................",
    "................",
]

_HEAD = ["................"] * 9 + [
    "......FFFF......",
    "......FYYF......",
    "......FYYF......",
]
FLAMES = [
    _HEAD + ["......FYYF......",
             ".......FF.......",
             "................",
             "................"],
    _HEAD + ["......FYYF......",
             "......FYYF......",
             ".......FF.......",
             ".......F........"],
    _HEAD + ["......FYYF......",
             ".......YF.......",
             ".......F........",
             "................"],
    _HEAD + ["......FYYF......",
             "......FYF.......",
             "......F.F.......",
             "........F......."],
]
for m in [SHIP] + FLAMES:
    assert len(m) == N and all(len(r) == N for r in m), m


def over(top, bottom):
    return ["".join(t if t != "." else b for t, b in zip(tr, br))
            for tr, br in zip(top, bottom)]


COMP = [over(SHIP, f) for f in FLAMES]

win = bpy.context.window
area = max(win.screen.areas, key=lambda a: a.width * a.height)
S = {"fails": [], "strokes": 0, "op_results": []}
T0 = time.time()


def region(t):
    return next(r for r in area.regions if r.type == t)


def pixels(img):
    p = list(img.pixels[:])
    return [tuple(round(v * 255) for v in p[i:i + 4]) for i in range(0, len(p), 4)]


def expect(ch):
    return (0, 0, 0, 0) if ch == "." else tuple(rgba_bytes(COL[ch]))


def same(a, b):
    if a[3] == 0 and b[3] == 0:
        return True
    return all(abs(x - y) <= 1 for x, y in zip(a, b))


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
    img = bpy.data.images.new(NAME, N, N, alpha=True)
    img.pixels.foreach_set([0.0] * N * N * 4)
    sp = area.spaces.active
    sp.image = img
    sp.show_region_ui = True
    force_tab()
    S["img"] = img
    s = bpy.context.scene.texel
    s.tool, s.brush_size, s.brush_shape = "PENCIL", 1, "SQUARE"
    s.dither, s.mirror_x, s.mirror_y, s.symmetry, s.use_pressure = "OFF", False, False, 1, False
    s.onion_skin = False
    s.colour = COL["W"]
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW")):
        bpy.ops.image.view_all(fit_view=True)


def enter():
    with bpy.context.temp_override(window=win, area=area, region=region("UI")):
        r = bpy.ops.texel.paint("INVOKE_DEFAULT")
    if not (r == {"RUNNING_MODAL"} and TP.paint_mode_on(area)):
        S["fails"].append(f"enter: {r}")


def leave():
    x, y = at(N // 2, N // 2)
    sim("ESC", "PRESS", x, y)
    sim("ESC", "RELEASE", x, y)


def stroke(ch, pts):
    def go():
        s = bpy.context.scene.texel
        s.tool = "PENCIL"
        s.colour = COL[ch]
        s.brush_size = 1
        sim("MOUSEMOVE", "NOTHING", *at(*pts[0]))
        sim("LEFTMOUSE", "PRESS", *at(*pts[0]))
        for p in pts[1:]:
            sim("MOUSEMOVE", "NOTHING", *at(*p))
        sim("LEFTMOUSE", "RELEASE", *at(*pts[-1]))
        S["strokes"] += 1
    return go


def runs(m):
    out = []
    for r, line in enumerate(m):
        c = 0
        while c < N:
            ch = line[c]
            if ch == ".":
                c += 1
                continue
            e = c
            while e + 1 < N and line[e + 1] == ch:
                e += 1
            out.append((ch, [(k, r) for k in range(c, e + 1)]))
            c = e + 1
    return out


def op(opname, **kw):
    def go():
        with bpy.context.temp_override(window=win, area=area, region=region("WINDOW"),
                                       space_data=area.spaces.active):
            r = getattr(bpy.ops.texel, opname)("EXEC_DEFAULT", **kw)
        S["op_results"].append([opname, list(r)])
        if r != {"FINISHED"}:
            S["fails"].append(f"{opname}: {r}")
        if opname == "track_add":
            S["track_add_status"] = bpy.context.scene.texel.status
    go.__name__ = opname
    return go


def cel_map(cel, canvas):
    """A cel's texels as RGBA tuples, row 0 = top (same orientation as the maps)."""
    out = []
    for y in range(N):
        row = []
        for x in range(N):
            i = cel.get(x, y)
            row.append(tuple(canvas.palette[i]) if i else (0, 0, 0, 0))
        out.append(row)
    return out


def diff_cel(cel, canvas, m):
    """Mismatches against map m, trying both row orders (the Layer's y origin
    is the add-on's business); returns (bad, flipped)."""
    cm = cel_map(cel, canvas)
    a = sum(1 for y in range(N) for x in range(N) if not same(cm[y][x], expect(m[y][x])))
    b = sum(1 for y in range(N) for x in range(N)
            if not same(cm[N - 1 - y][x], expect(m[y][x])))
    return (a, False) if a <= b else (b, True)


def check_shown(i):
    def go():
        px = pixels(S["img"])
        bad = sum(1 for y in range(N) for x in range(N)
                  if not same(px[(N - 1 - y) * N + x], expect(COMP[i][y][x])))
        S.setdefault("frame_px", {})[i] = px
        if bad:
            S["fails"].append(f"frame {i + 1} as shown != ship over flame: {bad} texels")
    go.__name__ = f"check_shown_{i}"
    return go


def check_cels():
    d = tex_doc.get(S["img"])
    c = d.canvas
    S["tracks_bottom_first"] = list(c.tracks)
    if list(c.tracks) != ["Flame", "Main"]:
        S["fails"].append(f"track order: {list(c.tracks)}")
    S["frames"] = c.frame_count()
    if c.frame_count() != 4:
        S["fails"].append(f"frames: {c.frame_count()}")
    for f in range(4):
        main, flame = c.cel("Main", f), c.cel("Flame", f)
        if main is None or flame is None:
            S["fails"].append(f"missing cel on frame {f + 1}")
            continue
        bad, _ = diff_cel(main, c, SHIP)
        if bad:
            S["fails"].append(f"Main F{f + 1} != ship map: {bad}")
        bad, _ = diff_cel(flame, c, FLAMES[f])
        if bad:
            S["fails"].append(f"Flame F{f + 1} != flame map: {bad}")
    S["palette_len"] = len(c.palette)


def shot(name):
    def go():
        for a in win.screen.areas:
            a.tag_redraw()
        p = os.path.join(HERE, name)
        with bpy.context.temp_override(window=win, screen=win.screen):
            bpy.ops.screen.screenshot(filepath=p)
    return go


def show_sheet():
    sheet = bpy.data.images.get(f"{NAME} Sheet")
    if sheet is None:
        S["fails"].append("no sheet image")
        return
    S["status"] = bpy.context.scene.texel.status
    S["sheet_size"] = list(sheet.size)
    sp = pixels(sheet)
    W, H = sheet.size
    if (W, H) != (N * 4, N):
        S["fails"].append(f"sheet is {W}x{H}")
    else:
        for i in range(4):
            fp = S["frame_px"][i]
            bad = sum(1 for y in range(N) for x in range(N)
                      if not same(sp[y * W + i * N + x], fp[y * N + x]))
            if bad:
                S["fails"].append(f"sheet cell {i + 1} != frame {i + 1}: {bad}")
    S["sheet_colours"] = len({p for p in sp if p[3]})
    S["sheet_drawn_texels"] = sum(1 for p in sp if p[3])
    area.spaces.active.image = sheet
    area.spaces.active.show_region_ui = False
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW")):
        bpy.ops.image.view_all(fit_view=True)


def done():
    cnt = lambda m: sum(ch != "." for line in m for ch in line)
    S["ship_texels"] = cnt(SHIP)
    S["flame_texels_per_frame"] = [cnt(f) for f in FLAMES]
    S["flame_texels_under_hull_per_frame"] = [
        sum(1 for y in range(N) for x in range(N) if f[y][x] != "." and SHIP[y][x] != ".")
        for f in FLAMES]
    S["flame_texels_visible_per_frame"] = [
        a - b for a, b in zip(S["flame_texels_per_frame"], S["flame_texels_under_hull_per_frame"])]
    S["colours_defined"] = len(COL)
    S["maps"] = {"ship": SHIP, "flames": FLAMES}
    S["canvas"] = N
    S["window"] = {"w": win.width, "h": win.height}
    S["blender"] = bpy.app.version_string
    S["texel_from"] = texel.__file__
    S["texel_version"] = list(getattr(texel, "bl_info", {}).get("version", []))
    for k in ("img", "frame_px"):
        S.pop(k, None)
    with open(os.path.join(HERE, "facts.json"), "w") as f:
        json.dump(S, f, indent=2)
    print("FACTS", json.dumps(S), flush=True)
    os._exit(1 if S["fails"] else 0)


STEPS = [setup, enter]
for ch, pts in runs(SHIP):
    STEPS.append(stroke(ch, pts))
STEPS += [leave, op("frame_add"), op("frame_add"), op("frame_add"), op("frame_add"),
          op("track_add", name="Flame", bottom=True)]
for i in range(4):
    STEPS += [op("frame_show", index=i), op("cel_select", track="Flame"), enter]
    for ch, pts in runs(FLAMES[i]):
        STEPS.append(stroke(ch, pts))
    STEPS += [leave, check_shown(i)]
STEPS += [check_cels,
          op("frame_show", index=1), op("cel_select", track="Flame"),
          shot("frames_full.png"), shot("frames_full.png"),
          op("sprite_sheet", columns=4), show_sheet,
          shot("sheet_full.png"), shot("sheet_full.png"), done]


def step():
    if time.time() - T0 > 500:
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
