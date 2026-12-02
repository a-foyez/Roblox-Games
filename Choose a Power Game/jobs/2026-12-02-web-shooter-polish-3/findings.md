# Findings: web-shooter polish 2

Carried over from jobs/2026-12-02-web-shooter-polish-2/ and -polish/ (same F numbers). Current state only, under 8 KB.

## Facts
- F1 SETTLED: R15 joints in this place are AnimationConstraints (also in play). WebClient.joint() accepts Motor6D and AnimationConstraint; c0Of/setC0 use Motor6D.C0 or Attachment0.CFrame. Source: execute_luau 2026-12-02 16:45-16:55 and 17:08 playtest
- F2 SETTLED (code): WebClient cocoon() (around lines 630-666) clones each torso/limb part, 1.1x, Neon white, Transparency 0.6, Texture rbxassetid://172810494 on 6 faces, WeldConstraint, Debris after WrapTime. The spec's 634287515 is a 3D model, not an image. Source: execute_luau 2026-12-02 16:50
- F3 SETTLED: WebShooter template plates/housing 0.05 thick; AbilityRegistry WebShooter.OnApply fits the cuff to max(arm X,Z) * 1.05. Source: execute_luau 2026-12-02 16:55
- F4 SETTLED: User playtest of v190: (1) cocoon "looks like a weird bright white clothing with random black webs"; (2) arm does not move at all on X tap, X hold, Z hold; (3) gadget "looks sleeker, but the design is still bad". Source: user message 2026-12-02 17:04
- F5 SETTLED: In play (Client), turning RightShoulder 90 deg for 10 frames moved the hand: Attachment0.CFrame 0.16 studs, Transform in RenderStepped 0.02, Transform in PreSimulation 2.05. WebClient's aim (C0 in RenderStepped, lines 180-267) cannot work. Fix: MeleeController's pattern (lines 112-146): in PreSimulation, `if written[j] ~= j.Transform then base[j] = j.Transform end; j.Transform = base[j] * offset; written[j] = j.Transform`. Source: execute_luau Client playtest 2026-12-02 17:08
- F6 SETTLED: Other Transform writers: MeleeController (PreSimulation, only during a swing) and ReplicatedStorage.MoveFx (lines 230-314, writes Transform only while a clip/loop plays, using the same written/base idea). Connection order between scripts is not fixed. Source: script_grep 2026-12-02 17:08

## Decisions
- D1 (old job): aim math = rotation between -Y and the target direction in the shoulder's own frame. Keep it; only where it is written changes (Transform in PreSimulation, not C0).
- D2: Spec item 2 asks for C0 in RenderStepped; F5 shows that cannot move the arm in play. Use Transform in PreSimulation and tell the user why. Why: lessons rule on strict specs (skip the one part that breaks the mechanic). Rejected: C0 via Attachment0 (0.16 studs), RenderStepped Transform (0.02).

## Fix log
- F7 SETTLED: WebClient poses now use blend(m, target, w) in RunService.PreSimulation (written/base tables, like MeleeController); pointAt reads c0 only. No setC0/restC0/restoreArms/RenderStepped pose code left (line 667 RenderStepped is a different effect). Client playtest replica of the aim: arm direction dot with target 0.29 before -> 0.91 after 15 frames; console clean. Not yet checked through the real X/Z key path. Source: execute_luau Client playtest 2026-12-02 17:11. Place v191.
- F8 LEAD: Strand cocoon test (Edit, R15 test rig at y=2000, code in methods step 4): 9 heights x 2 tilted rings (tilt +-0.32 rad about Z, yaw steps) x 14 Block segments 0.07 thick, Neon RGB 235,240,245, Transparency 0.15, WeldConstraint to HumanoidRootPart, one Folder in Debris. Capture: clearly reads as web strands (much better than shells) but the rings sat off to one side of the body and looked narrower than the arms, though the bounding box was centred (size 3.95 x 5.46 x 1.16, offset (0,-0.46,0) from the root) and rx = 1.58. Likely cause (not yet re-tested): the per-ring yaw CFrame.Angles(0, i*0.7+side, 0) turns the ellipse so its wide axis (rx) points front/back; drop the yaw (or rotate only the start angle t0 of each ring) so rx stays across the shoulders. Source: execute_luau + screen_capture 2026-12-02 17:30
