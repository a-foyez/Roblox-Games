# Hand-off: web-shooter polish 4 (gadget redesign, then user retest)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-3/ (and -polish-2/, -polish/).

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Item 2 (arm aim) fixed and checked in play (F7). Item 1 (cocoon): strand cocoon now in WebClient, compiles (F9), not seen in play. Item 3 (gadget): redesign not started. Place saved v194.

## Route so far
1. Old jobs patched all three (F1, F2, F3), place v190; the user rejected all three (F4).
2. Only a Transform write in PreSimulation moves the arm in play (F5, D2); WebClient poses moved there, dot 0.29 -> 0.91 (F7). Saved v191.
3. Strand cocoon designed and approved by Edit capture (F8), then pasted into WebClient replacing the shell cocoon (F9). Saved v194.

## Next action
Redesign the WebShooter gadget (ReplicatedStorage.WebAssets.WebShooter template and AbilityRegistry WebShooter.OnApply cuff fit; inspect both first), keeping plates/nozzle <= 0.05 thick and the cuff ~1.05x the forearm (F3). Check with a capture (methods step 1 rig, plus screen_capture of the forearm). Save the place. Then ask the user to retest X tap, X hold, Z hold (the arm should point at the target), the cocoon (get wrapped) and the gadget, and report what they see. Tell them why the arm uses Transform in PreSimulation, not the spec's C0 in RenderStepped (D2), and why the cocoon is strands, not the spec's body shells (F4: they rejected that look).

## Read first
- jobs/2026-12-02-web-shooter-polish-4/findings.md (F3, F4, F9)
- jobs/2026-12-02-web-shooter-polish-4/methods.md (step 1)

## Leads to re-check
None

## Results to reuse
- StarterPlayerScripts.WebClient (joint, pointAt aim math, PreSimulation pose loop, strand cocoon()).
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply (cuff fit), ReplicatedStorage.WebAssets.WebShooter template.
- jobs/2026-12-02-web-shooter-polish-4/cocoon-test.lua (Edit test rig for the cocoon, methods step 4).

## Waiting on me
None. The user is waiting on the fixes.

## Don't redo
F5 measurement and the F7 arm fix (settled). The joint() Motor6D/AnimationConstraint fix. The cocoon (F8 tuning, F9 paste). The gadget thickness/cuff fit (F3), unless the redesign replaces it.

## Gotchas
- The spec's cocoon (body shells + texture) was built and rejected (F4); don't rebuild it.
- The stay-in-project hook blocks Bash commands containing `../` or a backslash line continuation; use project-root paths and one command per line. Python is not installed.
- Edit-mode joint checks lie (F5); check poses in play (methods step 3).
- Folder has no GetBoundingBox; execute_luau returns only the first value, so return one string.
- script_read needs end_line_one_indexed_inclusive with a line range. The Studio MCP can briefly report "no instances connected" or time out; list_roblox_studios then retry.

## Studio/Blender state
- Place saved in Studio: yes, v194, 2026-12-02 17:37. No change since.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes

## Queue
None

## Chain so far
- Started by session 887f2997-33da-482c-b6a0-3c6a2a57c3d1 at 2026-12-02 17:38 (carried over from jobs/2026-12-02-web-shooter-polish-3/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 17:39 by session 887f2997-33da-482c-b6a0-3c6a2a57c3d1
- Resumed by session ef238f24-9074-4c68-91b3-43ab40825b47 at 2026-12-02 17:45
