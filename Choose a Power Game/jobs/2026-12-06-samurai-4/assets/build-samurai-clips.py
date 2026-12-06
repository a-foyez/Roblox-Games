# Builds the 7 Samurai clips on the block preview rig (reference/animations/build_moves.py), renders a contact
# sheet and bakes them in the live MoveAnims format (x,y,z only, flat rows, '.481' numbers).
# Run in Blender (it replaces the open scene, so the open file must be saved first):
#   p = r"<this file>"; g = {"__name__": "__main__"}; exec(compile(open(p, encoding="utf-8").read(), p, "exec"), g); result = g["result"]
# Design: jobs/2026-12-06-samurai-4/methods.md item 11. All goals below are in ROBLOX axes (X right, Y up, -Z forward).
import json
import math
import os

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = r"C:\Users\Abdul\OneDrive\Documents\RobloxProjects\Choose a Power Game\jobs\2026-12-06-samurai-4\assets"
MOVES = os.path.join(HERE, "..", "..", "..", "reference", "animations", "build_moves.py")
ns = {"__name__": "build_moves"}
exec(compile(open(MOVES, encoding="utf-8").read(), MOVES, "exec"), ns)
box, pose, fix_quats = ns["box"], ns["pose"], ns["fix_quats"]
PARTS, JOINTS, UPPER, HIP, FPS = ns["PARTS"], ns["JOINTS"], ns["UPPER"], ns["HIP"], ns["FPS"]

# ---------- rig ----------
STEEL, EDGE, NAVY, BRONZE, BLACK = (0.75, 0.78, 0.82, 1), (0.95, 0.97, 1, 1), (0.1, 0.14, 0.35, 1), (0.45, 0.32, 0.15, 1), (0.06, 0.06, 0.07, 1)
G = (1.5, 0, 2.05)  # right hand centre (Blender coords) = katana grip; blade = Blender +Y, edge = Blender -Z


def make_rig():
    scene = bpy.context.scene
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for action in list(bpy.data.actions):
        bpy.data.actions.remove(action)
    scene.render.fps = FPS
    mover = bpy.data.objects.new("PreviewMotion", None)
    scene.collection.objects.link(mover)
    objs = {}
    for name, parent, joint, centre, size, colour in PARTS:
        objs[name] = box(name, centre, size, joint, colour, objs[parent] if parent else mover)
    objs["Root"].location = HIP
    for sx in (-1, 1):
        box("Eye", (0.25 * sx, 0.61, 4.7), (0.2, 0.05, 0.3), (0, 0, 4.0), (0.05, 0.05, 0.05, 1), objs["Neck"]).rotation_mode = "XYZ"
    box("Ground", (0, 2, -0.05), (10, 12, 0.1), (0, 0, 0), (0.55, 0.55, 0.6, 1), None)
    kat = box("KatanaProxy", (1.5, -0.31, 2.05), (0.18, 1.1, 0.24), G, NAVY, objs["RightWrist"])
    box("KatanaBlade", (1.5, 1.88, 2.06), (0.07, 3.28, 0.18), G, STEEL, kat)
    box("KatanaEdge", (1.5, 1.88, 1.96), (0.08, 3.28, 0.03), G, EDGE, kat)
    box("KatanaTsuba", (1.5, 0.24, 2.05), (0.45, 0.06, 0.5), G, BRONZE, kat)
    saya = box("SayaProxy", (1.5, 1.95, 2.05), (0.15, 3.45, 0.26), G, BLACK, objs["RightWrist"])
    return objs, kat, saya


# ---------- solver (Roblox axes, absolute rest coords) ----------
def rot(a):
    return Matrix.Rotation(math.radians(a[0]), 4, "X") @ Matrix.Rotation(math.radians(a[1]), 4, "Y") @ Matrix.Rotation(math.radians(a[2]), 4, "Z")


def about(p, a):
    p = Vector(p)
    return Matrix.Translation(p) @ rot(a) @ Matrix.Translation(-p)


ROOT_J, WAIST_J = (0, 2.2, 0), (0, 2.4, 0)


def torso(k):  # torso frame -> world
    return Matrix.Translation(Vector(k.get("root_pos", (0, 0, 0)))) @ about(ROOT_J, k.get("root", (0, 0, 0))) @ about(WAIST_J, k["waist"])


def arm(sx, a):
    M = about((1.5 * sx, 3.75, 0), a[0:3]) @ about((1.5 * sx, 3.0, 0), (a[3], 0, 0)) @ about((1.5 * sx, 2.2, 0), a[4:7])
    m3 = M.to_3x3()
    return M @ Vector((1.5 * sx, 2.05, 0)), m3 @ Vector((0, 0, -1)), m3 @ Vector((0, -1, 0))


LIMS = [(-180, 180)] * 3 + [(0, 150)] + [(-90, 90)] * 3
LAM = 2e-6
GRIP_GAP = 0.45  # studs between the hand centres on the tsuka
RSEEDS = [(60, 0, 0, 60, 0, 0, 0), (100, 0, 20, 30, 0, 0, 0), (40, 0, -30, 100, 0, 0, 0)]
LSEEDS = [(a[0], -a[1], -a[2], a[3], a[4], -a[5], -a[6]) for a in RSEEDS]


def descend(cost, a):
    a = list(a)
    c, step = cost(a), 40.0
    while step >= 0.25:
        moved = True
        while moved:
            moved = False
            for i in range(7):
                for d in (step, -step):
                    v = min(LIMS[i][1], max(LIMS[i][0], a[i] + d))
                    if v == a[i]:
                        continue
                    b = a[:]
                    b[i] = v
                    cb = cost(b)
                    if cb < c - 1e-9:
                        a, c, moved = b, cb, True
                        break
        step /= 2
    return a, c


def solve(sx, prev, seeds, term):
    def cost(a):
        return term(*arm(sx, a)) + LAM * sum((x - y) ** 2 for x, y in zip(a, prev))
    return min((descend(cost, s) for s in [prev] + seeds), key=lambda r: r[1])[0]


def orth(e, b):
    if e is None:
        return None
    e = e - e.dot(b) * b
    return e.normalized() if e.length > 1e-4 else None


# ---------- keys -> joint angles ----------
state = {"R": list(RSEEDS[0]), "L": list(LSEEDS[0]), "grip0": None, "blade0": None, "good": []}
report = []


def solve_key(clip, k):
    T = torso(k)
    Ti, R3i = T.inverted(), T.to_3x3().inverted()
    hand = k["hand"]
    if hand[0] == "saya":  # slide d studs out of the saya along the f0 katana
        goal = Ti @ (state["grip0"] - hand[1] * state["blade0"])
    else:
        goal = Vector(hand[1]) if hand[0] == "t" else Ti @ Vector(hand[1])
    gb = (R3i @ Vector(k["blade"])).normalized()
    ge = orth(R3i @ Vector(k["edge"]), gb) if k.get("edge") else None
    def rcost(h, b, e):
        return 4 * (h - goal).length_squared + 2 * (1 - b.dot(gb)) + (1 - e.dot(ge) if ge else 0)
    ra = solve(1, state["R"], RSEEDS + [s[0] for s in state["good"]], rcost)
    h, b, e = arm(1, ra)
    if k.get("sheathed"):
        state["grip0"], state["blade0"] = T @ h, (T.to_3x3() @ b).normalized()
    left = k.get("left", "grip")
    la, lerr = [0] * 7, 0.0
    if left == "grip":  # alternate: the right grip gives a little so the left hand can reach it
        la = state["L"]
        for i in range(4):
            lg, bb = h - GRIP_GAP * b, b
            la = solve(-1, la, LSEEDS + [s[1] for s in state["good"]], lambda lh, lb, le: (lh - lg).length_squared + 0.3 * (1 - lb.dot(bb)))
            if i == 3 or (arm(-1, la)[0] - lg).length < 0.08:
                break
            lh0 = arm(-1, la)[0]
            ra = solve(1, ra, RSEEDS, lambda h, b, e: rcost(h, b, e) + 3 * (h - GRIP_GAP * b - lh0).length_squared)
            h, b, e = arm(1, ra)
    elif left == "saya":  # hold the saya just below its mouth
        lg = Ti @ (state["grip0"] + 0.6 * state["blade0"])
        la = solve(-1, state["L"], LSEEDS, lambda lh, lb, le: (lh - lg).length_squared)
    if left:
        lerr = (arm(-1, la)[0] - lg).length
    if left == "grip" and lerr < 0.1:  # good two-hand solutions become seeds for later keys
        state["good"] = (state["good"] + [(ra, la)])[-8:]
    state["R"], state["L"] = ra, la
    report.append({"clip": clip, "f": k["f"], "hand": round((h - goal).length, 3), "blade_deg": round(math.degrees(math.acos(max(-1, min(1, b.dot(gb))))), 1),
                   "left": round(lerr, 3)})
    w = k["waist"]
    joints = {"Waist": w, "Neck": (-0.6 * w[0], -w[1], -w[2]), "Root": k.get("root", (0, 0, 0)),
              "RightShoulder": ra[0:3], "RightElbow": (ra[3], 0, 0), "RightWrist": ra[4:7],
              "LeftShoulder": la[0:3], "LeftElbow": (la[3], 0, 0), "LeftWrist": la[4:7]}
    legs = k.get("legs", {})
    joints.update(legs)
    for side in ("Right", "Left"):  # feet flat
        if side + "Hip" in legs and side + "Ankle" not in legs:
            joints[side + "Ankle"] = (-(legs[side + "Hip"][0] + legs.get(side + "Knee", (0, 0, 0))[0]), 0, 0)
    return joints


def mirror(keys):
    out = []
    for k in keys:
        m = dict(k)
        m["waist"] = (k["waist"][0], -k["waist"][1], -k["waist"][2])
        m["hand"] = (k["hand"][0], (-k["hand"][1][0], k["hand"][1][1], k["hand"][1][2]))
        m["blade"] = (-k["blade"][0], k["blade"][1], k["blade"][2])
        if k.get("edge"):
            m["edge"] = (-k["edge"][0], k["edge"][1], k["edge"][2])
        out.append(m)
    return out


# ---------- the clips (frames relative to the clip start) ----------
UP = (0, 1, 0)
GUARD = dict(waist=(-12, 0, 0), hand=("t", (0, 3.4, -0.75)), blade=(-0.2, 0.7, -0.7), edge=(0, -1, 0))
KG_LEGS = {"LeftHip": (25, 0, 0), "LeftKnee": (-30, 0, 0), "RightHip": (-15, 0, 0), "RightKnee": (-15, 0, 0)}
KG = dict(waist=(0, -35, 0), hand=("t", (0.1, 4.25, -0.55)), blade=(0, -0.15, -1), edge=UP, legs=KG_LEGS, root_pos=(0, -0.25, 0))


def K(f, base=None, **kw):
    k = dict(base or {})
    k.update(kw)
    k["f"] = f
    return k


SLASH = [
    K(0, GUARD),
    K(7, waist=(0, -30, 0), hand=("t", (0.1, 4.0, -0.5)), blade=(0.2, 0.9, 0.3), edge=(-0.5, 0, -0.8)),
    K(11, waist=(-5, 0, 0), hand=("t", (0, 3.6, -0.8)), blade=(-0.6, -0.1, -0.8), edge=(-0.8, 0, 0.6)),
    K(15, waist=(-8, 40, 0), hand=("t", (0, 3.5, -0.7)), blade=(-0.8, -0.5, -0.3), edge=(0.4, 0, 0.8)),
    K(32, GUARD),
]
SLASH_LR = mirror(SLASH)  # the mirror's contact key is out of the right arm's reach; probe-tuned replacement
SLASH_LR[2] = K(11, waist=(-5, 10, 0), hand=("t", (0.2, 3.6, -0.8)), blade=(0.7, 0, -0.7), edge=(0.8, 0, 0.6))
CLIPS = {  # name: (start, length, bake mask, loop, keys)
    "SamuraiDraw": (5001, 42, UPPER, False, [
        K(0, waist=(-10, 45, 0), hand=("w", (-0.5, 2.8, -0.95)), blade=(-0.45, -0.3, 0.85), edge=UP, sheathed=True, left="saya"),
        K(10, waist=(-10, 25, 0), hand=("saya", 1.1), blade=(-0.45, -0.3, 0.85), edge=UP, left="saya"),
        K(16, waist=(-5, 0, 0), hand=("w", (0.6, 3.4, -1.3)), blade=(0.75, 0.15, -0.65), edge=UP, left="saya"),
        K(26, waist=(0, -20, 0), hand=("t", (0.2, 4.4, -0.5)), blade=(0.2, 1, 0.15), edge=(0, 0, -1), left="saya"),
        K(36, KG, waist=(-3, -38, 0), legs={}, root_pos=(0, 0, 0)),
        K(42, KG, legs={}, root_pos=(0, 0, 0)),
    ]),
    "SamuraiIdle": (5201, 120, JOINTS, True, [K(0, KG), K(60, KG, waist=(2, -35, 0)), K(120, KG)]),
    "SamuraiRun": (5401, 40, UPPER, True, [
        K(0, GUARD), K(10, GUARD, waist=(-15, 0, 0), hand=("t", (0, 3.3, -0.75))), K(20, GUARD),
        K(30, GUARD, waist=(-15, 0, 0), hand=("t", (0, 3.3, -0.75))), K(40, GUARD)]),
    "SamuraiSlashRL": (5601, 32, UPPER, False, SLASH),
    "SamuraiSlashLR": (5801, 32, UPPER, False, SLASH_LR),
    "SamuraiOverhead": (6001, 33, UPPER, False, [
        K(0, GUARD),
        K(6, waist=(8, 0, 0), hand=("t", (0, 4.5, -0.3)), blade=(0, 0.5, 0.85), edge=(0, 0, 1)),
        K(12, waist=(-15, 0, 0), hand=("t", (0, 3.6, -0.8)), blade=(0, -0.1, -1), edge=(0, -1, 0)),
        K(16, waist=(-20, 0, 0), hand=("t", (0, 3.25, -0.75)), blade=(0, -0.7, -0.7), edge=(0, -0.7, 0.7)),
        K(33, GUARD),
    ]),
    "SamuraiLunge": (6201, 42, JOINTS, False, [
        K(0, GUARD),
        K(9, waist=(-5, -25, 0), hand=("t", (0.05, 3.45, -0.45)), blade=(0, 0, -1), edge=(0, -1, 0), root_pos=(0, -0.4, 0),
          legs={"RightHip": (20, 0, 0), "RightKnee": (-30, 0, 0), "LeftHip": (-10, 0, 0), "LeftKnee": (-30, 0, 0)}),
        K(16, waist=(-20, -10, 0), hand=("t", (0.3, 3.6, -0.9)), blade=(0, 0, -1), edge=(0, -1, 0), root_pos=(0, -0.9, -0.4),
          legs={"RightHip": (60, 0, 0), "RightKnee": (-60, 0, 0), "LeftHip": (-35, 0, 0), "LeftKnee": (-10, 0, 0)}),
        K(28, waist=(-18, -10, 0), hand=("t", (0.3, 3.6, -0.85)), blade=(0, -0.03, -1), edge=(0, -1, 0), root_pos=(0, -0.85, -0.4),
          legs={"RightHip": (58, 0, 0), "RightKnee": (-58, 0, 0), "LeftHip": (-33, 0, 0), "LeftKnee": (-10, 0, 0)}),
        K(42, GUARD),
    ]),
}
SHOTS = {"SamuraiDraw": (0, 10, 26, 42), "SamuraiIdle": (0, 30, 60, 90), "SamuraiRun": (0, 10, 20, 30), "SamuraiSlashRL": (0, 7, 11, 15),
         "SamuraiSlashLR": (0, 7, 11, 15), "SamuraiOverhead": (0, 6, 12, 16), "SamuraiLunge": (0, 9, 16, 42)}
PRIORITY = {"SamuraiDraw": 3, "SamuraiSlashRL": 3, "SamuraiSlashLR": 3, "SamuraiOverhead": 3, "SamuraiLunge": 2}

# Roblox (x, y, z) = Blender (x, z, -y)
B2R = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))


def animate(objs, kat, saya):
    for name, (s, length, mask, loop, keys) in CLIPS.items():  # warm-up pass: fills state["good"] with seeds
        state["R"], state["L"] = list(RSEEDS[0]), list(LSEEDS[0])
        for k in keys:
            solve_key(name, k)
    report.clear()
    for name, (s, length, mask, loop, keys) in CLIPS.items():
        state["R"], state["L"] = list(RSEEDS[0]), list(LSEEDS[0])
        solved = [(k["f"], solve_key(name, k), k.get("root_pos", (0, 0, 0))) for k in keys]
        solved = [(-3, solved[0][1], solved[0][2])] + solved + [(length + 3, solved[-1][1], solved[-1][2])]
        for f, joints, rp in solved:
            pose(s + f, joints, rp, mask=JOINTS)
        if name == "SamuraiDraw":  # the saya: the f0 katana frame, fixed to Root
            bpy.context.scene.frame_set(s)
            world = kat.matrix_world.copy()
            saya.parent = objs["Root"]
            saya.matrix_world = world
            rel = B2R @ (objs["Root"].matrix_world.inverted() @ world) @ B2R.inverted()
            with open(os.path.join(HERE, "samurai-layout.json"), "w") as fh:
                json.dump({"note": "SayaFromRootJoint: the sheathed katana's hand frame (blade -Z, edge -Y) relative to the Root joint, Roblox axes; "
                                   "the katana/saya model frame = this * CFrame.Angles(0,0,rad(90)). Katana weld C0 to RightHand = CFrame.Angles(0,0,rad(90)).",
                           "SayaFromRootJoint": {"pos": [round(v, 4) for v in rel.translation],
                                                 "rot": [[round(v, 4) for v in row[:3]] for row in rel.to_3x3()]}}, fh, indent=1)
    fix_quats()


# ---------- renders ----------
def render(objs):
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.light = "STUDIO"
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x = scene.render.resolution_y = 256
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    scene.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", 10
    cam.location = (6, 9, 4.5)
    cam.rotation_euler = (Vector((0, 0, 2.8)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam
    out = os.path.join(HERE, "renders", "clips")
    os.makedirs(out, exist_ok=True)
    sheet = np.zeros((len(SHOTS) * 256, 4 * 256, 4), np.float32)
    for r, (name, frames) in enumerate(SHOTS.items()):
        for c, f in enumerate(frames):
            scene.frame_set(CLIPS[name][0] + f)
            path = os.path.join(out, "%s-%02d.png" % (name, f))
            scene.render.filepath = path
            bpy.ops.render.render(write_still=True)
            img = bpy.data.images.load(path)
            px = np.empty(256 * 256 * 4, np.float32)
            img.pixels.foreach_get(px)
            y0 = (len(SHOTS) - 1 - r) * 256  # image rows start at the bottom
            sheet[y0:y0 + 256, c * 256:(c + 1) * 256] = px.reshape(256, 256, 4)
            bpy.data.images.remove(img)
    img = bpy.data.images.new("ClipsSheet", 4 * 256, len(SHOTS) * 256)
    img.pixels.foreach_set(sheet.ravel())
    img.filepath_raw = os.path.join(HERE, "renders", "clips-sheet.png")
    img.file_format = "PNG"
    img.save()


# ---------- bake (live MoveAnims format) ----------
def num(v):
    s = "%.3f" % v
    if float(s) == 0:
        return "0"
    s = s.rstrip("0").rstrip(".")
    return s.replace("0.", ".", 1) if s.lstrip("-").startswith("0.") else s


def bake():
    scene = bpy.context.scene
    out = ["\t-- Samurai (built by jobs/2026-12-06-samurai-4/assets/build-samurai-clips.py)"]
    for name, (s, length, mask, loop, _) in CLIPS.items():
        frames, roots = [], []
        for f in range(s, s + length + 1):
            scene.frame_set(f)
            row = []
            for j in mask:
                q = bpy.data.objects[j].matrix_basis.to_quaternion().normalized()
                r = (q.x, q.z, -q.y, q.w)
                if r[3] < 0:
                    r = tuple(-v for v in r)
                row += list(r[:3])
            frames.append(row)
            p = bpy.data.objects["Root"].location - HIP
            roots.append([p.x, p.z, -p.y])
        if loop:  # MoveFx asserts last frame == first: ease the last 10 frames (and root) onto frame 1
            for track in (frames, roots):
                n, k = len(track), min(10, len(track) - 1)
                d = [a - b for a, b in zip(track[0], track[-1])]
                for i in range(n - k, n):
                    w = (i - (n - 1 - k)) / k
                    track[i] = [v + dv * w for v, dv in zip(track[i], d)]
        frames = ["\t\t\t{" + ",".join(num(v) for v in row) + "}," for row in frames]
        roots = [num(v) for t in roots for v in t]
        out.append("\t%s = {" % name)
        out.append("\t\tLength = %.4f," % (length / FPS))
        if loop:
            out.append("\t\tLoop = true,")
        out.append("\t\tJoints = { " + ", ".join('"%s"' % j for j in mask) + " },")
        out.append("\t\tFrames = {")
        out += frames
        out.append("\t\t},")
        if "Root" in mask:
            out.append("\t\tRootPos = {" + ",".join(roots) + "},")
        out.append("\t},")
    with open(os.path.join(HERE, "samurai-clips.luau"), "w", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    with open(os.path.join(HERE, "samurai-priority.json"), "w") as fh:
        json.dump(PRIORITY, fh)


def main():
    objs, kat, saya = make_rig()
    animate(objs, kat, saya)
    render(objs)
    bake()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "samurai-clips.blend"))
    worst = sorted(report, key=lambda r: -max(r["hand"], r["left"]))
    return {"keys": len(report), "bad": [r for r in report if r["hand"] > 0.15 or r["left"] > 0.15 or r["blade_deg"] > 20], "worst5": worst[:5]}


if __name__ == "__main__":
    result = main()
