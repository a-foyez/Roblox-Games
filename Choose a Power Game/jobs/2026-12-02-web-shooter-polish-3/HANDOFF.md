# Hand-off: web-shooter polish 3 (web cocoon, gadget redesign, arm aim retest)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-2/ (and -polish/).

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Item 2 (arm aim) fixed and checked in play (F7), place v191, waiting for the user's retest. Item 1 (cocoon): strand design fixed and approved by capture in Edit (F8), not yet pasted into WebClient. Item 3 (gadget): not started.

## Route so far
1. Old jobs patched all three (F1, F2, F3), place v190; the user rejected all three (F4).
2. Only a Transform write in PreSimulation moves the arm in play (F5, D2); WebClient poses moved there, dot 0.29 -> 0.91 (F7). Saved v191.
3. Strand cocoon draft fixed: no per-ring yaw, rx = half-width + 0.25; capture centred and covers the arms (F8).

## Next action
Replace cocoon() in StarterPlayerScripts.WebClient (around lines 606-642; script_read it first, keep the call at line ~691 and the WebFxLocal folder) with cocoon() and strand() from jobs/2026-12-02-web-shooter-polish-3/cocoon-test.lua (lines 12-58), Debris after `time`. Check it compiles (execute_luau require-free check or script_read). Then redesign the WebShooter gadget (ReplicatedStorage.WebAssets.WebShooter and AbilityRegistry WebShooter.OnApply), with a capture (methods step 1 rig). Save the place. Then ask the user to retest X tap, X hold, Z hold (the arm should point at the target), the cocoon and the gadget, and report what they see. Tell them why the arm uses Transform in PreSimulation, not the spec's C0 in RenderStepped (D2), and why the cocoon is strands, not the spec's body shells (F4: they rejected that look).

## Read first
- jobs/2026-12-02-web-shooter-polish-3/findings.md (F3, F4, F8)
- jobs/2026-12-02-web-shooter-polish-3/cocoon-test.lua

## Leads to re-check
None

## Results to reuse
- jobs/2026-12-02-web-shooter-polish-3/cocoon-test.lua (fixed strand cocoon and test rig).
- StarterPlayerScripts.WebClient (joint, pointAt aim math, PreSimulation pose loop, cocoon()).
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply (cuff fit), ReplicatedStorage.WebAssets.WebShooter template.

## Waiting on me
None. The user is waiting on the fixes.

## Don't redo
F5 measurement and the F7 arm fix (settled). The joint() Motor6D/AnimationConstraint fix. The F8 cocoon tuning (settled by capture). The gadget thickness/cuff fit (F3), unless the redesign replaces it.

## Gotchas
- The spec's cocoon (body shells + texture) was built and rejected (F4); don't rebuild it.
- 634287515 (from the spec) is a 3D model, not an image.
- The stay-in-project hook blocks Bash commands containing `../`; use paths from the project root. Python is not installed; edit files with the Edit tool.
- Edit-mode joint checks lie (F5); check poses in play (methods step 3).
- Folder has no GetBoundingBox; execute_luau returns only the first value, so return one string.
- script_read needs end_line_one_indexed_inclusive with a line range. The Studio MCP can briefly report "no instances connected" or time out; list_roblox_studios then retry.

## Studio/Blender state
- Place saved in Studio: yes, v191, 2026-12-02 17:11. No place change since (test rigs deleted).
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes; the cocoon draft is only in this folder

## Queue
None

## Chain so far
- Started by session 505d04b0-99c7-4e13-8dae-766d8b4100f6 at 2026-12-02 17:30 (carried over from jobs/2026-12-02-web-shooter-polish-2/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 17:32 by session 505d04b0-99c7-4e13-8dae-766d8b4100f6
- Resumed by session 16149146-5689-4eca-951a-b6c03c76698c at 2026-12-02 17:33
- Hand-off #2 saved 2026-12-02 17:34 by session 16149146-5689-4eca-951a-b6c03c76698c
