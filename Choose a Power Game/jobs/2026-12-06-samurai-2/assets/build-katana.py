# Builds the Samurai power's katana and saya (design P1 in jobs/2026-12-06-samurai-2/findings.md; owner's
# "Roblox Katana Weapon Schematic"). Template: reference/models/assets/battle-axe/build-battle-axe.py.
# Run inside Blender: exec(compile(open(p, encoding="utf-8").read(), p, "exec"), {"__name__": "__main__"}).
# Rebuilds the scene, saves the .blend and renders the round's views; EXPORT = True also writes the FBX and layout JSON.
# Units: 1 Blender unit = 1 stud. Blender (x, y, z) = Roblox (-x, z, y).
# Built upright along +z (kashira at z = 0, tip at the top, cutting edge towards +x, flats facing y), then placed by
# PLACE: the right-hand grip point at the R15 right hand's centre, blade forward. The saya shares the katana's frame,
# so the two rigs at the same transform = sheathed (D6).
import bpy, bmesh, math, json, os
from mathutils import Vector, Matrix

HERE = r"C:\Users\Abdul\OneDrive\Documents\RobloxProjects\Choose a Power Game\jobs\2026-12-06-samurai-2\assets"
ROUND = "round1"
EXPORT = False          # True once the owner approves the renders

STEEL, EDGE_C = "C9CFD6", "EEF3F7"      # blade flats, polished cutting edge
GOLD, BRONZE = "D4A637", "5A4632"       # habaki/seppa/menuki, tsuba
GREY, NAVY, WHITE = "8B929C", "1E2A4F", "E8E2D0"   # fuchi/kashira, tsuka-ito, samegawa diamonds
BLACK, DARK = "17171B", "3A3D44"        # saya lacquer, saya fittings
EMIT = {}

# ---- schematic sizes (studs) ----
KASHIRA, FUCHI_LO, TSUBA_LO, TSUBA_T = 0.08, 1.02, 1.10, 0.07
BLADE0 = TSUBA_LO + TSUBA_T             # habaki and blade start just above the tsuba
L = 4.45 - BLADE0                       # blade 3.28 (habaki included): total 4.45, hilt 1.1
SORI, W0, W1, KISSAKI = 0.16, 0.20, 0.17, 0.38   # curve depth, width at base / near tip, point length
T_BODY, T_EDGE = 0.07, 0.012
TSUKA_X, TSUKA_Y = 0.20, 0.14
GRIP_AT = 0.86          # right hand just under the fuchi; the left hand holds near the kashira
PLACE = Matrix.Rotation(math.radians(90), 4, "X") @ Matrix.Translation((0, 0, -GRIP_AT))  # +z -> forward (-y)


def reset():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for c in list(bpy.data.collections):
        bpy.data.collections.remove(c)
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
        for b in list(block):
            if b.users == 0:
                block.remove(b)


def collection(name):
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c


def material(hexcol):
    m = bpy.data.materials.get("M_" + hexcol)
    if m:
        return m
    m = bpy.data.materials.new("M_" + hexcol)
    lin = [(int(hexcol[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)] + [1]
    m.diffuse_color = lin
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = lin
        bsdf.inputs["Roughness"].default_value = 0.45
        bsdf.inputs["Metallic"].default_value = 0.0
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = lin
            bsdf.inputs["Emission Strength"].default_value = EMIT.get(hexcol, 0.0)
    return m


def rot(rx=0, ry=0, rz=0):
    return Matrix.Rotation(math.radians(rz), 4, "Z") @ Matrix.Rotation(math.radians(ry), 4, "Y") @ \
        Matrix.Rotation(math.radians(rx), 4, "X")


class Mesh:
    """One exported mesh of one colour, written in its rig's frame."""

    def __init__(self, name, hexcol, rig):
        self.name, self.hexcol, self.rig = name, hexcol, rig
        self.bm = bmesh.new()

    def box(self, c, size, bevel=0.0, m=Matrix()):
        self.before = set(self.bm.verts)
        g = bmesh.ops.create_cube(self.bm, size=1.0)["verts"]
        bmesh.ops.scale(self.bm, vec=Vector(size), verts=g)
        if bevel > 0:
            edges = list({e for v in g for e in v.link_edges})
            bmesh.ops.bevel(self.bm, geom=edges + g, offset=min(bevel, min(size) * 0.45), segments=1,
                            affect="EDGES", profile=0.5, clamp_overlap=True)
        self._finish_new(Matrix.Translation(Vector(c)) @ m)

    def prism(self, pts, y0, y1, m=Matrix()):
        """A flat-capped prism: polygon pts of (x, z), from y0 to y1 (concave caps are ear-clipped), then m."""
        self.before = set(self.bm.verts)
        a = [self.bm.verts.new((x, y0, z)) for x, z in pts]
        b = [self.bm.verts.new((x, y1, z)) for x, z in pts]
        n = len(pts)
        caps = [self.bm.faces.new(a), self.bm.faces.new(list(reversed(b)))]
        for i in range(n):
            j = (i + 1) % n
            self.bm.faces.new((a[i], a[j], b[j], b[i]))
        bmesh.ops.triangulate(self.bm, faces=caps, quad_method="BEAUTY", ngon_method="EAR_CLIP")
        self._finish_new(m)

    def wedge_strip(self, inner, outer, t_in, t_out):
        """A thin cutting edge: from the inner line (thickness t_in) out to a thin outer line (t_out), both
        lists of (x, z). Open on the inner side (the blade body covers it)."""
        ip = [self.bm.verts.new((x, t_in / 2, z)) for x, z in inner]
        im = [self.bm.verts.new((x, -t_in / 2, z)) for x, z in inner]
        op = [self.bm.verts.new((x, t_out / 2, z)) for x, z in outer]
        om = [self.bm.verts.new((x, -t_out / 2, z)) for x, z in outer]
        for i in range(len(inner) - 1):
            j = i + 1
            self.bm.faces.new((ip[i], op[i], op[j], ip[j]))
            self.bm.faces.new((im[j], om[j], om[i], im[i]))
            self.bm.faces.new((op[i], om[i], om[j], op[j]))
        self.bm.faces.new((ip[0], im[0], om[0], op[0]))
        k = len(inner) - 1
        self.bm.faces.new((ip[k], op[k], om[k], im[k]))

    def _finish_new(self, m):  # bmesh ops clear vertex tags, so new geometry is found by set difference
        new = [v for v in self.bm.verts if v not in self.before]
        bmesh.ops.transform(self.bm, matrix=m, verts=new)

    def finish(self, coll, place=Matrix()):
        bmesh.ops.transform(self.bm, matrix=place, verts=self.bm.verts)
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces)
        me = bpy.data.meshes.new(self.name)
        self.bm.to_mesh(me)
        self.bm.free()
        for p in me.polygons:
            p.use_smooth = False
        me.materials.append(material(self.hexcol))
        ob = bpy.data.objects.new(self.name, me)
        ob.parent = RIG.get(self.rig)
        ob["rig"] = self.rig
        me.calc_loop_triangles()
        ob["tris"] = len(me.loop_triangles)
        coll.objects.link(ob)
        return ob


reset()
parts = collection("Parts")
preview = collection("Preview")
rigs = collection("Rigs")
RIG = {}
for nm in ("Katana", "Saya"):
    e = bpy.data.objects.new("Rig_" + nm, None)
    e.empty_display_size = 0.3
    rigs.objects.link(e)
    RIG[nm] = e


# ---- blade lines: s = distance up the blade from BLADE0; the tip bends back towards the spine (-x) ----
def dx(s):
    return -SORI * (min(s, L) / L) ** 2


def width(s):
    return W0 + (W1 - W0) * min(s, L) / L


BODY_S = [(L - KISSAKI) * i / 10 for i in range(10)] + [L - KISSAKI + KISSAKI * i / 5 for i in range(6)]


def blade_at(s):
    """(spine x, shinogi x, edge x, z) at s; inside the kissaki the edge sweeps up to a point 18% in from the spine."""
    xs, w = dx(s) - W0 / 2, width(s)
    u = max(0.0, (s - (L - KISSAKI)) / KISSAKI)
    tip = xs + 0.18 * w
    spine = xs + (tip - xs) * u * u
    edge = tip + (xs + w - tip) * (1 - u ** 1.6)
    return spine, spine + 0.55 * (edge - spine), edge, BLADE0 + s


def build_katana():
    M = {}

    def mesh(key, hexcol):
        if key not in M:
            M[key] = Mesh(f"Katana_{key}_{hexcol}", hexcol, "Katana")
        return M[key]

    rows = [blade_at(s) for s in BODY_S]
    spine = [(r[0], r[3]) for r in rows]
    shin = [(r[1], r[3]) for r in rows]
    edge = [(r[2], r[3]) for r in rows]
    # blade flats (spine to shinogi line, plus the last tip triangle); then the thin bright edge out to the cut
    mesh("Blade", STEEL).prism(spine + [edge[-2]] + list(reversed(shin[:-1])), -T_BODY / 2, T_BODY / 2)
    mesh("Edge", EDGE_C).wedge_strip(shin[:-1], edge[:-1], T_BODY, T_EDGE)
    # habaki: gold collar round the blade base; seppa: thin gold washers either side of the tsuba
    mesh("Habaki", GOLD).box((dx(0.1), 0, BLADE0 + 0.1), (W0 + 0.05, T_BODY + 0.05, 0.2), bevel=0.02)
    sep = mesh("Seppa", GOLD)
    for z in (TSUBA_LO - 0.012, TSUBA_LO + TSUBA_T + 0.012):
        sep.box((0, 0, z), (TSUKA_X + 0.05, TSUKA_Y + 0.05, 0.024), bevel=0.008)
    # tsuba: dark bronze oval with two cut-outs beside the tang (an H plate + two caps, built flat then stood up)
    a, b, hole_x, hole_lo, hole_hi = 0.34, 0.29, 0.18, 0.12, 0.2

    def ox(y):
        return a * math.sqrt(max(0.0, 1 - (y / b) ** 2))

    ys = [-hole_hi + 2 * hole_hi * i / 4 for i in range(5)]
    h = [(ox(y), y) for y in ys] + [(hole_x, hole_hi), (hole_x, hole_lo), (-hole_x, hole_lo), (-hole_x, hole_hi)] + \
        [(-ox(y), y) for y in reversed(ys)] + \
        [(-hole_x, -hole_hi), (-hole_x, -hole_lo), (hole_x, -hole_lo), (hole_x, -hole_hi)]
    stand = Matrix.Translation((0, 0, TSUBA_LO + TSUBA_T / 2)) @ Matrix.Rotation(math.radians(-90), 4, "X")
    tsu = mesh("Tsuba", BRONZE)
    tsu.prism(h, -TSUBA_T / 2, TSUBA_T / 2, stand)
    for side in (1, -1):
        cap = [(ox(y), side * y) for y in (hole_hi + (b - hole_hi) * i / 4 for i in range(5))]
        cap = cap + [(-x, y) for x, y in reversed(cap)]
        tsu.prism(cap if side < 0 else list(reversed(cap)), -TSUBA_T / 2, TSUBA_T / 2, stand)
    # fuchi collar and kashira end cap: grey
    mesh("Fuchi", GREY).box((0, 0, (FUCHI_LO + TSUBA_LO) / 2), (TSUKA_X + 0.03, TSUKA_Y + 0.03, TSUBA_LO - FUCHI_LO),
                            bevel=0.02)
    mesh("Kashira", GREY).box((0, 0, KASHIRA / 2), (TSUKA_X + 0.04, TSUKA_Y + 0.04, KASHIRA), bevel=0.03)
    # tsuka: white samegawa core; navy ito crosses on both flats (white diamonds show between) and covers the sides
    mesh("Tsuka", WHITE).box((0, 0, (KASHIRA + FUCHI_LO) / 2), (TSUKA_X, TSUKA_Y, FUCHI_LO - KASHIRA))
    ito = mesh("Ito", NAVY)
    n, run = 6, FUCHI_LO - KASHIRA
    seg = run / n
    ang = math.degrees(math.atan2(seg, TSUKA_X))
    for k in range(n):
        zc = KASHIRA + seg * (k + 0.5)
        for fy in (1, -1):
            for sgn in (1, -1):
                ito.box((0, fy * (TSUKA_Y / 2 + 0.012), zc), (math.hypot(TSUKA_X, seg) * 0.92, 0.024, 0.05),
                        m=rot(ry=sgn * ang))
    for fx in (1, -1):
        ito.box((fx * (TSUKA_X / 2 + 0.012), 0, (KASHIRA + FUCHI_LO) / 2), (0.024, TSUKA_Y + 0.05, run))
    # menuki: small gold ornaments under the wrap, one per flat
    men = mesh("Menuki", GOLD)
    for fy, zc in ((1, 0.62), (-1, 0.5)):
        men.box((0.02 * fy, fy * (TSUKA_Y / 2 + 0.02), zc), (0.1, 0.03, 0.16), bevel=0.01)
    return [m.finish(parts, PLACE) for m in M.values()]


def build_saya():
    M = {}

    def mesh(key, hexcol):
        if key not in M:
            M[key] = Mesh(f"Saya_{key}_{hexcol}", hexcol, "Saya")
        return M[key]

    pad, thick = 0.035, T_BODY + 0.08
    s0, s1, cap = -0.02, L + 0.14, 0.16

    def lines(lo, hi, k=10):
        ss = [lo + (hi - lo) * i / k for i in range(k + 1)]
        left = [(dx(s) - W0 / 2 - pad, BLADE0 + s) for s in ss]
        right = [(dx(s) - W0 / 2 + width(s) + pad, BLADE0 + s) for s in ss]
        return left, right

    left, right = lines(s0, s1 - cap)
    mesh("Body", BLACK).prism(left + list(reversed(right)), -thick / 2, thick / 2)
    # kojiri: the end cap, a little proud, with the corners clipped
    l2, r2 = lines(s1 - cap, s1, 2)
    end = l2[:-1] + [(l2[-1][0] + 0.04, l2[-1][1]), (r2[-1][0] - 0.04, r2[-1][1])] + list(reversed(r2[:-1]))
    mesh("Kojiri", DARK).prism(end, -thick / 2 - 0.01, thick / 2 + 0.01)
    sw = W0 + 2 * pad
    mesh("Koiguchi", DARK).box((dx(0), 0, BLADE0 + 0.03), (sw + 0.03, thick + 0.03, 0.1), bevel=0.015)
    bands = mesh("Bands", NAVY)
    for s in (0.26, 0.44):
        bands.box((dx(s), 0, BLADE0 + s), (sw + 0.025, thick + 0.025, 0.07), bevel=0.01)
    mesh("Kurikata", DARK).box((dx(0.62) + 0.04, thick / 2 + 0.03, BLADE0 + 0.62), (0.1, 0.06, 0.12), bevel=0.015)
    return [m.finish(parts, PLACE) for m in M.values()]


katana = build_katana()
saya = build_saya()
made = katana + saya
UPRIGHT = PLACE.inverted()


# ---------------- Preview: a 5-stud block figure, floor, lights, cameras ----------------
def pv_box(name, c, size, hexcol):
    b = Mesh(name, hexcol, "Preview")
    b.box(c, size)
    return b.finish(preview)


FIG = [pv_box("pv_legs", (0, 0, 1.0), (2.0, 1.0, 2.0), "A7B0BA"),
       pv_box("pv_torso", (0, 0, 3.0), (2.0, 1.0, 2.0), "A7B0BA"),
       pv_box("pv_head", (0, 0, 4.55), (1.1, 1.1, 1.1), "A7B0BA")]
for sx in (-1, 1):
    FIG.append(pv_box("pv_arm", (sx * 1.5, 0, 3.1), (1.0, 1.0, 1.8), "8E98A3"))
    FIG.append(pv_box("pv_hand", (sx * 1.5, 0, 2.07), (1.0, 0.32, 1.0), "8E98A3"))
FLOOR = pv_box("pv_floor", (0, 0, -0.25), (40, 40, 0.5), "7C858C")

for nm, energy, angles in (("pv_sun", 3.0, (50, 8, -35)), ("pv_fill", 1.1, (62, 0, 150))):
    lamp = bpy.data.objects.new(nm, bpy.data.lights.new(nm, "SUN"))
    lamp.data.energy = energy
    lamp.rotation_euler = [math.radians(v) for v in angles]
    preview.objects.link(lamp)


def camera(name, loc, target, lens):
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    preview.objects.link(cam)
    return cam


def pose(mode):
    """solo = katana upright at the origin, saya beside it; figure = both beside the 5-stud figure, to scale."""
    base = Matrix.Translation((2.9, 0, 0)) if mode == "figure" else Matrix()
    RIG["Katana"].matrix_world = base @ UPRIGHT
    RIG["Saya"].matrix_world = base @ Matrix.Translation((0.9, 0, 0)) @ UPRIGHT
    for o in FIG:
        o.hide_render = mode != "figure"


VIEWS = {
    "front": (camera("pv_cam_front", (0.45, -11, 2.4), (0.45, 0, 2.4), 35), "solo"),
    "34": (camera("pv_cam_34", (4.2, -6.4, 3.6), (0.45, 0, 2.3), 35), "solo"),
    "side": (camera("pv_cam_side", (9.5, 0.4, 2.4), (0.45, 0, 2.4), 35), "solo"),
    "hilt": (camera("pv_cam_hilt", (1.4, -2.0, 1.75), (0.1, 0, 1.0), 45), "solo"),
    "tip": (camera("pv_cam_tip", (1.3, -1.9, 4.6), (0.0, 0, 4.15), 45), "solo"),
    "figure": (camera("pv_cam_figure", (-5.5, -18, 5.0), (1.6, 0, 4.0), 35), "figure"),
}

scene = bpy.context.scene
scene.view_settings.view_transform = "Standard"
world = scene.world or bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.42, 0.5, 0.58, 1)
    bg.inputs[1].default_value = 0.9
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x, scene.render.resolution_y = 960, 540
scene.render.image_settings.file_format = "PNG"
os.makedirs(HERE + r"\renders", exist_ok=True)
os.makedirs(HERE + r"\export", exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=HERE + r"\katana.blend")
for key, (cam, mode) in VIEWS.items():
    scene.camera = cam
    pose(mode)
    scene.render.filepath = HERE + "\\renders\\" + ROUND + "-" + key + ".png"
    bpy.ops.render.render(write_still=True)


def rb(v):
    return [round(-v.x, 3) + 0.0, round(v.z, 3), round(v.y, 3)]


layout = {"note": "Roblox axes, studs. 'offset' is each piece's bounding-box centre measured from the centre of the right "
                  "hand ('part'), built for a scale-1 block R15 hand; the hand's own orientation, no rotation. The blade "
                  "runs forward (-Z) out of the fist, grip point " + str(GRIP_AT) + " studs up from the kashira, edge "
                  "towards -X. Saya pieces share the katana's frame (same transform = sheathed). Scale with the character.",
          "pieces": {}}
for ob in made:
    corners = [Vector(cn) for cn in ob.bound_box]
    lo = Vector([min(cn[i] for cn in corners) for i in range(3)])
    hi = Vector([max(cn[i] for cn in corners) for i in range(3)])
    size = hi - lo
    layout["pieces"][ob.name] = {"part": "RightHand", "offset": rb((lo + hi) / 2),
                                 "size": [round(size.x, 3), round(size.z, 3), round(size.y, 3)], "tris": ob["tris"]}
if EXPORT:
    for nm, obs in (("Katana", katana), ("Saya", saya)):
        RIG[nm].matrix_world = Matrix()
        bpy.context.view_layer.update()
        bpy.ops.object.select_all(action="DESELECT")
        for ob in obs:
            ob.select_set(True)
        bpy.context.view_layer.objects.active = obs[0]
        bpy.ops.export_scene.fbx(filepath=HERE + "\\export\\" + nm + ".fbx", use_selection=True,
                                 apply_scale_options="FBX_SCALE_UNITS", axis_forward="Z", axis_up="Y",
                                 object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False,
                                 bake_anim=False, path_mode="COPY", embed_textures=True)
    with open(HERE + r"\export\Katana-layout.json", "w", encoding="utf-8") as f:
        json.dump(layout, f, indent=1)
pose("figure")
scene.camera = VIEWS["figure"][0]
bpy.ops.wm.save_mainfile()


def span(obs):
    pts = [ob.matrix_world @ Vector(cn) for ob in obs for cn in ob.bound_box]
    return [round(max(p[i] for p in pts) - min(p[i] for p in pts), 3) for i in range(3)]


pose("solo")
bpy.context.view_layer.update()
result = {"tris": {ob.name: ob["tris"] for ob in made}, "total": sum(ob["tris"] for ob in made),
          "meshes": len(made), "smooth_faces": sum(p.use_smooth for ob in made for p in ob.data.polygons),
          "katana_size_upright": span(katana), "saya_size_upright": span(saya)}
pose("figure")
