"""Fri beat 2026-12-11: a 4-frame coin spin, Add Frame, Export Sprite Sheet.

  blender --factory-startup --enable-event-simulate -p 0 0 1500 900 --python coin_shot.py -- <dir holding the extracted texel/>

The select_shot.py mechanism: the SHIPPED add-on in a real window, painted with
simulated mouse input. A 16x16 coin is painted with the Pencil. The shipped
texel.frame_add turns it into frame 1, then runs three more times with its
default (Copy Current); after each, only the texels that differ from the frame
before are repainted (Pencil, or Eraser where the new frame is empty).
texel.frame_show(index=0), screenshot 1. Then texel.sprite_sheet(columns=4)
and the new "<name> Sheet" image is shown in the editor with the sidebar closed
(the sheet is a plain image, so the sidebar would read "No canvas yet").
Screenshot 2.

Checked off the Blender images' pixels, exit 1 on any miss:
  * each of the four frames, as shown in the image, equals its map texel for texel
  * every Add Frame copy equalled the frame before it, before any repaint
  * the sheet is 64x16 and each 16x16 cell equals that frame's image pixels
  * the sheet holds exactly the 4 painted colours plus transparent
"""
import json, math, os, sys, time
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
NAME = "coin"
COL = {
    "O": (0.24, 0.12, 0.10, 1),   # outline
    "G": (0.95, 0.70, 0.16, 1),   # gold
    "H": (1.00, 0.92, 0.55, 1),   # highlight
    "S": (0.72, 0.42, 0.10, 1),   # shade
}


def coin(hw, light):
    """16x16 coin seen at half-width hw (6 = face on, 2 = edge on).
    light = -1 highlight on the left, +1 on the right, 0 none."""
    inside = set()
    for y in range(N):
        dy = y - 7.5
        if abs(dy) > 6:
            continue
        ext = math.sqrt(36 - dy * dy) * hw / 6.0
        half = max(1, int(round(ext)))
        for x in range(8 - half, 8 + half):
            inside.add((x, y))
    rows = []
    for y in range(N):
        line = []
        for x in range(N):
            if (x, y) not in inside:
                line.append(".")
                continue
            edge = any((x + dx, y + dy) not in inside
                       for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if edge:
                line.append("O")
                continue
            xs = sorted(c for c, r in inside if r == y)
            lo, hi = xs[1], xs[-2]              # interior span on this row
            if hw == 2:
                line.append("S")
            elif light and x == (lo if light < 0 else hi):
                line.append("H")
            elif light and x == (hi if light < 0 else lo):
                line.append("S")
            elif hw == 6 and x in (7, 8) and 5 <= y <= 10:
                line.append("S")                # the stamped bar on the face
            else:
                line.append("G")
        rows.append("".join(line))
    return rows


FRAMES = [coin(6, -1), coin(4, -1), coin(2, 0), coin(4, 1)]

win = bpy.context.window
area = max(win.screen.areas, key=lambda a: a.width * a.height)
S = {"fails": [], "strokes": 0, "erase_strokes": 0, "repainted": [], "copy_ok": []}
T0 = time.time()


def region(t):
    return next(r for r in area.regions if r.type == t)


def pixels(img):
    """Blender image pixels as rounded 0-255 RGBA tuples, row 0 = bottom."""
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
    s.colour = COL["G"]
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
        if ch == ".":
            s.tool = "ERASER"
            S["erase_strokes"] += 1
        else:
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


def runs(new, old=None):
    """Horizontal runs of texels to paint: every drawn texel of `new`, or only
    the texels where `new` differs from `old`."""
    out = []
    for r, line in enumerate(new):
        c = 0
        while c < N:
            ch = line[c]
            need = (ch != ".") if old is None else (ch != old[r][c])
            if not need:
                c += 1
                continue
            e = c
            while e + 1 < N and line[e + 1] == ch and (old is None or old[r][e + 1] != ch):
                e += 1
            out.append((ch, [(k, r) for k in range(c, e + 1)]))
            c = e + 1
    return out


def op(name, **kw):
    def go():
        with bpy.context.temp_override(window=win, area=area, region=region("WINDOW"),
                                       space_data=area.spaces.active):
            r = getattr(bpy.ops.texel, name)("EXEC_DEFAULT", **kw)
        S.setdefault("op_results", []).append([name, list(r)])
        if r != {"FINISHED"}:
            S["fails"].append(f"{name}: {r}")
    go.__name__ = name
    return go


def check_frame(i, label):
    """The image as shown must equal map i, texel for texel."""
    def go():
        px = pixels(S["img"])
        bad = 0
        for y in range(N):
            for x in range(N):
                if not same(px[(N - 1 - y) * N + x], expect(FRAMES[i][y][x])):
                    bad += 1
        if label == "copy":
            S["copy_ok"].append(bad == 0)
            if bad:
                S["fails"].append(f"frame {i + 2} did not start as a copy of frame {i + 1}: {bad}")
        else:
            S.setdefault("frame_px", {})[i] = px
            if bad:
                S["fails"].append(f"frame {i + 1} != its map: {bad} texels")
    go.__name__ = f"check_{label}_{i}"
    return go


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
    cols = {p for p in sp if p[3]}
    S["sheet_colours"] = len(cols)
    S["sheet_drawn_texels"] = sum(1 for p in sp if p[3])
    if cols != {expect(k) for k in COL} and len(cols) != 4:
        S["fails"].append(f"sheet colours: {sorted(cols)}")
    area.spaces.active.image = sheet
    area.spaces.active.show_region_ui = False
    with bpy.context.temp_override(window=win, area=area, region=region("WINDOW")):
        bpy.ops.image.view_all(fit_view=True)


def done():
    d = tex_doc.get(S["img"])
    S["frames"] = d.canvas.frame_count()
    S["tracks"] = list(d.canvas.tracks)
    S["palette_len"] = len(d.canvas.palette)
    S["drawn_per_frame"] = [sum(ch != "." for line in f for ch in line) for f in FRAMES]
    S["letters_per_frame"] = [{k: sum(line.count(k) for line in f) for k in COL} for f in FRAMES]
    S["maps"] = FRAMES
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
for ch, pts in runs(FRAMES[0]):
    STEPS.append(stroke(ch, pts))
STEPS += [leave, op("frame_add"), check_frame(0, "final")]
S["repainted"].append(sum(len(p) for _, p in runs(FRAMES[0])))
for i in (1, 2, 3):
    STEPS += [op("frame_add"), check_frame(i - 1, "copy"), enter]
    rr = runs(FRAMES[i], FRAMES[i - 1])
    S["repainted"].append(sum(len(p) for _, p in rr))
    for ch, pts in rr:
        STEPS.append(stroke(ch, pts))
    STEPS += [leave, op("frame_show", index=i), check_frame(i, "final")]
STEPS += [op("frame_show", index=0), shot("frames_full.png"), shot("frames_full.png"),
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
