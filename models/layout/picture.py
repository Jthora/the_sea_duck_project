"""Cutaway side view of the layout, for docs/images/layout.png. Two steps, after running layout.py:

  blender -b -P models/layout/picture.py              renders output/layout/cutaway.png on the processor
  python models/layout/picture.py docs/images/layout.png    adds the labels
"""
import json, math, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; SRC = ROOT / "output/layout"
R = json.loads((SRC / "layout.json").read_text())
W, H, X0, X1, ZMID = 1800, 1080, -.9, 15.6, 2.05          # picture size and the window it shows, metres
K = W / (X1 - X0)

def render():
    import bpy, bmesh
    from mathutils import Matrix
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
    def mat(name, c, rough=.6, alpha=1):
        m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes["Principled BSDF"].inputs
        n["Base Color"].default_value = (*c, 1); n["Roughness"].default_value = rough; n["Alpha"].default_value = alpha; return m
    M = dict(skin=mat("skin", (.80, .82, .80)), edge=mat("edge", (.008, .13, .17)), cargo=mat("cargo", (.80, .42, .12)), person=mat("person", (.86, .13, .055)), engine=mat("engine", (.10, .30, .55)),
             wheel=mat("wheel", (.03, .03, .035)), floor=mat("floor", (.10, .36, .40)), bulk=mat("bulk", (.02, .20, .26)), ghost=mat("ghost", (.30, .55, .60), .6, .38), door=mat("door", (.75, .55, .05)), red=mat("bed", (.55, .10, .25)))
    def pick(n):
        if n.startswith("shape"): return "skin"
        if n.startswith(("pilot", "loader")): return "person"
        if n.startswith("seat"): return "bulk"
        if n.startswith("engine"): return "engine"
        if n.startswith("propeller"): return "ghost"
        if "_down" in n: return "ghost" if "wheel" not in n else "wheel"
        if "wheel" in n: return "wheel"
        if n.startswith(("inner_door", "roof_hatch")): return "door"
        if n.startswith("bulkhead"): return "bulk"
        if n.endswith("floor"): return "floor"
        return "red" if n == "stretcher" else "cargo"
    skip = ("fuel_tank_left", "main_wheel_left", "main_leg_left", "side_door", "shape_float", "shape_strut", "engine_left", "propeller_left", "shape_spinner_left")
    for f in sorted((SRC / "stl").glob("*.stl")):
        n = f.stem
        if n.startswith(skip) or n.startswith("shape_") and n.endswith("_left"): continue
        bpy.ops.wm.stl_import(filepath=str(f)); o = bpy.context.object; o.name = n; o.data.materials.clear()
        hull = n in ("shape_hull_fore", "shape_hull_aft", "ramp")
        if hull or n in ("shape_wing_centre", "shape_nacelle_right"):          # slice, leave open and give the skin a thickness
            bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.0005)
            y = 3.55 if "nacelle" in n else .001
            if n.startswith("shape_hull"):                                      # the two hull solids meet at the step; remove the wall between them
                at = R["step_x_m"]
                bmesh.ops.delete(bm, geom=[q for q in bm.faces if abs(q.calc_center_median().x - at) < .002 and abs(q.normal.x) > .99], context="FACES")
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, 1, 0), clear_inner=True)
            bm.to_mesh(o.data); bm.free()
            t = o.modifiers.new("t", "SOLIDIFY"); t.thickness = .07; t.offset = -1; t.use_rim = True; t.material_offset_rim = 1; t.material_offset = 0
            o.data.materials.append(M["skin"]); o.data.materials.append(M["edge"])
        else: o.data.materials.append(M[pick(n)])
        if n == "ramp":                                                        # a second copy, lowered to the ground
            c = o.copy(); c.data = o.data.copy(); S.collection.objects.link(c); c.data.materials.clear(); c.data.materials.append(M["ghost"]); c.data.materials.append(M["ghost"])
            p = Matrix.Translation((R["ramp_hinge_x_m"], 0, R["ramp_hinge_z_m"]))
            c.matrix_world = p @ Matrix.Rotation(math.radians(R["ramp_swing_deg"]), 4, "Y") @ p.inverted()
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); S.collection.objects.link(o); S.camera = o
    c.type = "ORTHO"; c.ortho_scale = X1 - X0; o.location = ((X0 + X1) / 2, -60, ZMID); o.rotation_euler = (math.pi / 2, 0, 0)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.9, .95, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .75
    s = bpy.data.lights.new("s", "SUN"); s.energy = 2.4; s.angle = .3; so = bpy.data.objects.new("s", s); S.collection.objects.link(so); so.rotation_euler = (math.radians(62), 0, math.radians(-28))
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 48; S.cycles.use_denoising = True; S.cycles.transparent_max_bounces = 12
    S.render.film_transparent = True; S.render.resolution_x, S.render.resolution_y = W, H; S.view_settings.view_transform = "Standard"
    S.render.threads_mode = "FIXED"; S.render.threads = 6; S.render.filepath = str(SRC / "cutaway.png"); bpy.ops.render.render(write_still=True)

def label(out):
    from PIL import Image, ImageDraw, ImageFont
    BACK, INK, SOFT, CORAL, WATER = (244, 243, 236), (11, 52, 66), (86, 118, 128), (214, 73, 42), (46, 134, 160)
    f = lambda n, b=False: ImageFont.truetype(str(ROOT / "tools/fonts" / f"IBMPlexSans-{'SemiBold' if b else 'Regular'}.ttf"), n)
    im = Image.new("RGB", (W, H), BACK); d = ImageDraw.Draw(im)
    X = lambda x: (x - X0) * K; Z = lambda z: H / 2 - (z - ZMID) * K
    wl, g = R["draft_m"], -.25
    d.rectangle((0, Z(wl), W, Z(g)), fill=(214, 232, 235)); d.rectangle((0, Z(g), W, H), fill=(226, 221, 205))
    r = Image.open(SRC / "cutaway.png"); im.paste(r, (0, 0), r)
    for x in range(0, W, 26): d.line((x, Z(wl), x + 13, Z(wl)), fill=WATER, width=2)
    d.line((0, Z(g), W, Z(g)), fill=SOFT, width=2)
    x0, x1, _, _, z0, z1 = R["side_door_box_m"]
    for a, b in (((x0, z0), (x1, z0)), ((x1, z0), (x1, z1)), ((x1, z1), (x0, z1)), ((x0, z1), (x0, z0))):
        n = 12
        for i in range(0, n, 2): d.line([(X(a[0] + (b[0] - a[0]) * j / n), Z(a[1] + (b[1] - a[1]) * j / n)) for j in (i, i + 1)], fill=CORAL, width=4)
    cx, cz, cr = X(R["main_wheel_up_x_z_m"][0]), Z(R["main_wheel_up_x_z_m"][1]), .326 * K
    for i in range(0, 360, 24): d.arc((cx - cr, cz - cr, cx + cr, cz + cr), i, i + 14, fill=INK, width=3)
    def tag(text, at, to, sub=""):
        """Label with its middle at a picture position, and a line to a place on the aircraft."""
        w = max(d.textlength(text, f(23, True)), d.textlength(sub, f(20))); x, y = at; h = 58 if sub else 32
        px, py = X(to[0]), Z(to[1]); d.line((x, y + h if py > y else y, px, py), fill=INK, width=2); d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=INK)
        x = min(max(x, w / 2 + 14), W - w / 2 - 14)
        d.text((x, y), text, INK, f(23, True), anchor="ma"); d.text((x, y + 30), sub, SOFT, f(20), anchor="ma")
    d.text((36, 26), "What fits inside", INK, f(42, True)); d.text((38, 82), "Cutaway from the left, near side removed. Early layout for discussion, not a design to build.", SOFT, f(22))
    fl = R["hold_floor_above_keel_m"]
    tag("Two pilots", (190, 262), (2.95, fl + 1.6), "1.8 m tall")
    tag("Roof escape hatch", (455, 190), (4.2, 3.36))
    tag("Engine", (770, 150), (6.6, 3.45), "PT6A-60A, 1.83 m long")
    tag("Wing", (1050, 190), (8.6, 3.45), "fuel sits further out")
    tag("Watertight inner door", (1330, 262), (R["ramp_hinge_x_m"] - .2, fl + 1.45), "2.34 x 1.60 m")
    tag("Rear ramp, closed", (1590, 400), (11.7, 1.75))
    tag("Nose wheel, folded", (150, 890), (1.29, 1.05))
    tag("Stretcher", (490, 890), (4.6, fl + .45), "2.27 m")
    tag("Side door", (760, 890), (6.45, fl + .05), "dashed, 1.27 x 1.42 m")
    tag("Pallet with 1,000 kg", (1010, 890), (8.1, fl + .1), "2.74 x 2.24 m base")
    tag("Main wheel", (1230, 960), (9.09, .02), "down; dashed circle shows it folded")
    tag("Ramp, open", (1530, 890), (12.2, .45), f"{R['ramp_angle_keel_on_ground_deg']:.0f} degrees")
    d.text((W - 16, Z(wl) - 30), f"still water, draft {wl:.2f} m", WATER, f(20), anchor="ra"); d.text((W - 16, Z(g) + 6), "ground when on wheels", SOFT, f(20), anchor="ra")
    d.line((36, H - 34, 36 + 2 * K, H - 34), fill=INK, width=4); d.text((36 + 2 * K + 12, H - 48), "2 m", INK, f(22))
    im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG).save(out, optimize=True)

try: import bpy
except ImportError: label(sys.argv[1])
else: render()
