# Hand-off: web-shooter polish 6 (cocoon hug done; round/boxy gadget left, then user retest)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-5/ (and -4/, -3/, -2/, -polish/).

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
Of the three F11 changes: Z alternation DONE (F12), cocoon hug DONE (F13); round/boxy gadget NOT started. None seen in play yet. Place saved v200. Studio in Edit, no playtest.

## Route so far
1. Old jobs patched all three spec items (F1, F2, F3); the user rejected them (F4).
2. Arm aim moved to Transform in PreSimulation (F5, F7, D2); user confirmed it works (F11).
3. Strand cocoon (F8, F9) and square gadget (F10) built; user retest asked for a closer, non-glowing cocoon, a round/boxy gadget and Z alternating (F11).
4. Z alternation done (F12). Cocoon now raycast-hugs any body shape, web grey-white SmoothPlastic (F13).

## Next action
1. Gadget round vs boxy (AbilityRegistry WebShooter.OnApply, lines 65-107; template parts in F10): per lower arm, raycast in at the cuff height from the 4 flat sides and the 4 45-degree corners (Include = that arm only). Round arm = corner hits sit well inside the box corner (corner distance < ~0.85 x sqrt(hx^2 + hz^2)). Size the cuff from the measured surface (side hits), not arm.Size (MeshPart arms are smaller than their box). Round: WS_Cuff and rims Shape = Cylinder, rotated CFrame.Angles(0, 0, pi/2) so the axis runs up the arm, Size = (height, d, d). Boxy: the current Block. Check the left-copy mirror still holds. Test with methods step 1 on a blocky R15 and on Woman (bundle 239, MeshPart arms ~0.66 x 0.59), capture both.
2. Optional: the F13 overlap lead (GAP 0.15 if strands visibly cut into arms).
3. Save, then ask the user to retest all three: X tap cocoon on a target (tight, grey-white, no floating at head or legs), Z twice (second swing from the left wrist, left arm drops on release), and the gadget on their avatar (round arms get a round cuff).
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-6/findings.md (F10, F11, F13)
- AbilityRegistry lines 65-107 (script_read with a line range)

## Leads to re-check
- F13: 127 of 960 strands overlap arm/leg collision geometry in the Edit check; decide from a capture whether it shows.

## Results to reuse
- StarterPlayerScripts.WebClient: strand() and raycast cocoon() (F13), pose loop, wrapLeft/swingLeft toggles.
- ReplicatedStorage.AbilityRegistry WebShooter.OnApply and ReplicatedStorage.WebAssets.WebShooter template (F10).
- jobs/2026-12-02-web-shooter-polish-6/cocoon-test.lua (BUNDLE switch builds a slim/rounded rig) and methods steps 1 and 4.
- Test bundles: 239 Woman (slim, rounded MeshPart limbs), 238 Man, 389 Pilot Opal (Rthro), 0 = default blocky.

## Waiting on me
None

## Don't redo
Arm aim (F5, F7; user confirmed). The joint() Motor6D/AnimationConstraint fix. The spec's shell cocoon (F4). Z alternation (F12). Raycast cocoon (F13).

## Gotchas
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or any argument starting with `/` (even a sed address like `/## X/p`); use project-root paths and grep. Python is not installed.
- Edit-mode joint checks lie (F5); check poses in play (methods step 3).
- Gadget template parts must stay axis-aligned: OnApply mirrors the left copy by position only (F10). A Cylinder's axis is X, so a round cuff needs a rotation; check the mirror still holds.
- In Edit captures the default rig is near-black against the sky: recolour the test rig's parts before capturing.
- A fresh chat on resume is already ~50% context full; aim for one solid unit of work per chat.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range. Studio MCP can time out; retry.
- The checkpoint hook fires at 50% almost at once on resume: do one unit (here: the gadget) and hand off.

## Studio/Blender state
- Place saved in Studio: yes, v200 (raycast cocoon). Studio in Edit mode, no playtest; test rigs and WebCocoon folders deleted.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session e1618580-704e-4bcd-9a77-04340e704a12 at 2026-12-02 18:20 (carried over from jobs/2026-12-02-web-shooter-polish-5/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:20 by session e1618580-704e-4bcd-9a77-04340e704a12
- Resumed by session 39f07d28-df88-4730-92df-08b750d0d093 at 2026-12-02 18:11
