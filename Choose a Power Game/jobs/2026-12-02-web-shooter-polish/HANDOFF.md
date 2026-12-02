# Hand-off: web-shooter polish (cocoon look, arm aim, slim gadget)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message.

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Closed at hand-off #3, continued in jobs/2026-12-02-web-shooter-polish-2/

## Route so far
1. Hand-off #1 patched all three (F1, F2, F3, D1), place v190.
2. User playtest: cocoon reads as white clothing, arm never moves, gadget design still bad (F4).
3. Found MeleeController's PreSimulation Transform write is the only arm pose proven in play (F5).

## Next action
Arm first: make WebClient's pose loop work like MeleeController (write the aim into Transform in PreSimulation, after the Animator), check it with a short Client playtest print of the shoulder, then ask the user to retest. Then redesign the cocoon as strands (not body shells) and the gadget; show captures of each before asking the user.

## Read first
- jobs/2026-12-02-web-shooter-polish/findings.md
- docs/lessons.md (the two newest rules on arm aim and cocoon)
- StarterPlayerScripts.MeleeController lines 112-146, WebClient lines 126-267 (poses) and 630-666 (cocoon)

## Leads to re-check
- F5: why the Attachment0.CFrame write does nothing in play (print RightShoulder class and Attachment0 in Client while holding Z).

## Results to reuse
- StarterPlayerScripts.WebClient (joint/c0Of/setC0/pointAt, pose loop, cocoon()).
- MeleeController's PreSimulation Transform pattern (written/base tables).
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply (cuff fit), ReplicatedStorage.WebAssets.WebShooter template.

## Waiting on me
Nothing yet; the user is waiting on the fixes.

## Don't redo
The F1 Motor6D/AnimationConstraint fix in joint(); the gadget thickness/cuff fit (F3), unless the redesign replaces it.

## Gotchas
- 634287515 (from the spec) is a 3D model, not an image.
- The stay-in-project hook blocks Bash commands containing backslash-escaped quotes; use Edit/Write.
- Spec item 2 says "C0 in RenderStepped"; that did nothing in play. If the fix uses Transform in PreSimulation instead, say why to the user (lessons: follow strict specs but skip the part that breaks a mechanic).

## Studio/Blender state
- Place saved in Studio: yes, v190, 2026-12-02 16:55 (no changes since)
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes

## Queue
None

## Chain so far
- Started by session 796dd7ac-ca4b-4938-af5f-a739785a922a at 2026-12-02 16:30
- Hand-off #1 saved 2026-12-02 17:00 by session 796dd7ac-ca4b-4938-af5f-a739785a922a
- Resumed by session 09d1c0b2-dadb-4a94-84a3-fd66ae4c1235 at 2026-12-02 17:04
- Hand-off #2 saved 2026-12-02 17:12 by session 09d1c0b2-dadb-4a94-84a3-fd66ae4c1235
- Resumed by session 1c93983f-dc8f-45c6-b800-ab75660c9e9a at 2026-12-02 17:06
- Closed, continued in jobs/2026-12-02-web-shooter-polish-2/
