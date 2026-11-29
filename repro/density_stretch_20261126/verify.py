"""@jasonstoneg 11-26: does the 0.5 m box stretch when Apply Density forces it to
16 px/unit? Runs the SHIPPED zip. Three default cubes (4 m, 1 m, 0.5 m), one
64x64 image, Detect -> target 16 -> Apply, then measures every face on BOTH
axes: texels along U and along V, and px/unit along each world edge. Stretch
would show as U px/unit != V px/unit.

Negative control: a 1 x 0.5 x 0.5 m box made by scaling default-cube UVs is
stretched before Apply, and the script reports whether Apply removes that.

  TEXEL_ZIP=dist/shipped/texel-0.2.7-SHIPPED-2026-11-05.zip blender --background --factory-startup --python verify.py
"""
import os, sys, zipfile, tempfile
import bpy, bmesh

ZIP = os.environ["TEXEL_ZIP"]
EXT = tempfile.mkdtemp(prefix="texel_dens_")
zipfile.ZipFile(ZIP).extractall(EXT)
sys.path.insert(0, EXT)
import texel
texel.register()
print(f"[env] blender {bpy.app.version_string}  zip {os.path.basename(ZIP)}  from {texel.__file__}")

SIZE = 64
img = bpy.data.images.new("Timber", SIZE, SIZE, alpha=True)
mat = bpy.data.materials.new("Timber")
mat.use_nodes = True
tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
tex.image = img

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)


def cube(name, size, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cube_add(size=size)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(mat)
    return o


def measure(o):
    """Per face: (texels_u, texels_v, px_per_unit_u, px_per_unit_v, on_grid)."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    uvl = bm.loops.layers.uv.active
    mw = o.matrix_world
    rows = []
    for f in bm.faces:
        loops = list(f.loops)
        us = [l[uvl].uv[0] * SIZE for l in loops]
        vs = [l[uvl].uv[1] * SIZE for l in loops]
        # per edge: world length and the UV delta along it
        du_px = dv_px = None
        for i, l in enumerate(loops):
            n = loops[(i + 1) % len(loops)]
            wl = ((mw @ n.vert.co) - (mw @ l.vert.co)).length
            du = abs(n[uvl].uv[0] - l[uvl].uv[0]) * SIZE
            dv = abs(n[uvl].uv[1] - l[uvl].uv[1]) * SIZE
            if du > dv:
                du_px = du / wl
            else:
                dv_px = dv / wl
        grid = all(abs(x - round(x)) < 1e-4 for x in us + vs)
        rows.append((max(us) - min(us), max(vs) - min(vs), du_px, dv_px, grid))
    bm.free()
    return rows


def show(tag, o):
    rows = measure(o)
    for i, (tu, tv, pu, pv, g) in enumerate(rows):
        print(f"[{tag}] {o.name} face {i}: {tu:.3f} x {tv:.3f} texels, "
              f"U {pu:.3f} px/unit, V {pv:.3f} px/unit, ratio {pu / pv:.4f}, on-grid {g}")
    return rows


def apply(o, target=16.0):
    bpy.context.view_layer.objects.active = o
    r1 = bpy.ops.texel.density_detect()
    s1 = bpy.context.scene.texel.status.replace("\n", " | ")
    bpy.context.scene.texel.target_density = target
    r2 = bpy.ops.texel.density_apply()
    s2 = bpy.context.scene.texel.status
    bpy.ops.texel.density_detect()
    s3 = bpy.context.scene.texel.status.replace("\n", " | ")
    print(f"[ops] {o.name}: detect {r1} '{s1}' -> apply {r2} '{s2}' -> detect '{s3}'")


fails = 0
for name, size in (("Stall", 4.0), ("Crate", 1.0), ("Box", 0.5)):
    o = cube(name, size)
    show("before", o)
    apply(o)
    rows = show("after", o)
    want = 16.0 * size
    for tu, tv, pu, pv, g in rows:
        ok = (abs(tu - want) < 1e-3 and abs(tv - want) < 1e-3
              and abs(pu - 16) < 1e-3 and abs(pv - 16) < 1e-3)
        fails += 0 if ok else 1
    print(f"[check] {name}: every face {want:g} x {want:g} texels at 16/16 px/unit, "
          f"all on-grid {all(r[4] for r in rows)} -> {'PASS' if not fails else 'FAIL'}")

# Negative control: a box that IS stretched going in (object scaled on one axis,
# default-cube UVs untouched). Does Apply Density remove the stretch?
o = cube("Plank", 0.5, scale=(2, 1, 1))
show("ctl-before", o)
apply(o)
rows = show("ctl-after", o)
stretched = [r for r in rows if abs(r[2] / r[3] - 1) > 0.01]
print(f"[control] Plank 1.0 x 0.5 x 0.5 m: {len(stretched)} of {len(rows)} faces still have U != V px/unit after Apply")

# Desk-found while reading the control: Detect says 16.0 / 1.0x spread on the
# Plank although its two 0.5 x 0.5 m end faces measure 21.3 px/unit on both
# axes. True area density per face, against what the readout claims:
def true_density(o):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
    uvl = bm.loops.layers.uv.active
    out = []
    for f in bm.faces:
        uv = [l[uvl].uv for l in f.loops]
        ua = sum(abs((uv[i][0] - uv[0][0]) * (uv[i + 1][1] - uv[0][1])
                     - (uv[i + 1][0] - uv[0][0]) * (uv[i][1] - uv[0][1])) * 0.5
                 for i in range(1, len(uv) - 1))
        out.append((ua * SIZE * SIZE / f.calc_area()) ** 0.5)
    bm.free()
    return out

td = true_density(o)
print(f"[scale] Plank, scale (2,1,1) NOT applied: readout '{bpy.context.scene.texel.status}'.replace; "
      f"true px/unit per face {[round(v, 2) for v in td]} -> spread {max(td) / min(td):.2f}x")

o2 = cube("PlankApplied", 0.5, scale=(2, 1, 1))
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
apply(o2)
td2 = true_density(o2)
print(f"[scale] PlankApplied, scale applied first: true px/unit per face {[round(v, 2) for v in td2]} "
      f"-> spread {max(td2) / min(td2):.2f}x")
rows2 = measure(o2)
print(f"[scale] PlankApplied: {sum(1 for r in rows2 if abs(r[2] / r[3] - 1) > 0.01)} of 6 faces still U != V (stretch stays; Apply scales evenly)")
print("RESULT:","THREE CUBES SQUARE: PASS" if not fails else f"THREE CUBES: {fails} FACES FAIL")
