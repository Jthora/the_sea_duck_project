"""Pictures of the concept shape, made in Blender 5.

blender -b -P models/concept/render.py -- SCENE OUTPUT.png [WIDTH] [SAMPLES]
SCENE is hero, sections, studio, or a flat view for drawings: front, side, top. Run models/concept/concept.py first.
End OUTPUT with .blend to save a Blender file instead of a picture.
Livery colours are the project's own.
"""
import bpy, json, math, pathlib, sys
from mathutils import Matrix, Vector, noise
scene_name, out = sys.argv[sys.argv.index("--") + 1:][:2]
rest = sys.argv[sys.argv.index("--") + 3:]
W = int(rest[0]) if rest else 1600
SAMPLES = int(rest[1]) if len(rest) > 1 else 96
ROOT = pathlib.Path(__file__).resolve().parents[2]
B = 22.9          # the scenes are laid out for this span; other sizes are scaled to fit the picture
FIT = B / json.loads((ROOT / "output/concept/checks.json").read_text())["span_m"]
WHITE, TEAL, CORAL, DARK, GREY = (.86, .85, .80), (.008, .13, .17), (.86, .13, .055), (.012, .016, .02), (.35, .37, .38)
SECTION_COLOURS = [(.86, .13, .055), (.95, .50, .06), (.02, .36, .40), (.80, .78, .70), (.03, .16, .33), (.36, .60, .42)]

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

def material(name, colour, rough=.32, metal=0, coat=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n = m.node_tree.nodes["Principled BSDF"].inputs
    n["Base Color"].default_value = (*colour, 1); n["Roughness"].default_value = rough
    n["Metallic"].default_value = metal; n["Coat Weight"].default_value = coat
    return m

def livery():
    """Side-view paint picture for the hull, from tools in Blender's own Python."""
    import numpy as np
    w, h = 4096, 1024; X, Z = np.meshgrid((np.arange(w) + .5) / w * .6, (np.arange(h) + .5) / h * .16)
    img = np.ones((h, w, 4), np.float32); img[..., :3] = WHITE
    def paint(mask, c): img[mask, :3] = c
    line = .052 + .030 * np.clip((X - .30) / .26, 0, 1) ** 1.5 + .012 * np.clip((.10 - X) / .10, 0, 1) ** 1.5
    paint(Z < line, TEAL); paint((Z >= line) & (Z < line + .0065), CORAL); paint((Z >= line + .0085) & (Z < line + .0105), TEAL)
    def inside(poly):
        m = np.ones_like(X, bool)
        for (x1, z1), (x2, z2) in zip(poly, poly[1:] + poly[:1]): m &= (x2 - x1) * (Z - z1) - (z2 - z1) * (X - x1) <= 0
        return m
    paint(inside([(.091, .1085), (.091, .150), (.1235, .150), (.1235, .1085)]) & (Z > .1085), DARK)
    paint(inside([(.1265, .1085), (.1265, .1345), (.146, .1345), (.151, .1085)]), DARK)
    def rounded(cx, cz, rx, rz, c, p=4): paint((np.abs((X - cx) / rx) ** p + (np.abs((Z - cz) / rz) ** p)) < 1, c)
    for cx in (.255, .285, .315, .345): rounded(cx, .1090, .0062, .0078, GREY); rounded(cx, .1090, .0050, .0066, DARK)
    rounded(.200, .0985, .0200, .0290, GREY); rounded(.200, .0985, .0190, .0280, WHITE); rounded(.200, .1100, .0050, .0066, DARK)
    hinge = (X > .455) & (np.abs(Z - (.030 + (X - .455) * .9)) < .0006)
    paint(hinge, GREY)
    im = bpy.data.images.new("livery", w, h, float_buffer=True); im.colorspace_settings.name = "Linear Rec.709"; im.pixels.foreach_set(img.ravel()); im.update()
    m = material("hull", WHITE); t = m.node_tree; tex = t.nodes.new("ShaderNodeTexImage"); tex.image = im
    t.links.new(tex.outputs["Color"], t.nodes["Principled BSDF"].inputs["Base Color"]); return m

M = {k: material(k, *v) for k, v in dict(white=(WHITE,), teal=(TEAL,), coral=(CORAL,), dark=(DARK, .15), blade=((.03, .03, .035), .4), metal=((.6, .6, .6), .25, 1)).items()}
hull_paint = livery()

def load():
    objs = {}
    for f in sorted((ROOT / "output/concept/stl").glob("*.stl")):
        bpy.ops.wm.stl_import(filepath=str(f)); o = bpy.context.object; o.name = n = f.stem; objs[n] = o; o.data.transform(Matrix.Scale(FIT, 4))
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.object.mode_set(mode="OBJECT")
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28))
        mat = (hull_paint if n.startswith("hull") else M["coral"] if n.startswith("fin") or n.startswith("spinner") else M["blade"] if n.startswith("blade") else
               M["teal"] if n[:4] in ("nace", "floa") else M["white"])
        o.data.materials.clear(); o.data.materials.append(mat)
        if n.startswith("hull"):
            uv = o.data.uv_layers.new(name="side")
            for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / B / .6, v.z / B / .16)
        if n.startswith("wing_") and n != "wing_centre":     # coral wing tips
            o.data.materials.append(M["coral"])
        if n.startswith("blade"):
            o.data.materials.append(M["coral"])
    return objs

def cut(o, axis, at, keep):
    """Slice a mesh and close it. keep is +1 or -1."""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); co = Vector((0, 0, 0)); co[axis] = at; no = Vector((0, 0, 0)); no[axis] = 1
    r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no, clear_outer=keep < 0, clear_inner=keep > 0)
    e = [g for g in r["geom_cut"] if isinstance(g, bmesh.types.BMEdge)]
    if e: bmesh.ops.holes_fill(bm, edges=e)
    bm.to_mesh(o.data); bm.free()

def split_tip(o, s):
    """Paint the outer wing coral by cutting it off as its own object."""
    t = o.copy(); t.data = o.data.copy(); S.collection.objects.link(t)
    cut(o, 1, s * .455 * B, -s); cut(t, 1, s * .455 * B, s)
    t.data.materials.clear(); t.data.materials.append(M["coral"]); return t

def camera(pos, target, lens):
    c = bpy.data.cameras.new("cam"); o = bpy.data.objects.new("cam", c); S.collection.objects.link(o); c.lens = lens; c.clip_end = 20000
    o.location = pos; o.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); S.camera = o; return o

def sky(elev, az, strength=.22):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; n = w.node_tree
    t = n.nodes.new("ShaderNodeTexSky")
    try: t.sky_type = "MULTIPLE_SCATTERING"
    except TypeError: t.sky_type = "NISHITA"
    t.sun_elevation = math.radians(elev); t.sun_rotation = math.radians(az); t.sun_intensity = .35; t.altitude = 50; t.sun_size = math.radians(1.2)
    n.links.new(t.outputs[0], n.nodes["Background"].inputs[0]); n.nodes["Background"].inputs[1].default_value = strength

def world(colour, strength):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"].inputs
    b[0].default_value = (*colour, 1); b[1].default_value = strength

def ocean(level, wave=.9):
    bpy.ops.mesh.primitive_plane_add(); o = bpy.context.object; m = o.modifiers.new("o", "OCEAN")
    m.geometry_mode = "GENERATE"; m.repeat_x = m.repeat_y = 8; m.resolution = m.viewport_resolution = 9; m.spatial_size = 60; m.size = 1
    m.wave_scale = wave; m.choppiness = 1.1; m.wind_velocity = 9; m.time = 3.2; m.random_seed = 4
    o.location = (-60, -430, level); mat = material("water", (.004, .06, .075), .06, 0, 0); t = mat.node_tree; bs = t.nodes["Principled BSDF"]; bs.inputs["IOR"].default_value = 1.333
    g = t.nodes.new("ShaderNodeNewGeometry"); prev = None       # small ripples as shading only, which costs no memory
    for scale, dist in ((.12, .9), (.9, .16), (4, .03)):
        nz = t.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 4
        bp = t.nodes.new("ShaderNodeBump"); bp.inputs["Distance"].default_value = dist; bp.inputs["Strength"].default_value = .55
        t.links.new(g.outputs["Position"], nz.inputs["Vector"]); t.links.new(nz.outputs[0], bp.inputs["Height"])
        if prev: t.links.new(prev.outputs[0], bp.inputs["Normal"])
        prev = bp
    t.links.new(prev.outputs[0], bs.inputs["Normal"])
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=15000, fill_type="NGON", location=(0, 0, level - 1.2)); bpy.context.object.data.materials.append(mat)

def island(x, y, r, h, level, seed):
    n = 110; V = []; F = []
    for i in range(n + 1):
        for j in range(n + 1):
            u, v = i / n * 2 - 1, j / n * 2 - 1; d = math.hypot(u, v)
            f = noise.fractal(Vector((u * 2.2 + seed, v * 2.2, seed)), 1.0, 2.1, 7)
            z = max(0, (1 - d) ** 1.35 if d < 1 else 0) * (1 + .75 * f) + .05 * f - .06 * d
            V.append((x + u * r, y + v * r, level + z * h))
    for i in range(n):
        for j in range(n): a = i * (n + 1) + j; F.append((a, a + n + 1, a + n + 2, a + 1))
    me = bpy.data.meshes.new("i"); me.from_pydata(V, [], F); o = bpy.data.objects.new("i", me); S.collection.objects.link(o)
    m = material("land", (.05, .10, .035), .95, 0, 0); t = m.node_tree; g = t.nodes.new("ShaderNodeNewGeometry"); s = t.nodes.new("ShaderNodeSeparateXYZ"); r_ = t.nodes.new("ShaderNodeValToRGB")
    t.links.new(g.outputs["Normal"], s.inputs[0]); t.links.new(s.outputs["Z"], r_.inputs[0]); t.links.new(r_.outputs[0], t.nodes["Principled BSDF"].inputs["Base Color"])
    r_.color_ramp.elements[0].position = .45; r_.color_ramp.elements[0].color = (.17, .12, .08, 1); r_.color_ramp.elements[1].position = .72; r_.color_ramp.elements[1].color = (.055, .12, .035, 1)
    me.materials.append(m); me.shade_smooth()

O = load(); tips = [split_tip(O["wing_right"], 1), split_tip(O["wing_left"], -1)]
S.render.engine = "CYCLES"; C = S.cycles; C.samples = SAMPLES; C.use_denoising = True; C.max_bounces = 6
C.device = "CPU"      # compiling for the graphics card needs more memory than a laptop with 8 GB can spare
C.use_adaptive_sampling = True; C.adaptive_threshold = .02; S.render.threads_mode = "FIXED"; S.render.threads = 6
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
S.render.resolution_x = W; S.render.filepath = str(pathlib.Path(out).resolve())

if scene_name == "hero":
    S.render.resolution_y = W // 2
    root = bpy.data.objects.new("root", None); S.collection.objects.link(root); root.location = (8, 0, 0)
    for o in list(O.values()) + tips: o.parent = root; o.matrix_parent_inverse.translation = (-8, 0, 0)
    root.rotation_euler = (math.radians(-13), math.radians(4), 0)
    for n, s in (("right", 1), ("left", -1)):        # spinning propellers, blurred by Cycles
        e = bpy.data.objects.new("hub", None); S.collection.objects.link(e); e.parent = root; e.location = (.255 * B - 8, s * .155 * B, .146 * B)
        for i in range(6):
            o = O[f"blade{i}_{n}"]; o.parent = e; o.matrix_parent_inverse.translation = (-.255 * B, -s * .155 * B, -.146 * B)
        for f, a in ((0, -1), (2, 1)): e.rotation_euler = (a * math.radians(38) + .3, 0, 0); e.keyframe_insert("rotation_euler", frame=f)
    S.frame_set(1); bpy.context.view_layer.update(); S.render.use_motion_blur = True; S.render.motion_blur_shutter = 1.0
    ocean(-7); island(1500, -900, 620, 190, -8, 3.1); island(2300, -100, 900, 200, -8, 8.4); island(700, -1900, 700, 150, -8, 5.7); island(2600, -2200, 1000, 300, -8, 1.3)
    sky(15, 200); camera((-18.5, 19.5, 6.3), (9.9, -1.2, 1.25), 37)
elif scene_name == "studio":
    S.render.resolution_y = int(W * .6); world((.75, .8, .85), 1.0)
    sun = bpy.data.lights.new("s", "SUN"); sun.energy = 3; so = bpy.data.objects.new("s", sun); S.collection.objects.link(so); so.rotation_euler = (.7, .3, 2.2)
    camera((-24, 26, 11), (9.5, 0, 1.6), 40)
elif scene_name == "sections":         # illustration only: real joints come from the structural design
    S.render.resolution_y = int(W * .56); world((.010, .035, .065), 1.0); pieces = []
    def chop(o, axis, cuts):
        edges = [None] + [c * B for c in cuts] + [None]
        for lo, hi in zip(edges, edges[1:]):
            t = o.copy(); t.data = o.data.copy(); S.collection.objects.link(t)
            if lo is not None: cut(t, axis, lo, 1)
            if hi is not None: cut(t, axis, hi, -1)
            pieces.append(t)
        o.hide_render = True
    chop(O["hull_fore"], 0, (.075, .19, .29)); chop(O["hull_aft"], 0, (.47,)); chop(O["wing_centre"], 1, (-.05, .05)); chop(O["tailplane"], 1, (-.08, .08))
    chop(O["wing_right"], 1, (.25, .35)); chop(O["wing_left"], 1, (-.35, -.25))
    for n in ("right", "left"):
        chop(O[f"boom_{n}"], 0, (.58, .72)); chop(O[f"nacelle_{n}"], 0, (.335,)); chop(O[f"fin_{n}"], 2, (.19,)); chop(O[f"float_{n}"], 0, (.385,))
    pieces += tips; paints = [material(f"p{i}", c, .38) for i, c in enumerate(SECTION_COLOURS)]; print("PIECES", len(pieces))
    mid = Vector((.40 * B, 0, .12 * B)); grow = Vector((.52, .36, .75))
    for i, t in enumerate(pieces):
        c = sum((v.co for v in t.data.vertices), Vector()) / len(t.data.vertices)
        t.location = Vector(((c - mid)[k] * grow[k] for k in range(3)))
        t.data.materials.clear(); t.data.materials.append(paints[i % len(paints)])
    for n, s in (("right", 1), ("left", -1)):
        d = Vector(((.20 * B - mid.x) * grow.x, s * .155 * B * grow.y, .026 * B * grow.z))
        for k in [k for k in O if k.endswith(n) and k[:4] in ("blad", "spin")]: O[k].location = d
        for k in (f"strut0_{n}", f"strut1_{n}"): O[k].location = ((.38 * B - mid.x) * grow.x, s * .39 * B * grow.y, -.02 * B * grow.z)
    for e, rot, size in ((420, (.55, .25, 2.3), 0), (150, (1.1, -.5, -.6), 0)):
        sun = bpy.data.lights.new("s", "SUN"); sun.energy = e / 100; sun.angle = .2; so = bpy.data.objects.new("s", sun); S.collection.objects.link(so); so.rotation_euler = rot
    S.world.node_tree.nodes["Background"].inputs[1].default_value = 1.6
    camera((-27, 30, 20), (9.8, -.9, 2.2), 41)
elif scene_name in ("front", "side", "top"):   # flat colours, one per part; drawing.py turns them into outlines
    S.render.resolution_y = W // 2 if scene_name != "top" else W; C.samples = 1; C.use_denoising = False; C.pixel_filter_type = "BOX"; C.filter_width = .01
    S.view_settings.view_transform = "Raw"; S.view_settings.look = "None"; world((0, 0, 0), 0)
    for i, (n, o) in enumerate(sorted(O.items())):
        m = bpy.data.materials.new("f"); m.use_nodes = True; t = m.node_tree; e = t.nodes.new("ShaderNodeEmission"); t.links.new(e.outputs[0], t.nodes["Material Output"].inputs[0])
        k = 7 if n.startswith("blade") or n.startswith("spin") else i % 23 + 8
        e.inputs[0].default_value = ((k * 37 % 97) / 110 + .1, (k * 61 % 89) / 100 + .1, (k * 17 % 83) / 95 + .1, 1)
        if n.startswith("hull"):
            x = t.nodes.new("ShaderNodeTexImage"); x.image = bpy.data.images["livery"]
            if scene_name == "side": t.links.new(x.outputs[0], e.inputs[0])
            else: e.inputs[0].default_value = (.9, .5, .2, 1)
        o.data.materials.clear(); o.data.materials.append(m)
    for t in tips: t.data.materials.clear(); t.data.materials.append(O["wing_right" if t.name.startswith("wing_right") else "wing_left"].data.materials[0])
    size = 1.06 * B; at = {"front": ((-60, 0, .15 * B), (0, 0, .15 * B)), "side": ((.44 * B, 60, .15 * B), (.44 * B, 0, .15 * B)), "top": ((.44 * B, 0, 60), (.44 * B, .0001, 0))}[scene_name]
    c = camera(*at, 50); c.data.type = "ORTHO"; c.data.ortho_scale = size
    if scene_name == "top": c.rotation_euler = (0, 0, math.radians(90))
S.render.film_transparent = False
if out.endswith(".blend"):        # open this one in Blender to look around
    bpy.data.images["livery"].pack(); bpy.ops.wm.save_as_mainfile(filepath=S.render.filepath)
else: bpy.ops.render.render(write_still=True)
