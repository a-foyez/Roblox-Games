# Hand-off: web-shooter polish 5 (user retest of v197 in; three changes to make)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-4/ (and -3/, -2/, -polish/).

Retest changes (word for word):
"it looks better, but make it wrap closer to the body, in the head area the spiral is just floating and in the leg area its floating aswell. also make it a web colour rather than a bright glow, so a white with a slight hint of grey. and the width should match slightly closer to the body while still making sure the spiral doesnt go into it"
"yes, but for Z, make it alternate arms aswell like it does with X"
"it looks passable, but its square, it should be round for round arms and square for boxy models"
"make sure for the web wrap and webshooter your not only basing it off of boxy roblox models, and account for the fact that players have different body styles"
Source: user message 2026-12-02 ~17:58 (answers to the retest questions 1, 2, 3, then a general note).

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Arm aim confirmed by the user for X tap, X hold, Z hold (F11). Three changes asked (F11), none started. Place saved v197, unchanged. Playtest stopped.

## Route so far
1. Old jobs patched all three (F1, F2, F3); the user rejected them (F4).
2. Arm aim moved to Transform in PreSimulation (F5, F7, D2); user confirmed it works (F11).
3. Strand cocoon (F8, F9) and square gadget (F10) built; user: better, but cocoon floats at head/legs and glows; gadget should match round/boxy arms; Z should alternate arms (F11).

## Next action
Make the three F11 changes, check each in Edit on at least two rigs (a blocky R15 and a rounded/slim body, e.g. CreateHumanoidModelFromDescription with a bundle's body part ids, or an R15 with MeshPart limbs), then ask the user to retest.
1. Cocoon (WebClient cocoon(), lines 606-654): stop using one bounding-box ellipse for the whole body. For each ring height, compute the radius from the body parts that span that height (their extents in root space) plus a small gap (~0.1-0.15), so rings hug the head, torso+arms and legs. Not Neon: SmoothPlastic or Fabric, colour ~RGB 215,218,222, low transparency. Use methods step 4 (cocoon-test.lua) to capture.
2. Z alternates arms: startSwing() hard-codes "R" (aimArm, nozzleOf, line 324/374/381). Add a toggle like webWrap's wrapLeft, send side in the "swing" payload, and make the server (ServerScriptService.WebShooter swing handler, not read yet) validate side ("L"/"R") and forward it; the others' "swing" branch (lines 713-725) must use it too.
3. Gadget round vs boxy (AbilityRegistry WebShooter.OnApply, lines 65-107; WebAssets.WebShooter): detect the arm's cross-section shape (e.g. raycast the arm at a 45-degree corner vs. its flat side: a round arm's surface sits well inside the box corner), then use a Cylinder cuff/rims for round and the current Block for boxy. Size the cuff from the measured surface, not only arm.Size.
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-5/findings.md (F10, F11; F9 for the cocoon)
- WebClient lines 314-384 and 606-725; AbilityRegistry lines 65-107 (script_read with a line range)

## Leads to re-check
- Server swing handler in ServerScriptService.WebShooter: how it validates and forwards "swing" (needed for change 2). Not read yet.

## Results to reuse
- StarterPlayerScripts.WebClient: joint, pointAt, PreSimulation pose loop, strand(), cocoon(), webWrap's wrapLeft toggle.
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply and ReplicatedStorage.WebAssets.WebShooter template (F10).
- jobs/2026-12-02-web-shooter-polish-5/cocoon-test.lua and methods steps 1 and 4.

## Waiting on me
None

## Don't redo
Arm aim (F5, F7; user confirmed). The joint() Motor6D/AnimationConstraint fix. The spec's shell cocoon (F4).

## Gotchas
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or any argument starting with `/` (even a sed address like `/## X/p`); use project-root paths and grep. Python is not installed.
- Edit-mode joint checks lie (F5); check poses in play (methods step 3).
- Gadget template parts must stay axis-aligned: OnApply mirrors the left copy by position only (F10). A Cylinder's axis is X, so a round cuff needs a rotation; check the mirror still holds.
- In Edit captures the default rig is near-black against the sky: recolour the test rig's parts before capturing.
- A fresh chat on resume is already ~50% context full; aim for one solid unit of work per chat.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range. Studio MCP can time out; retry.

## Studio/Blender state
- Place saved in Studio: yes, v197. No change since. Studio in Edit mode (playtest stopped).
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session 7bca94cb-e9d2-485f-87f4-277a26db8be8 at 2026-12-02 17:59 (carried over from jobs/2026-12-02-web-shooter-polish-4/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:00 by session 7bca94cb-e9d2-485f-87f4-277a26db8be8
- Resumed by session 52dc93c8-de41-4337-8fef-450f7909a09a at 2026-12-02 17:59
