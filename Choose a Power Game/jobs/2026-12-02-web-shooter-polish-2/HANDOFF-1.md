# Hand-off: web-shooter polish 2 (arm aim fix, web cocoon, gadget redesign)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish/.

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Arm cause found and measured (F5): no edits yet. Place still v190. All three items still fail for the user (F4).

## Route so far
1. Old job patched all three (F1, F2, F3), place v190; the user's playtest rejected all three (F4).
2. Measured in a Client playtest: only a Transform write in PreSimulation moves the arm (F5, D2). Other Transform writers listed (F6).

## Next action
In StarterPlayerScripts.WebClient, move the pose loop (line 222, `RunService.RenderStepped`) to `RunService.PreSimulation`, and make pointAt write the aim into Transform instead of C0: `j.Transform = base[j]:Lerp(CFrame.fromRotationBetweenVectors(-Vector3.yAxis, d.Unit), w)` with MeleeController's written/base tables (F5), computing d in the rest frame `p0.CFrame * c0` (c0 read only, never set). Remove setC0/restC0/restoreArms (no C0 is changed any more). Do the same written/base step in bend(). Check with methods.md step 3 while firing (or by calling the aim on the character), then ask the user to retest X tap, X hold, Z hold. Then redesign the cocoon as strands (not body shells) and the gadget; show captures of each before asking the user.

## Read first
- jobs/2026-12-02-web-shooter-polish-2/findings.md
- StarterPlayerScripts.WebClient lines 126-267 (poses) and 630-666 (cocoon); MeleeController lines 112-146

## Leads to re-check
None

## Results to reuse
- StarterPlayerScripts.WebClient (joint, pointAt aim math, pose loop, cocoon()).
- MeleeController's PreSimulation Transform pattern (written/base tables, lines 112-146).
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply (cuff fit), ReplicatedStorage.WebAssets.WebShooter template.
- Old job folder jobs/2026-12-02-web-shooter-polish/ (history only).

## Waiting on me
None. The user is waiting on the fixes.

## Don't redo
F5 measurement (settled). The joint() Motor6D/AnimationConstraint fix. The gadget thickness/cuff fit (F3), unless the redesign replaces it.

## Gotchas
- 634287515 (from the spec) is a 3D model, not an image.
- The stay-in-project hook blocks Bash commands with `../` or backslash-escaped quotes; use Edit/Write and paths from the project root.
- Edit-mode joint checks lie: Attachment0 turns moved the arm 2.42 studs in Edit but 0.16 in play. Check poses in play (methods step 3).
- Tell the user why the arm uses Transform in PreSimulation instead of the spec's C0 in RenderStepped (D2).

## Studio/Blender state
- Place saved in Studio: yes, v190, 2026-12-02 16:55 (no changes since; the 17:08 playtest changed nothing)
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes

## Queue
None

## Chain so far
- Started by session 1c93983f-dc8f-45c6-b800-ab75660c9e9a at 2026-12-02 17:09
- Hand-off #1 saved 2026-12-02 17:10 by session 1c93983f-dc8f-45c6-b800-ab75660c9e9a
- Resumed by session 2f90ecba-6ac4-4f74-9356-b05114d0bb17 at 2026-12-02 17:09
