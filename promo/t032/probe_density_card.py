"""T-032: the density card (gallery slot 10, "10.5 on every face"), per edge.

Rebuilds density_shot.py's scene headless (three Blender default cubes at
3.2 / 1.0 / 0.38 m, joined, one 32 px texture), runs the same two operators the
card ran (texel.density_detect, then texel.density_apply at the detected
average), and measures px/unit per face edge before and after.

Run: blender -b --factory-startup --python probe_density_card.py -- <texel_dir> <out_dir>
"""
import json
import os
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
TEXEL_DIR, OUT_DIR = argv[0], argv[1]
sys.path.insert(0, TEXEL_DIR)
sys.path.insert(0, os.path.dirname(TEXEL_DIR))
import texel  # noqa: E402

try:
    texel.register()
except Exception:
    pass

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
img = bpy.data.images.load(os.path.join(TEXEL_DIR, "store", "tile_blockwall_32.png"))
mat = bpy.data.materials.new("Pixel")
mat.use_nodes = True
nt = mat.node_tree
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = img
tex.interpolation = "Closest"
nt.links.new(tex.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
for size, loc in ((3.2, (0.0, 0.0, 1.6)), (1.0, (2.6, 0.0, 0.5)),
                  (0.38, (2.6, 0.0, 1.19))):
    bpy.ops.mesh.primitive_cube_add(size=size, location=loc)
    bpy.context.active_object.data.materials.append(mat)
bpy.ops.object.select_all(action="SELECT")
bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
bpy.ops.object.join()
obj = bpy.context.active_object


def per_edge():
    px = img.size[0], img.size[1]
    uv = obj.data.uv_layers.active.data
    mw = obj.matrix_world
    vals, ratios = [], []
    for p in obj.data.polygons:
        li = list(p.loop_indices)
        fv = []
        for k in range(len(li)):
            a, b = li[k], li[(k + 1) % len(li)]
            va = obj.data.vertices[obj.data.loops[a].vertex_index].co
            vb = obj.data.vertices[obj.data.loops[b].vertex_index].co
            wl = (mw @ va - mw @ vb).length
            du = (uv[a].uv[0] - uv[b].uv[0]) * px[0]
            dv = (uv[a].uv[1] - uv[b].uv[1]) * px[1]
            fv.append((du * du + dv * dv) ** 0.5 / wl)
        vals += fv
        ratios.append(max(fv) / min(fv))
    return {"faces": len(obj.data.polygons), "edges": len(vals),
            "lo": round(min(vals), 4), "hi": round(max(vals), 4),
            "worst_face_ratio": round(max(ratios), 4)}


out = {"blender": bpy.app.version_string, "texture_px": list(img.size)}
out["before_edges"] = per_edge()
bpy.ops.texel.density_detect()
out["readout_before"] = bpy.context.scene.texel.status
out["target"] = round(bpy.context.scene.texel.target_density, 3)
bpy.ops.texel.density_apply()
out["after_edges"] = per_edge()
bpy.ops.texel.density_detect()
out["readout_after"] = bpy.context.scene.texel.status
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "density_card_edges.json"), "w") as f:
    json.dump(out, f, indent=1)
print("CARD_PROBE", json.dumps(out), flush=True)
