# Hand-off: web-shooter polish 4 (all three items built; user retest next)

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
Closed at hand-off #3, continued in jobs/2026-12-02-web-shooter-polish-5/
All three items built. Arm aim checked in play (F7). Strand cocoon in WebClient, compiles, not seen in play (F9). Gadget redesigned and checked by Edit captures, not seen in play (F10). Place saved v197. Waiting on the user's retest.

## Route so far
1. Old jobs patched all three (F1, F2, F3), place v190; the user rejected all three (F4).
2. Only a Transform write in PreSimulation moves the arm in play (F5, D2); WebClient poses moved there, dot 0.29 -> 0.91 (F7). Saved v191.
3. Strand cocoon designed and approved by Edit capture (F8), pasted into WebClient (F9). Saved v194.
4. Gadget: old cylinder cuff read as a drum; replaced by a square skin-tight band with front nozzle and red plates, OnApply fit rewritten (F10). Saved v197.

## Next action
If the user has not been asked yet in the new chat, ask them to playtest and report: (a) X tap on a dummy/player: does the right arm point at the target, and does the cocoon look like a web wrap? (b) X hold (pull) and Z hold (swing): does the arm point at the target/anchor? (c) look at both wrists: does the gadget look sleek, is the nozzle on the front of the wrist, do webs start at the nozzle? Explain why the arm uses Transform in PreSimulation, not the spec's C0 in RenderStepped (D2), and why the cocoon is strands, not the spec's body shells (F4). Then fix whatever they report; close the job when they confirm all three.

## Read first
- jobs/2026-12-02-web-shooter-polish-4/findings.md (F4, F7, F9, F10, D2)

## Leads to re-check
None

## Results to reuse
- StarterPlayerScripts.WebClient (joint, pointAt aim math, PreSimulation pose loop, strand cocoon()).
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply (new fit, F10), ReplicatedStorage.WebAssets.WebShooter template (F10).
- jobs/2026-12-02-web-shooter-polish-4/cocoon-test.lua (Edit test rig for the cocoon, methods step 4); methods step 1 for the gadget rig.

## Waiting on me
The user's playtest report (Next action).

## Don't redo
F5 measurement and the F7 arm fix. The joint() Motor6D/AnimationConstraint fix. The cocoon (F8, F9). The gadget redesign (F10) unless the user rejects it.

## Gotchas
- The spec's cocoon (body shells + texture) was built and rejected (F4); don't rebuild it.
- The stay-in-project hook blocks Bash commands containing `../` or a backslash line continuation; use project-root paths. Python is not installed.
- Edit-mode joint checks lie (F5); check poses in play (methods step 3).
- Gadget template parts must stay axis-aligned: OnApply mirrors the left copy by position only (F10).
- In Edit captures the default rig is near-black against the sky: recolour the test rig's parts before capturing.
- A fresh chat on resume is already ~50% context full, so the 50% checkpoint fires almost at once; aim for one solid unit of work per chat.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range. Studio MCP can time out; retry.

## Studio/Blender state
- Place saved in Studio: yes, v197, 2026-12-02 17:55. No change since.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes. GadgetTestRig destroyed.

## Queue
None

## Chain so far
- Started by session 887f2997-33da-482c-b6a0-3c6a2a57c3d1 at 2026-12-02 17:38 (carried over from jobs/2026-12-02-web-shooter-polish-3/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 17:39 by session 887f2997-33da-482c-b6a0-3c6a2a57c3d1
- Resumed by session ef238f24-9074-4c68-91b3-43ab40825b47 at 2026-12-02 17:45
- Hand-off #2 saved 2026-12-02 17:57 by session ef238f24-9074-4c68-91b3-43ab40825b47
- Resumed by session 7bca94cb-e9d2-485f-87f4-277a26db8be8 at 2026-12-02 17:58
- Closed, continued in jobs/2026-12-02-web-shooter-polish-5/
