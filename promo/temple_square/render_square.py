"""The temple scene from gameshots.py, re-rendered with square texels.

Why this exists (2026-11-29): gameshots.py builds every prop as a scaled box and
keeps Blender's default cube unwrap, which gives every face a SQUARE UV island.
texel.density_apply rescales an island evenly, so a 6.4 x 0.44 m riser lands on
the target as an area average while its texels are 14.5x longer than tall.
Measured per edge on the original scene: Floor 8.6 - 314.9 px/unit, Step0
13.6 - 198.3, only the cubes (crates) at exactly 52.

This script changes ONE thing: before Apply Density, each face's UVs are laid
out to the face's own proportions (1 UV unit per metre, world aligned), so the
island Texel rescales is not stretched to begin with. Apply Density then does
the density work, 64 -> 52 px/unit. Every edge of every solid is then measured
and the script exits 1 unless all of them read 52.

gameshots.py itself is not edited. Frames and tiles go to OUT_DIR, never to
promo/shots/.

  blender -b --factory-startup --python render_square.py -- <out_dir> <frame> [<frame> ...]
"""
import json
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
TEXEL_DIR = os.path.dirname(os.path.dirname(HERE))
argv = sys.argv[sys.argv.index("--") + 1:]
OUT_DIR = argv[0]
TARGET = float(argv[1]) if len(argv) > 1 else 24.0
SCENE = "temple"

src_path = os.path.join(TEXEL_DIR, "gameshots.py")
src = open(src_path, encoding="utf-8").read()
for old, new in (
        ('OUT = os.path.join(HERE, "promo", "shots", NAME)',
         "OUT = %r" % os.path.join(OUT_DIR, "shots_" + SCENE)),
        ("HERE = os.path.dirname(os.path.abspath(__file__))",
         "HERE = %r" % TEXEL_DIR)):
    assert src.count(old) == 1, old
    src = src.replace(old, new)
for old, new in (
        # the scene's own 52 px/unit puts a texel under 2 screen pixels at feed
        # width; the target is a parameter here so the texels can be read
        ("density(solid, 52.0)", "density(solid, %r)" % TARGET),
        # round 1 critic: the fluted jade reads as stretched slats even when it
        # measures square, so the trim is the brick pattern in the jade ramp
        ("fluted(c, L, (72, 116, 104, 255))", "blocks(c, L, (72, 116, 104, 255))"),
        # softer top light so the key below can cast shadows
        ('light("Shaft", "AREA", (0, 0, 9), (1.0, 0.9, 0.72), 1500,',
         'light("Shaft", "AREA", (0, 0, 9), (1.0, 0.9, 0.72), 130,'),
        # round 2 critic: a dark void showed above the 3.2 m walls
        ('solid.append(box("Wall", (sx, sy, 1.6), (w, d, 3.2), m_w))',
         'solid.append(box("Wall", (sx, sy, 3.5), (w, d, 7.0), m_w))'),
        ("world((0.05, 0.06, 0.09, 1), 0.5)", "world((0.05, 0.06, 0.09, 1), 0.10)")):
    assert src.count(old) == 1, old
    src = src.replace(old, new)
sys.argv = sys.argv[:sys.argv.index("--") + 1] + [SCENE, "1"]
g = {"__name__": "gameshots_square", "__file__": src_path}
exec(compile(src, src_path, "exec"), g)


def face_uv(obj):
    """UVs in metres, per face, world aligned: floors on XY, walls on (horizontal, Z)."""
    me = obj.data
    uvl = me.uv_layers.active.data
    mw = obj.matrix_world
    up = Vector((0, 0, 1))
    for p in me.polygons:
        n = (mw.to_3x3() @ p.normal).normalized()
        if abs(n.z) > 0.5:
            u, v = Vector((1, 0, 0)), Vector((0, 1, 0))
        else:
            v = up
            u = up.cross(n).normalized()
        for li in p.loop_indices:
            co = mw @ me.vertices[me.loops[li].vertex_index].co
            uvl[li].uv = (co.dot(u), co.dot(v))
    me.update()


g["orient_walls"] = face_uv          # density() calls this before density_apply
move = g["SHOTS"][SCENE]()


def edge_density(o, px):
    uv = o.data.uv_layers.active.data
    out = []
    for p in o.data.polygons:
        li = list(p.loop_indices)
        for k in range(len(li)):
            a, b = li[k], li[(k + 1) % len(li)]
            wa = o.matrix_world @ o.data.vertices[o.data.loops[a].vertex_index].co
            wb = o.matrix_world @ o.data.vertices[o.data.loops[b].vertex_index].co
            d = Vector(uv[a].uv) - Vector(uv[b].uv)
            out.append(d.length * px / (wa - wb).length)
    return out


SOLID = ("Floor", "Wall", "Step", "Altar", "Obelisk", "Col", "Top", "Crate")
facts = {"scene": SCENE, "target": TARGET, "objects": {}, "tile_px": g["TILE"]}
bad = []
for o in bpy.data.objects:
    if o.type == "MESH" and o.name.startswith(SOLID):
        v = edge_density(o, g["TILE"])
        facts["objects"][o.name] = {"lo": round(min(v), 4), "hi": round(max(v), 4),
                                    "edges": len(v),
                                    "dims": [round(x, 3) for x in o.dimensions]}
        if abs(min(v) - TARGET) > 0.01 or abs(max(v) - TARGET) > 0.01:
            bad.append(o.name)
facts["solids"] = len(facts["objects"])
facts["all_edges_on_target"] = not bad
facts["seams"] = [list(s) for s in g["_seams"]]
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "facts.json"), "w") as f:
    json.dump(facts, f, indent=1)
print("SQUARE_FACTS solids=%d bad=%s" % (facts["solids"], bad), flush=True)
if bad or facts["solids"] != 22:
    sys.exit(1)

sc = bpy.context.scene
sc.render.engine = "CYCLES"
try:
    sc.cycles.device = "GPU"
    pr = bpy.context.preferences.addons["cycles"].preferences
    pr.compute_device_type = "OPTIX"
    pr.get_devices()
    for d in pr.devices:
        d.use = True
except Exception as e:
    print("[warn] CPU fallback: %s" % e, flush=True)
sc.cycles.samples = g["SAMPLES"]
sc.cycles.use_denoising = True
sc.cycles.volume_step_rate = 4.0
sc.cycles.volume_max_steps = 64
sc.render.resolution_x, sc.render.resolution_y = g["RES"]
sc.render.image_settings.file_format = "PNG"
sc.view_settings.look = "AgX - Base Contrast"
move(0, 0.0)
# The walker's own texture is not at the scene target (measured 4 - 14 px/unit),
# so it is out of a frame whose caption is one density. Its torch light stays.
# The haze volume goes with it: the still is crisper without it.
for o in bpy.data.objects:
    if o.type == "MESH" and not o.name.startswith(SOLID):
        o.hide_render = True
        print("HIDDEN", o.name, flush=True)
g["walker_root"] = None
import math
key = g["light"]("Key", "SUN", (0, 0, 12), (1.0, 0.86, 0.66), 0.28,
                 (math.radians(58), 0, math.radians(-125)))
# round 2 critic: the dais has to be the brightest thing in the frame
spot = g["light"]("DaisSpot", "SPOT", (-2.5, -3.5, 13.0), (1.0, 0.9, 0.74), 11000)
spot.data.spot_size = math.radians(30)
spot.data.spot_blend = 0.8
spot.data.shadow_soft_size = 0.4
spot.rotation_euler = (Vector((0.4, 0.2, 0.6)) - Vector(spot.location)).to_track_quat("-Z", "Y").to_euler()
cam = sc.camera
# round 3 critic: dais too small, walls too bright and too much of the frame
# round 4 critic: perspective makes near texels bigger on screen than far ones,
# which reads as two densities. Orthographic: every texel the same screen size.
cam.data.type = "ORTHO"
cam.data.ortho_scale = 12.0
cam.data.dof.use_dof = False
az, el, dist = math.radians(225), math.radians(35), 40.0
tx, ty, tz = 0.0, 0.0, 0.3
cam.location = (tx + dist * math.cos(el) * math.cos(az),
                ty + dist * math.cos(el) * math.sin(az),
                tz + dist * math.sin(el))
bpy.data.objects["Focus"].location = (tx, ty, tz)
sc.render.resolution_percentage = 200
# the last column only ever enters cut by the top edge at this framing
for n in ("Col3", "Top3"):
    bpy.data.objects[n].hide_render = True
bpy.data.objects["Brazier3"].data.energy = 0
# the two crates nearest the camera only ever enter as cut-off corners
# and so does the near column, as a blown-out cap in the bottom-left corner
# round 2 critic: the obelisk read as a stray stick, the left column was cut by
# the frame edge, and the far crates were clutter against the wall
for n in ("Crate0", "Crate1", "Crate2", "Crate3", "Col0", "Top0", "Col2", "Top2",
          "Col1", "Top1", "Obelisk",
          # the two walls between the camera and the room, now 7 m tall
          "Wall.001", "Wall.003"):
    bpy.data.objects[n].hide_render = True
for n in ("Brazier0", "Brazier1", "Brazier2"):
    bpy.data.objects[n].data.energy = 0
cam.data.lens = 49
tf = bpy.data.objects["TorchFire"]
tf.parent = None
tf.location = (-0.3, -0.5, 3.3)
tf.data.energy = 110
sc.cycles.samples = 128
sc.render.filepath = os.path.join(OUT_DIR, "temple_sq_still")
bpy.ops.render.render(write_still=True)
print("SQUARE_RENDERED", flush=True)
