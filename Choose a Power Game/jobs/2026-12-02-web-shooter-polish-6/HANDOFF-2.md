# Hand-off: web-shooter polish 6 (all three F11 changes built; user retest next)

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
All three F11 changes built: Z alternation (F12), cocoon hug (F13), round/boxy gadget (F14). None seen in play yet. Place saved v201. Studio in Edit, no playtest, test rigs deleted.

## Route so far
1. Old jobs patched all three spec items (F1, F10); the user rejected them (F4).
2. Arm aim moved to Transform in PreSimulation (F5, F7, D2); user confirmed it works (F11).
3. Strand cocoon (F8, F9) and square gadget (F10) built; user retest asked for a closer, non-glowing cocoon, a round/boxy gadget and Z alternating (F11).
4. Z alternation done (F12). Cocoon raycast-hugs the body, grey-white SmoothPlastic (F13).
5. Gadget reads the arm's mesh vertices (limb collision is only a box) and picks a round or square band (F14).

## Next action
1. Ask the user to retest in Studio (Play) and report back:
   - X tap on a target: is the cocoon tight round the head, body and legs, grey-white, no glow?
   - Z twice: does the second swing come from the left wrist, and does the left arm drop on release?
   - The gadget on their own avatar: round arms get a round band, boxy arms a square one? A round-armed avatar with a square band means the F14 LEAD (EditableMesh refused live).
   - Do strands visibly cut into the arms/legs (F13 lead)?
2. Fix whatever they report; if the cocoon cuts in, raise GAP to ~0.15 in WebClient cocoon().
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-6/findings.md (F11, F13, F14 and the LEAD under F14)

## Leads to re-check
- F13: 127 of 960 strands overlap arm/leg collision geometry in the Edit check; decide from the user's retest whether it shows.
- F14 LEAD: CreateEditableMeshAsync may be refused in a live game for meshes the experience doesn't own; then the band falls back to square. Confirm from the user's retest.

## Results to reuse
- StarterPlayerScripts.WebClient: strand() and raycast cocoon() (F13), pose loop, wrapLeft/swingLeft toggles.
- ReplicatedStorage.AbilityRegistry: armShape() above Powers, WebShooter.OnApply; ReplicatedStorage.WebAssets.WebShooter template (F10).
- jobs/2026-12-02-web-shooter-polish-6/cocoon-test.lua and methods steps 1 and 4.
- Test bundles: 239 Woman (slim, rounded MeshPart limbs), 238 Man, 389 Pilot Opal (Rthro), 0 = default blocky.

## Waiting on me
None

## Don't redo
Arm aim (F5, F7; user confirmed). The joint() Motor6D/AnimationConstraint fix. The spec's shell cocoon (F4). Z alternation (F12). Raycast cocoon (F13). Round/boxy gadget (F14); raycasting the arm for its shape (Box collision, F14).

## Gotchas
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or any argument starting with `/`; use project-root paths and grep. Python is not installed.
- Edit-mode joint checks lie (F5); check poses in play (methods step 3).
- Gadget template parts must stay axis-aligned: OnApply mirrors the left copy by position only (F10); round bands are symmetric cylinders, so the mirror holds (F14).
- R15 limb MeshParts have Box collision: rays and overlap checks see boxes (F14).
- In Edit captures the default rig is near-black against the sky: recolour the test rig's parts before capturing. Test rigs built facing pi: a camera at -Z sees their backs.
- A fresh chat on resume is already ~50% context full; aim for one unit of work per chat.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range. Studio MCP can time out; retry.

## Studio/Blender state
- Place saved in Studio: yes, v201 (round/boxy gadget). Studio in Edit mode, no playtest; GadgetTest rigs deleted.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session e1618580-704e-4bcd-9a77-04340e704a12 at 2026-12-02 18:20 (carried over from jobs/2026-12-02-web-shooter-polish-5/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:20 by session e1618580-704e-4bcd-9a77-04340e704a12
- Resumed by session 39f07d28-df88-4730-92df-08b750d0d093 at 2026-12-02 18:11
- Hand-off #2 saved 2026-12-02 18:15 by session 39f07d28-df88-4730-92df-08b750d0d093
- Resumed by session d6e779a9-123f-4542-a0d3-a7c2e290367a at 2026-12-02 18:16
