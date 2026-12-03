"""The 0.2.8 regression cases, run on a BUILT zip (ACTIONS.md T-031, T-034).

The three cases the two bug entries in ROADMAP.md name:
  Plank          0.5 m cube, object scale (2, 1, 1) not applied, 64x64, target 16
                 -> true per-face density must equal the readout within 0.01
  plane-wide     default 2 m plane, UV 0..1, 64x16, target 30
  wide-cubeproj  1 m cube, cube-projected, 64x16, target 30
                 -> readout must equal the true area density within 0.01
  snap           Snap UVs on the 64x16 plane -> V must be whole pixels of 16

Everything is measured off the mesh with the image's real width and height and
the object matrix. Nothing here calls the add-on's own arithmetic.

Must FAIL on dist/shipped/texel-0.2.7-SHIPPED-2026-11-05.zip and PASS on 0.2.8.

  TEXEL_ZIP=dist/texel-0.2.8.zip blender --background --factory-startup --python verify.py
"""
import os, sys, zipfile, tempfile
import bpy, bmesh

ZIP = os.environ["TEXEL_ZIP"]
EXT = tempfile.mkdtemp(prefix="texel_dpatch_")
zipfile.ZipFile(ZIP).extractall(EXT)
sys.path.insert(0, EXT)
import texel
texel.register()
print(f"[env] blender {bpy.app.version_string}  zip {os.path.basename(ZIP)}  from {texel.__file__}")

fails = []


def check(name, cond, detail=""):
    print(f"[{'ok  ' if cond else 'FAIL'}] {name}  {detail}")
    if not cond:
        fails.append(name)


for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)


def make(name, w, h, kind="cube", size=1.0, scale=(1, 1, 1), cubeproj=False):
    img = bpy.data.images.new(name, w, h, alpha=True)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = img
    mat.node_tree.nodes.active = tex
    if kind == "cube":
        bpy.ops.mesh.primitive_cube_add(size=size)
    else:
        bpy.ops.mesh.primitive_plane_add(size=size)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(mat)
    if cubeproj:
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.cube_project(cube_size=1.0)
        bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.update()
    bpy.context.view_layer.objects.active = o
    return o


def true_density(o, w, h):
    bm = bmesh.new(); bm.from_mesh(o.data)
    uvl = bm.loops.layers.uv.active
    mw = o.matrix_world
    out = []
    for f in bm.faces:
        loops = list(f.loops)
        uv = [l[uvl].uv for l in loops]
        ua = sum(abs((uv[i][0] - uv[0][0]) * (uv[i + 1][1] - uv[0][1])
                     - (uv[i + 1][0] - uv[0][0]) * (uv[i][1] - uv[0][1])) * 0.5
                 for i in range(1, len(uv) - 1))
        wa = sum(((mw @ loops[i].vert.co - mw @ loops[0].vert.co)
                  .cross(mw @ loops[i + 1].vert.co - mw @ loops[0].vert.co)).length * 0.5
                 for i in range(1, len(loops) - 1))
        out.append((ua * w * h / wa) ** 0.5)
    bm.free()
    return out


def apply_and_read(target):
    bpy.context.scene.texel.target_density = target
    bpy.ops.texel.density_apply()
    bpy.ops.texel.density_detect()
    return bpy.context.scene.texel.target_density, bpy.context.scene.texel.status.replace("\n", " | ")


o = make("Plank", 64, 64, size=0.5, scale=(2, 1, 1))
avg, status = apply_and_read(16.0)
td = true_density(o, 64, 64)
check("Plank: true per-face density equals the readout within 0.01",
      all(abs(d - avg) < 0.01 for d in td),
      f"readout '{status}', true {[round(d, 2) for d in td]}")

for name, kw in (("plane-wide", dict(kind="plane", size=2.0)),
                 ("wide-cubeproj", dict(cubeproj=True))):
    o = make(name, 64, 16, **kw)
    avg, status = apply_and_read(30.0)
    td = true_density(o, 64, 16)
    check(f"{name}: readout equals the true area density within 0.01",
          all(abs(d - avg) < 0.01 for d in td),
          f"readout '{status}', true {min(td):.3f} - {max(td):.3f}")
    check(f"{name}: the true area density is the target (30)",
          all(abs(d - 30.0) < 0.01 for d in td), f"true {min(td):.3f} - {max(td):.3f}")

o = bpy.data.objects["plane-wide"]
for l, uv in zip(o.data.uv_layers.active.data,
                 ((0.11, 0.30), (0.87, 0.30), (0.87, 0.71), (0.11, 0.71))):
    l.uv = uv
bpy.context.view_layer.objects.active = o
bpy.ops.texel.snap_uvs()
v_px = [l.uv[1] * 16 for l in o.data.uv_layers.active.data]
check("snap: V on the 64x16 plane is whole pixels of 16",
      all(abs(x - round(x)) < 1e-4 for x in v_px),
      f"v in px {[round(x, 3) for x in v_px]}; status '{bpy.context.scene.texel.status}'")

print(f"RESULT {os.path.basename(ZIP)}: " + ("ALL PASS" if not fails else f"{len(fails)} FAILED: {fails}"))
sys.exit(1 if fails else 0)
