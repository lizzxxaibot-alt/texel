"""T-032: build a render_env.py scene exactly as the still was built (no render)
and measure texel density per face EDGE in world space.

Run: blender -b --factory-startup --python probe_env_density.py -- <texel_dir> <env> <out_dir>

render_env.py is executed from source with only its output paths redirected to
<out_dir>, so nothing under promo/envs is touched. Then the same four calls
main() makes before the camera are made here: tex, materials, build, light,
apply_density. The measurement is the one promo/temple_square/probe_density.py
takes: for each polygon edge, UV length in pixels / world length in units.
"""
import json
import os
import sys

argv = sys.argv[sys.argv.index("--") + 1:]
TEXEL_DIR, NAME, OUT_DIR = argv[0], argv[1], argv[2]
src_path = os.path.join(TEXEL_DIR, "render_env.py")
src = open(src_path, encoding="utf-8").read()

old = "HERE = os.path.dirname(os.path.abspath(__file__))"
assert src.count(old) == 1
src = src.replace(old, "HERE = %r" % TEXEL_DIR)
old = 'OUT = os.path.join(HERE, "promo", "envs", NAME)'
assert src.count(old) == 1
src = src.replace(old, "OUT = %r" % os.path.join(OUT_DIR, "scratch_" + NAME))

sys.argv = sys.argv[:sys.argv.index("--") + 1] + [NAME, "1"]
g = {"__name__": "render_env_probe", "__file__": src_path}
exec(compile(src, src_path, "exec"), g)

import bpy  # noqa: E402

bpy.ops.wm.read_factory_settings(use_empty=True)
ENV = g["ENV"]
images = ENV["tex"]()
mats = {k: g["make_material"](k, v) for k, v in images.items()}
ENV["build"](mats)
ENV["light"]()
g["apply_density"]()

arch = ENV["arch"]
d_arch, d_prop = ENV["dens"]
rows = {}
for o in bpy.data.objects:
    if o.type != "MESH" or o.name == "FogVolume":
        continue
    if not o.data.uv_layers.active or not o.data.materials:
        continue
    mat = o.data.materials[0]
    img = None
    if mat and mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image:
                img = n.image
    if img is None:
        continue
    px = img.size[0], img.size[1]
    uv = o.data.uv_layers.active.data
    mw = o.matrix_world
    vals = []
    face_ratio = []          # per face: widest edge density / narrowest
    for p in o.data.polygons:
        li = list(p.loop_indices)
        fv = []
        for k in range(len(li)):
            a, b = li[k], li[(k + 1) % len(li)]
            va = o.data.vertices[o.data.loops[a].vertex_index].co
            vb = o.data.vertices[o.data.loops[b].vertex_index].co
            wl = (mw @ va - mw @ vb).length
            du = (uv[a].uv[0] - uv[b].uv[0]) * px[0]
            dv = (uv[a].uv[1] - uv[b].uv[1]) * px[1]
            ul = (du * du + dv * dv) ** 0.5
            if wl > 1e-6:
                fv.append(ul / wl)
        vals += fv
        if fv and min(fv) > 0:
            face_ratio.append(max(fv) / min(fv))
    if not vals:
        continue
    base = o.name.split(".")[0]
    is_arch = any(base.startswith(a) for a in arch)
    rows[o.name] = {
        "class": "arch" if is_arch else "prop",
        "target": d_arch if is_arch else d_prop,
        "mat": mat.name, "px": list(px),
        "scale": [round(s, 3) for s in o.scale],
        "faces": len(o.data.polygons),
        "lo": round(min(vals), 3), "hi": round(max(vals), 3),
        "worst_face_ratio": round(max(face_ratio), 3) if face_ratio else None,
        "edges": len(vals),
    }

summary = {}
for cls in ("arch", "prop"):
    rs = [r for r in rows.values() if r["class"] == cls]
    if rs:
        summary[cls] = {"target": rs[0]["target"], "objects": len(rs),
                        "lo": min(r["lo"] for r in rs),
                        "hi": max(r["hi"] for r in rs),
                        "worst_face_ratio": max(r["worst_face_ratio"] or 0 for r in rs)}
out = {"env": NAME, "blender": bpy.app.version_string, "summary": summary,
       "objects": rows}
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "env_density_%s.json" % NAME), "w") as f:
    json.dump(out, f, indent=1)
print("PROBE_DONE", NAME, json.dumps(summary), flush=True)
for k, r in sorted(rows.items()):
    print("  %-16s %-5s tgt=%-5s %-10s %s scale=%s lo=%s hi=%s face_ratio=%s" % (
        k, r["class"], r["target"], r["mat"], r["px"], r["scale"], r["lo"],
        r["hi"], r["worst_face_ratio"]), flush=True)
