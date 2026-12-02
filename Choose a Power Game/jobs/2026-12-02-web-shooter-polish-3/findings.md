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
- F8 SETTLED: Strand cocoon (cocoon-test.lua, methods step 4): 9 heights x 2 rings tilted +-0.32 rad about Z x 14 Block segments 0.07 thick, Neon RGB 235,240,245, Transparency 0.15, WeldConstraint to HumanoidRootPart, one Folder in Debris. First try sat off-centre and narrow: the per-ring yaw turned the wide axis front/back, and rx = 0.8 x half-width (1.58) was inside the arms (arm edge ~2.0). Fix: no yaw (each ring's start angle t0 = i*0.7+side varies instead), rx = size.X/2 + 0.25 (2.22). Front capture after the fix: centred, covers head-to-feet and both arms, reads as a woven web cocoon. Strand centres span x +-1.52 before widening. Edit only; not yet in WebClient. Source: execute_luau + screen_capture 2026-12-02 17:32 (session 16149146)
