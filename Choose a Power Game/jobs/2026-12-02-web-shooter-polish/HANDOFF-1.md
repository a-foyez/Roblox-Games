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
All three patches are in Studio and the place is saved (v190). Waiting for the user's playtest.

## Route so far
1. Found the arm never moved: shoulder joints are AnimationConstraints, WebClient only took Motor6D (see findings: F1).
2. Arm aim now drives Attachment0.CFrame (the C0 equivalent), loop moved to RenderStepped (see findings: F1, D1).
3. Cocoon rebuilt as cloned limb shells with a web Texture (see findings: F2).
4. Gadget slimmed: template thinner, cuff fitted to the arm at equip (see findings: F3).

## Next action
Read the user's playtest report and fix what they flag.

## Read first
- jobs/2026-12-02-web-shooter-polish/findings.md

## Leads to re-check
- F2: the web image 172810494 has not been seen in game.

## Results to reuse
- StarterPlayerScripts.WebClient (joint/c0Of/setC0/pointAt, RenderStepped pose loop, cocoon()).
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply (cuff fit).
- ReplicatedStorage.WebAssets.WebShooter template (thinner armor and nozzle).

## Waiting on me
The user's playtest: X-tap a dummy (cocoon), fire X/Z and watch the arm, look at the wrist gadget.

## Don't redo
The three patches above; Edit-mode checks in findings F1-F3.

## Gotchas
- 634287515 (from the spec) is a 3D model, not an image.
- The stay-in-project hook blocks Bash commands containing backslash-escaped quotes; use Edit/Write.

## Studio/Blender state
- Place saved in Studio: yes, v190, 2026-12-02 16:55
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes above

## Queue
None

## Chain so far
- Started by session 796dd7ac-ca4b-4938-af5f-a739785a922a at 2026-12-02 16:30
- Hand-off #1 saved 2026-12-02 17:00 by session 796dd7ac-ca4b-4938-af5f-a739785a922a
- Resumed by session 09d1c0b2-dadb-4a94-84a3-fd66ae4c1235 at 2026-12-02 17:04
