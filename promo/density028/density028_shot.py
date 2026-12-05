"""Release beat for 0.2.8 (2026-12-04): Apply Density on a non-square texture.

  blender --factory-startup -p 0 0 1500 900 --python density028_shot.py -- <dir holding the extracted texel/> <tag> <expected px/unit on the strip crate>

Run once per SHIPPED zip (0.2.7, then 0.2.8). The density_cap.py pattern: the
shipped add-on, in a real window, driven through its own operators.

Scene: two 1 m cubes, both cube-projected (so texels are square on both).
  left   "Crate 64x64"  promo/shots/market/tile_timber.png  (four plank rows)
  right  "Crate 64x16"  strip_timber_64x16.png  (the top plank row of the same tile)
For each: target typed to 32, texel.density_apply, texel.density_detect.
The right crate is done last, so the sidebar readout in the screenshot is its.

Every edge of every face is measured here from the mesh (UV length in real
image pixels / world length through matrix_world), without the add-on's maths.
The left crate must be 32.0 on every edge under both zips. The right crate
must be <expected> on every edge: 16.0 under 0.2.7, 32.0 under 0.2.8. The
add-on's own readout is recorded, not trusted. Exits 1 on any miss.
"""
import json, os, sys, time
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:]
ROOT, TAG, EXPECT = ARGS[0], ARGS[1], float(ARGS[2])
sys.path.insert(0, ROOT)
import texel
texel.register()

try:
    bpy.context.preferences.view.show_splash = False
except Exception:
    pass

TILE_SQ = os.path.normpath(os.path.join(HERE, "..", "shots", "market", "tile_timber.png"))
TILE_STRIP = os.path.join(HERE, "strip_timber_64x16.png")
TARGET = 32.0
CRATES = (("Crate 64x64", TILE_SQ, (-0.62, -0.62, 0.5), TARGET),
          ("Crate 64x16", TILE_STRIP, (0.62, 0.62, 0.5), EXPECT))
win = bpy.context.window
area = max(win.screen.areas, key=lambda a: a.width * a.height)
S = {"fails": [], "tag": TAG, "target": TARGET, "expect_strip": EXPECT, "crates": {}}
T0 = time.time()


def region(t):
    return next(r for r in area.regions if r.type == t)


def ctx():
    return bpy.context.temp_override(window=win, area=area, region=region("WINDOW"))


def force_tab():
    for r in area.regions:
        if r.type == "UI":
            try:
                if r.active_panel_category != "Texel":
                    r.active_panel_category = "Texel"
            except Exception:
                pass
    area.tag_redraw()


def edge_density(obj, img):
    """px/unit along every edge of every face, from the mesh and the image's real size."""
    w, h = img.size
    mw = obj.matrix_world
    uv = obj.data.uv_layers.active.data
    out = []
    for p in obj.data.polygons:
        li = list(p.loop_indices)
        for i in range(len(li)):
            a, b = li[i], li[(i + 1) % len(li)]
            du = (uv[b].uv[0] - uv[a].uv[0]) * w
            dv = (uv[b].uv[1] - uv[a].uv[1]) * h
            va = mw @ obj.data.vertices[obj.data.loops[a].vertex_index].co
            vb = mw @ obj.data.vertices[obj.data.loops[b].vertex_index].co
            out.append(((du * du + dv * dv) ** 0.5) / (vb - va).length)
    return out


def build():
    if area.type != "VIEW_3D":
        S["fails"].append(f"largest area is {area.type}")
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    S["objs"] = []
    for name, path, loc, _want in CRATES:
        img = bpy.data.images.load(path)
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
        nt = mat.node_tree
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image, tex.interpolation = img, "Closest"
        nt.links.new(tex.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
        nt.nodes.active = tex
        with ctx():
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
            o = bpy.context.active_object
            o.name = name
            o.data.materials.append(mat)
            bpy.ops.object.mode_set(mode="EDIT")
            bpy.ops.mesh.select_all(action="SELECT")
            bpy.ops.uv.cube_project(cube_size=1.0)
            bpy.ops.object.mode_set(mode="OBJECT")
        S["objs"].append((o, img))
        S["crates"][name] = {"image": os.path.basename(path), "image_size": list(img.size),
                             "scale": list(o.scale), "faces": len(o.data.polygons)}
    area.spaces.active.show_region_ui = True
    force_tab()


def viewport():
    sp = area.spaces.active
    with ctx():
        r = bpy.ops.texel.setup_viewport()
        bpy.ops.object.select_all(action="SELECT")
        bpy.ops.view3d.view_selected()
        bpy.ops.object.select_all(action="DESELECT")
    sp.overlay.show_cursor = False
    sp.overlay.show_object_origins = False
    S["setup_viewport"] = {"result": list(r), "shading": sp.shading.type}
    if sp.shading.type != "MATERIAL":
        S["fails"].append("viewport not in material preview")


def back_off():
    area.spaces.active.region_3d.view_distance *= 1.4
    area.tag_redraw()


def wait():
    area.tag_redraw()


def apply_one(i):
    def go():
        o, img = S["objs"][i]
        name, _p, _l, want = CRATES[i]
        with ctx():
            bpy.ops.object.select_all(action="DESELECT")
            bpy.context.view_layer.objects.active = o
            bpy.context.scene.texel.target_density = TARGET
            ra = bpy.ops.texel.density_apply()
            status = bpy.context.scene.texel.status
            rd = bpy.ops.texel.density_detect()
        e = edge_density(o, img)
        c = S["crates"][name]
        c.update({"apply": list(ra), "apply_status": status, "detect": list(rd),
                  "readout": bpy.context.scene.texel.status.split("\n"),
                  "edges": len(e), "edge_lo": round(min(e), 3), "edge_hi": round(max(e), 3),
                  "want": want})
        if ra != {"FINISHED"} or rd != {"FINISHED"}:
            S["fails"].append(f"{name}: {ra} {rd}")
        if not all(abs(x - want) < 0.01 for x in e):
            S["fails"].append(f"{name}: edges {min(e):.3f} - {max(e):.3f}, want {want}")
    go.__name__ = f"apply_{i}"
    return go


def shot(name):
    def go():
        force_tab()
        for a in win.screen.areas:
            a.tag_redraw()
        with bpy.context.temp_override(window=win, screen=win.screen):
            bpy.ops.screen.screenshot(filepath=os.path.join(HERE, name))
    go.__name__ = "shot_" + name
    return go


def done():
    if len(S["crates"]) != 2 or any("readout" not in c for c in S["crates"].values()):
        S["fails"].append("a crate was not measured")
    S["tab"] = region("UI").active_panel_category
    S["area"] = {"x": area.x, "y": area.y, "w": area.width, "h": area.height}
    S["window"] = {"w": win.width, "h": win.height}
    S["blender"] = bpy.app.version_string
    S["texel_from"] = texel.__file__
    S["texel_version"] = list(texel.bl_info.get("version", ())) if hasattr(texel, "bl_info") else None
    S.pop("objs", None)
    with open(os.path.join(HERE, f"facts_{TAG}.json"), "w") as f:
        json.dump(S, f, indent=2)
    print("FACTS", json.dumps(S), flush=True)
    os._exit(1 if S["fails"] else 0)


STEPS = [build, viewport, wait, back_off, wait, wait, apply_one(0), wait, apply_one(1), wait, wait, wait,
         shot(f"{TAG}_full.png"), shot(f"{TAG}_full.png"), done]


def step():
    if time.time() - T0 > 240:
        S["fails"].append("watchdog")
        done()
    fn = STEPS.pop(0)
    try:
        force_tab()
        fn()
    except Exception as e:
        import traceback
        traceback.print_exc()
        S["fails"].append(f"{getattr(fn, '__name__', fn)}: {e!r}")
        done()
    return 0.8


bpy.app.timers.register(step, first_interval=2.0)
