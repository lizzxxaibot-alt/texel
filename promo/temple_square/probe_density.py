"""Build a gameshots scene (no render) and measure texel density per face edge.
Run: blender -b --factory-startup --python probe_density.py -- <texel_dir> <scene> <out_dir>
"""
import json
import os
import sys

argv = sys.argv[sys.argv.index("--") + 1:]
TEXEL_DIR, SCENE, OUT_DIR = argv[0], argv[1], argv[2]
src_path = os.path.join(TEXEL_DIR, "gameshots.py")
src = open(src_path, encoding="utf-8").read()

old = 'OUT = os.path.join(HERE, "promo", "shots", NAME)'
assert src.count(old) == 1, "OUT line not found exactly once"
src = src.replace(old, "OUT = %r" % os.path.join(OUT_DIR, "shots_" + SCENE))
old2 = "HERE = os.path.dirname(os.path.abspath(__file__))"
assert src.count(old2) == 1
src = src.replace(old2, "HERE = %r" % TEXEL_DIR)

sys.argv = sys.argv[:sys.argv.index("--") + 1] + [SCENE, "1"]
g = {"__name__": "gameshots_probe", "__file__": src_path}
exec(compile(src, src_path, "exec"), g)
g["SHOTS"][SCENE]()

import bpy  # noqa: E402

rows = {}
for o in bpy.data.objects:
    if o.type != "MESH" or not o.data.uv_layers.active or not o.data.materials:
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
    vals = []
    for p in o.data.polygons:
        li = list(p.loop_indices)
        for k in range(len(li)):
            a, b = li[k], li[(k + 1) % len(li)]
            va = o.data.vertices[o.data.loops[a].vertex_index].co
            vb = o.data.vertices[o.data.loops[b].vertex_index].co
            wl = (o.matrix_world @ va - o.matrix_world @ vb).length
            du = (uv[a].uv[0] - uv[b].uv[0]) * px[0]
            dv = (uv[a].uv[1] - uv[b].uv[1]) * px[1]
            ul = (du * du + dv * dv) ** 0.5
            if wl > 1e-6:
                vals.append(ul / wl)
    if vals:
        rows[o.name] = {"mat": mat.name, "img": img.name, "px": list(px),
                        "scale": [round(s, 3) for s in o.scale],
                        "lo": round(min(vals), 3), "hi": round(max(vals), 3),
                        "edges": len(vals)}

alll = [r["lo"] for r in rows.values()]
allh = [r["hi"] for r in rows.values()]
out = {"scene": SCENE, "objects": rows,
       "overall_lo": min(alll), "overall_hi": max(allh), "count": len(rows)}
with open(os.path.join(OUT_DIR, "density_%s.json" % SCENE), "w") as f:
    json.dump(out, f, indent=1)
print("PROBE_DONE", SCENE, len(rows), min(alll), max(allh), flush=True)
for k, r in sorted(rows.items()):
    print("  %-12s %-6s %s lo=%s hi=%s" % (k, r["mat"], r["px"], r["lo"], r["hi"]), flush=True)
