"""Pictures of the slimmer Sea Duck, made in Blender 5. Run models/slim/slim.py first.

    blender -b -P models/slim/render.py -- VIEW OUTPUT.png [WIDTH] [SAMPLES]      VIEW is rear, front or side
Livery colours are the project's own.
"""
import bpy, json, math, pathlib, sys
import numpy as np
from mathutils import Matrix, Vector
view, out = sys.argv[sys.argv.index("--") + 1:][:2]; rest = sys.argv[sys.argv.index("--") + 3:]; W = int(rest[0]) if rest else 1400; SAMPLES = int(rest[1]) if len(rest) > 1 else 48
ROOT = pathlib.Path(__file__).resolve().parents[2]; OPEN = json.loads((ROOT / "output/slim/checks.json").read_text())["cover_open_deg"]
WHITE, TEAL, CORAL, DARK, GREY = (.86, .85, .80), (.008, .13, .17), (.86, .13, .055), (.012, .016, .02), (.35, .37, .38)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene


def material(name, colour, rough=.32, metal=0, coat=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes["Principled BSDF"].inputs
    n["Base Color"].default_value = (*colour, 1); n["Roughness"].default_value = rough; n["Metallic"].default_value = metal; n["Coat Weight"].default_value = coat; return m


LX, LZ = 13.6, 3.4
def livery():
    w, h = 4096, 1024; X, Z = np.meshgrid((np.arange(w) + .5) / w * LX, (np.arange(h) + .5) / h * LZ); img = np.ones((h, w, 4), np.float32); img[..., :3] = WHITE
    line = 1.02 + .45 * np.clip((1.8 - X) / 1.8, 0, 1) ** 1.5 + .28 * np.clip((X - 7.5) / 5.8, 0, 1) ** 1.4
    def paint(m, c): img[m, :3] = c
    paint(Z < line, TEAL); paint((Z >= line) & (Z < line + .13), CORAL)
    paint((Z > 2.13 + .10 * (X - .6)) & (X > .62) & (X < 2.55) & (Z < 2.98), DARK); paint((np.abs(X - 1.55) < .035) & (Z > 2.1) & (Z < 2.98), WHITE)
    for cx in (3.3, 4.2, 5.1, 6.0, 6.9): r = (np.abs((X - cx) / .17) ** 4 + np.abs((Z - 2.33) / .21) ** 4); paint(r < 1.35, GREY); paint(r < 1, DARK)
    im = bpy.data.images.new("livery", w, h, float_buffer=True); im.colorspace_settings.name = "Linear Rec.709"; im.pixels.foreach_set(img.ravel()); im.update()
    m = material("hull", WHITE); t = m.node_tree; x = t.nodes.new("ShaderNodeTexImage"); x.image = im; t.links.new(x.outputs["Color"], t.nodes["Principled BSDF"].inputs["Base Color"]); return m


M = {k: material(k, *v) for k, v in dict(white=(WHITE,), teal=(TEAL,), coral=(CORAL,), blade=((.03, .03, .035), .4), tyre=((.02, .02, .02), .8, 0, 0), metal=((.55, .57, .6), .3, 1), floor=((.72, .74, .75), .8, 0, 0), deck=((.80, .55, .10), .6, 0, 0)).items()}; hull = livery()
undo = Matrix.Translation((10, 0, 2.94)) @ Matrix.Rotation(math.radians(OPEN), 4, "Y") @ Matrix.Translation((-10, 0, -2.94))
for f in sorted((ROOT / "output/slim/stl").glob("*.stl")):
    bpy.ops.wm.stl_import(filepath=str(f)); o = bpy.context.object; n = f.stem; o.name = n
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.object.mode_set(mode="OBJECT"); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(24))
    mat = hull if n[:4] == "hull" or n == "cover" else M["coral"] if n[:3] == "fin" or n[:4] == "spin" else M["blade"] if n[:5] == "blade" else M["tyre"] if n[:5] == "wheel" else M["metal"] if n[:4] in ("leg_", "nose") else M["deck"] if n in ("deck", "inner_door") else M["teal"] if n[:7] in ("nacelle", "float_r", "float_l") else M["white"]
    o.data.materials.clear(); o.data.materials.append(mat)
    if mat == hull:
        uv = o.data.uv_layers.new(name="side")
        for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; v = undo @ v if n == "cover" else v; uv.data[l.index].uv = (v.x / LX, v.z / LZ)
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, -.25)); bpy.context.object.data.materials.append(M["floor"])
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"].inputs; b[0].default_value = (.74, .82, .90, 1); b[1].default_value = .9
sun = bpy.data.lights.new("s", "SUN"); sun.energy = 3.2; sun.angle = .05; so = bpy.data.objects.new("s", sun); S.collection.objects.link(so)
at = dict(rear=((25.5, 5.6, 2.1), (11.2, .55, 2.75), 36, (.75, .1, .95)), front=((-13, 17, 4.6), (8.8, -.4, 2.6), 38, (.7, .2, 2.4)), side=((9.2, 60, 3.0), (9.2, 0, 2.75), 50, (.7, .15, 2.6)))[view]; so.rotation_euler = at[3]
c = bpy.data.cameras.new("cam"); o = bpy.data.objects.new("cam", c); S.collection.objects.link(o); c.lens = at[2]; o.location = at[0]; o.rotation_euler = (Vector(at[1]) - Vector(at[0])).to_track_quat("-Z", "Y").to_euler(); S.camera = o
if view == "side": c.type = "ORTHO"; c.ortho_scale = 21
S.render.engine = "CYCLES"; C = S.cycles; C.samples = SAMPLES; C.use_denoising = True; C.max_bounces = 5; C.device = "CPU"; C.use_adaptive_sampling = True; C.adaptive_threshold = .03; S.render.threads_mode = "FIXED"; S.render.threads = 4
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.render.resolution_x = W; S.render.resolution_y = int(W * (.42 if view == "side" else .56)); S.render.filepath = str(pathlib.Path(out).resolve()); bpy.ops.render.render(write_still=True)
