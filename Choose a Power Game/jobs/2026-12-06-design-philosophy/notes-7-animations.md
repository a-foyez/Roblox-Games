# Notes 7: animations (reference/animations)

Read in full: `build_moves.py`, `pack_moves.js`. Skimmed `baked.luau`.
Previews listed, not viewed (checkpoint): `preview/missile/1-7*.png` + `missile-clips-sheet.jpg`
(launch crouch, rocket, hover, dive, dive tipped, land, rising); `preview/wolf/k2001..k2700.png`, `sheet1.png`, `wolf.mp4`.

## Recipe: a new move clip

1. **Rig.** No armature. A blocky R15 of box objects, one per Roblox joint (Root, Waist, Neck, L/R Shoulder,
   Elbow, Wrist, Hip, Knee, Ankle). Each object's origin = its joint, rest rotation world-aligned, so the
   object's quaternion IS `Motor6D.Transform`. 1 Blender unit = 1 stud; faces Blender +Y; Root at (0,0,2.2).
   Axis map Roblox (x,y,z) -> Blender (x,-z,y). Held props are preview-only proxy boxes parented to RightWrist /
   LeftElbow, shown (scale 1) only over their clips.
2. **Write angles in Roblox axes**, degrees, `CFrame.Angles(rx,ry,rz)` order (Rx@Ry@Rz). `pose(frame, {joint: (rx,ry,rz)}, root_pos=(x,y,z), mask=...)`
   keys every joint in `mask`; any joint left out goes to rest (0,0,0). `root_pos` = Root offset in studs
   (negative y = hips sink in a crouch; e.g. -0.3 light, -0.6..-1.0 deep crouch/landing).
3. **Pick a mask.** `UPPER` (Waist, Neck, arms) for attacks that must not stop the legs (punches, throws,
   swings while walking); `JOINTS` (whole body incl. Root) for leaps, dives, stances. Unowned joints keep
   whatever else plays (layering).
4. **Key poses** (a clip function `name(s)`, s = first frame): `pose(s)` rest -> wind-up/anticipation ->
   strike (often a slight overshoot key) -> hold (same/near pose 3-6 frames later) -> recover pose -> `pose(s+N)` rest.
   Reusable pose dicts in CAPS (GUARD, AXE_HOLD...); `dict(P, Joint=(...))` for variations; `mirrored()` for
   the other hand (swaps Left/Right, negates ry, rz). Keep the head on target: Neck = (-0.5..-0.6 * Waist.x, -Waist.y, 0).
5. **Timing (60 fps).** Quick punch 18 f (0.3 s): wind-up +2, strike +5, hold to +8, guard +12, rest +18.
   Heavier hits 24-33 f, strike at +6..+12 (0.1-0.2 s); throws release at +18..+20 (0.3-0.33 s); big powers
   30-96 f, strike +14..+54. Loops: 24-48 f (strides) or 120 f (2 s breathing idle, mid key at +60).
6. **Easing.** `fix_quats()` makes quaternions take the short way and sets all handles AUTO_CLAMPED.
   Snap comes from spacing (few frames to the strike, long recovery). Spins: smoothstep or a key per frame.
7. **Mark the strike frame** - it is NOT in the data. It lives as a comment on the CLIPS entry
   ("lands at +6 (0.10 s)", "lets go at +18") and the game/server uses that time (`Release`, `Slam`,
   landing). Hold frames likewise: "held at +8 (MoveFx HOLD)" - MoveFx freezes the clip there while a
   phase lasts; HOLD_LONG for holds longer than HOLD_MAX.
8. **Register** in `CLIPS` (one-shots) or `LOOPS`: `"Name": (first_frame, length_frames, mask)` in an
   unused range (1000+; demos are 1..600). Call it in `animate()`'s clean-copies block after a rest key
   at start-10 (off-rest ends: also key the end pose at start-3 / end+2) so neighbours don't bend its curves.
9. **Bake**: in Blender `exec(open(build_moves.py).read()); build(); bake(path)`. Samples frames start..start+length
   inclusive (length+1 rows), converts back to Roblox axes, writes `baked.luau`: per clip `Length` (s),
   `Loop`, `Joints`, `Frames[f] = {{x,y,z,w}...}`, `RootPos` (only if Root owned). Returns `{Fps=60, Clips}`.
10. **Pack**: `node pack_moves.js` -> `moves/MoveAnims.luau` (~1/3 size): drops w (sign-normalised so w>=0,
    rebuilt as sqrt(1-x2-y2-z2)), rounds to 3 dp. Also packs Props (Turret, Tesla: quat xyz + offset xyz per
    joint) and GuardianAnims (30 fps, client lerps). Paste into ReplicatedStorage.MoveAnims;
    `sum_moves.js` / `sum_text.js` checksum it against the Studio copy.
11. **Play**: client MoveFx writes each owned joint's `Motor6D.Transform` from the frame (lerp), adds RootPos
    to Root; blends in/out; loops via `MoveFx.loop`. Game physics (step, hop, dive direction, facing) is
    applied by code, never in the clip; `travel()` fakes it only in preview renders (PNG stills / 30 fps mp4)
    that the owner approves before baking.

## New beyond the known list

- Clips own a joint mask; upper-body clips layer over walking/jumping legs.
- Strike/release/hold frames are comments + game constants, mirrored in code (keep them in sync).
- Clip chains: the next clip starts on the previous clip's last/held pose (windup ends on spin frame 1;
  InfernoPunch starts on InfernoStance); exception to "start at rest". Victim clips (Caught, Carried,
  Pinned, Clutch) pair with attacker clips frame-for-frame.
- Victim/hit reactions use an overshoot key 2 frames before the held pose (+4 overshoot, +6 hold).
- Held-weapon arm angles are solved numerically in Blender for a goal direction (e.g. `aim_wrist`), then
  hard-coded; re-solve if Waist/Root change. Feet kept flat: hip + knee + ankle = 0 and root drop computed.
- Docstring per clip: owner's ask + date, then a +N timeline.
- Root may rotate in a clip (turn, flip, lie down); its translation is cosmetic only.
