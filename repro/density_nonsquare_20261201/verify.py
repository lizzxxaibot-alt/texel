"""T-033 (texel-watch, 2026-12-01): does Apply Density under-deliver on a
non-square texture? Runs the SHIPPED zip.

Every case is one mesh, one image, target 30 px/unit. After Apply the script
measures, with the image's REAL width and height:
  - px/unit along every edge (pixel length of the UV edge / world length)
  - the true area density per face, sqrt(uv_area * W * H / world_area)
and prints the add-on's own Detect readout next to them.

Cases
  ctl-64x64-default   default cube unwrap, 64x64          (control, must hit 30)
  ctl-64x64-cubeproj  cube_project first, 64x64           (control, must hit 30)
  wide-default        default cube unwrap, 64x16
  wide-cubeproj       cube_project first, 64x16           (the corridor recipe)
  tall-default        default cube unwrap, 16x64
  plane-wide          default plane (2x2 m, UV 0..1), 64x16: the smallest case
  wide-128x32         default cube unwrap, 128x32          (same 4:1, other size)
  wide-64x32          default cube unwrap, 64x32           (2:1)

Then Snap UVs to Pixels on the 64x16 plane: are the V coordinates on the
16 px grid's corners afterwards?

  TEXEL_ZIP=dist/shipped/texel-0.2.7-SHIPPED-2026-11-05.zip blender --background --factory-startup --python verify.py
"""
import os, sys, zipfile, tempfile
import bpy, bmesh

ZIP = os.environ["TEXEL_ZIP"]
EXT = tempfile.mkdtemp(prefix="texel_nsq_")
zipfile.ZipFile(ZIP).extractall(EXT)
sys.path.insert(0, EXT)
import texel
texel.register()
print(f"[env] blender {bpy.app.version_string}  zip {os.path.basename(ZIP)}  from {texel.__file__}")

TARGET = 30.0

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)


def material(name, w, h):
    img = bpy.data.images.new(name, w, h, alpha=True)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = img
    mat.node_tree.nodes.active = tex        # cube_project reads aspect from the active image node
    return mat, img


def measure(o, w, h):
    """(edge px/unit list, per-face true area density list, per-face (U px/unit, V px/unit))."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    uvl = bm.loops.layers.uv.active
    mw = o.matrix_world
    edges, faces, axes = [], [], []
    for f in bm.faces:
        loops = list(f.loops)
        pu = pv = None
        for i, l in enumerate(loops):
            n = loops[(i + 1) % len(loops)]
            wl = ((mw @ n.vert.co) - (mw @ l.vert.co)).length
            du = abs(n[uvl].uv[0] - l[uvl].uv[0]) * w
            dv = abs(n[uvl].uv[1] - l[uvl].uv[1]) * h
            edges.append((du * du + dv * dv) ** 0.5 / wl)
            # axis-aligned UV edges only (true of every case here)
            if abs(n[uvl].uv[0] - l[uvl].uv[0]) > abs(n[uvl].uv[1] - l[uvl].uv[1]):
                pu = du / wl
            else:
                pv = dv / wl
        uv = [l[uvl].uv for l in loops]
        ua = sum(abs((uv[i][0] - uv[0][0]) * (uv[i + 1][1] - uv[0][1])
                     - (uv[i + 1][0] - uv[0][0]) * (uv[i][1] - uv[0][1])) * 0.5
                 for i in range(1, len(uv) - 1))
        wa = sum(((mw @ loops[i].vert.co - mw @ loops[0].vert.co)
                  .cross(mw @ loops[i + 1].vert.co - mw @ loops[0].vert.co)).length * 0.5
                 for i in range(1, len(loops) - 1))
        faces.append((ua * w * h / wa) ** 0.5)
        axes.append((pu, pv))
    bm.free()
    return edges, faces, axes


def run(name, w, h, kind="cube", cubeproj=False):
    mat, img = material(name, w, h)
    if kind == "cube":
        bpy.ops.mesh.primitive_cube_add(size=1.0)
    else:
        bpy.ops.mesh.primitive_plane_add(size=2.0)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(mat)
    if cubeproj:
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.cube_project(cube_size=1.0)
        bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.objects.active = o
    bpy.ops.texel.density_detect()
    before = bpy.context.scene.texel.status.replace("\n", " | ")
    e0, f0, a0 = measure(o, w, h)
    bpy.context.scene.texel.target_density = TARGET
    bpy.ops.texel.density_apply()
    applied = bpy.context.scene.texel.status
    bpy.ops.texel.density_detect()
    after = bpy.context.scene.texel.status.replace("\n", " | ")
    e, f, a = measure(o, w, h)
    us = [x[0] for x in a if x[0] is not None]
    vs = [x[1] for x in a if x[1] is not None]
    print(f"[{name}] image {w}x{h}  before: readout '{before}', true area density "
          f"{min(f0):.3f} - {max(f0):.3f}")
    print(f"[{name}] apply says '{applied}'; readout after '{after}'")
    print(f"[{name}] MEASURED after: edges {min(e):.3f} - {max(e):.3f} px/unit; "
          f"along U {min(us):.3f} - {max(us):.3f}, along V {min(vs):.3f} - {max(vs):.3f}; "
          f"true area density {min(f):.3f} - {max(f):.3f}; target {TARGET}")
    hit = all(abs(x - TARGET) < 0.01 for x in e)
    print(f"[{name}] every edge on target: {hit}")
    return o, hit, (min(f), max(f)), (min(us), max(us)), (min(vs), max(vs))


res = {}
res["ctl-64x64-default"] = run("ctl-64x64-default", 64, 64)
res["ctl-64x64-cubeproj"] = run("ctl-64x64-cubeproj", 64, 64, cubeproj=True)
res["wide-default"] = run("wide-default", 64, 16)
res["wide-cubeproj"] = run("wide-cubeproj", 64, 16, cubeproj=True)
res["tall-default"] = run("tall-default", 16, 64)
res["plane-wide"] = run("plane-wide", 64, 16, kind="plane")
res["wide-128x32"] = run("wide-128x32", 128, 32)
res["wide-64x32"] = run("wide-64x32", 64, 32)

# Snap UVs to Pixels on the 64x16 plane. Nudge the UVs off-grid first so the
# snap has something to do, then ask whether u*64 and v*16 are integers.
o = res["plane-wide"][0]
for l, uv in zip(o.data.uv_layers.active.data,
                 ((0.11, 0.30), (0.87, 0.30), (0.87, 0.71), (0.11, 0.71))):
    l.uv = uv
bpy.context.view_layer.objects.active = o
bpy.ops.texel.snap_uvs()
uvs = [tuple(l.uv) for l in o.data.uv_layers.active.data]
u_px = [u * 64 for u, v in uvs]
v_px = [v * 16 for u, v in uvs]
on_u = all(abs(x - round(x)) < 1e-4 for x in u_px)
on_v = all(abs(x - round(x)) < 1e-4 for x in v_px)
print(f"[snap] '{bpy.context.scene.texel.status}'")
print(f"[snap] plane-wide 64x16 after Snap: u in px {[round(x, 3) for x in u_px]} on-grid {on_u}; "
      f"v in px {[round(x, 3) for x in v_px]} on-grid {on_v}")

ctl_ok = res["ctl-64x64-default"][1] and res["ctl-64x64-cubeproj"][1]
nonsq = [k for k in ("wide-default", "wide-cubeproj", "tall-default", "plane-wide",
                     "wide-128x32", "wide-64x32") if not res[k][1]]
print(f"RESULT: controls on target: {ctl_ok}; non-square cases off target: {len(nonsq)} of 6 {nonsq}; "
      f"snap V on 16 px grid: {on_v}")
