# Hand-off: web-shooter polish 7 (round-default bands and fixed welds built; user retest next)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-6/ (and -5/, -4/, -3/, -2/, -polish/).

Retest changes (word for word):
"it looks better, but make it wrap closer to the body, in the head area the spiral is just floating and in the leg area its floating aswell. also make it a web colour rather than a bright glow, so a white with a slight hint of grey. and the width should match slightly closer to the body while still making sure the spiral doesnt go into it"
"yes, but for Z, make it alternate arms aswell like it does with X"
"it looks passable, but its square, it should be round for round arms and square for boxy models"
"make sure for the web wrap and webshooter your not only basing it off of boxy roblox models, and account for the fact that players have different body styles"
Source: user message 2026-12-02 ~17:58.
"the arm bands were square for a round character. can you make round the default and select square when a square character is detected, since i think roblox would be better at this. also a weird bug was that for one of the players, one of the web shooter wasnt at wrist, but randomly sticking out near the elbow area"
Source: user message 2026-12-02 ~18:20 (retest answer 3; answers 1 and 2: cocoon "fine for now", Z "yes").

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Cocoon and Z accepted by the user (F12, F13). Round-default bands and fixed-C0 gadget welds built (F15), place saved v202, not seen in play yet. Elbow bug cause not proven (F15b LEAD).

## Route so far
1. Old jobs: arm aim works (user confirmed); cocoon, Z alternation done (F12, F13).
2. Mesh-read band shape worked in Edit but was refused live, so round avatars got square (F14).
3. Round is now the default, square only for the blocky arm id 0 or a mesh read that says square; welds use a fixed C0 (F15, D1, D2).

## Next action
1. Ask the user to retest in Studio (Play) with a round avatar and a blocky one, and report:
   - Round arms: round band? Blocky arms: square band?
   - Is any gadget away from the wrist (near the elbow)? If so: which avatar, which arm, and did it happen at round start or later (e.g. after a power that resizes the body)?
2. If the elbow bug is still there and tied to resizing, refit the gadget when the arm's Size changes (arm:GetPropertyChangedSignal("Size") -> rebuild that side).
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-7/findings.md (F14, F15, the F15b LEAD)

## Leads to re-check
- F15b: the elbow gadget; needs the user's retest.

## Results to reuse
- ReplicatedStorage.AbilityRegistry: armShape(arm, y, blocky) above Powers; WebShooter.OnApply (desc lookup, Weld with C0 = offset).
- jobs/2026-12-02-web-shooter-polish-7/methods.md step 1 (gadget fit check in Edit); cocoon-test.lua.
- Test bundles: 239 Woman (round limbs), 238 Man, 389 Pilot Opal (Rthro), 0 = default blocky.

## Waiting on me
None

## Don't redo
Arm aim (user confirmed). Z alternation (F12, confirmed). Cocoon (F13, "fine for now"). Mesh-read shape (F14). Round default (F15a).

## Gotchas
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or any argument starting with `/`. Python is not installed.
- Edit-mode joint checks lie; check poses in play (methods step 3).
- CreateEditableMeshAsync works in Edit but is refused in a live game for these avatar meshes: the F15 fallback path can only be seen in play.
- Gadget template parts must stay axis-aligned: OnApply mirrors the left copy by position only.
- A fresh chat on resume is already ~50% context full; aim for one unit of work per chat.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range.

## Studio/Blender state
- Place saved in Studio: yes, v202. Studio in Edit mode, no playtest; test rigs destroyed.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session d6e779a9-123f-4542-a0d3-a7c2e290367a at 2026-12-02 18:26 (carried over from jobs/2026-12-02-web-shooter-polish-6/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:27 by session d6e779a9-123f-4542-a0d3-a7c2e290367a
- Resumed by session 9711d361-b3ea-4c7d-ac57-fd68ee796150 at 2026-12-02 18:28
