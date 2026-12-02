# Hand-off: web-shooter polish 7 (first-person arms and lines built; user retest next)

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
"a final change is that can you make the lines and if possible arms visible when using the webshooters in first person view"
Source: user message 2026-12-02 ~18:35 (after retest: round bands yes, blocky "fine to assume it works for now", gadgets "attached fine this time").

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Closed at hand-off #3, continued in jobs/2026-12-02-web-shooter-polish-8/
Cocoon, Z alternation, round/square bands and wrist position all accepted by the user (F12, F13, F15, F15b). The user's "final change", first-person web lines and arms, is built and saved (F16, place v203), not seen in play yet.

## Route so far
1. Old jobs: arm aim works (user confirmed); cocoon, Z alternation done (F12, F13).
2. Round-default bands and fixed-C0 gadget welds; user retest OK (F15, F15b).
3. First person: beams moved out of the character, posed arms un-hidden after the camera's pass (F16).

## Next action
1. Ask the user to retest in Studio (Play), zoom fully into first person, and use Z (swing) and X (tap wrap, hold pull/zip). Report:
   - Can you see the web lines leave your wrist?
   - Does the firing arm (with its web shooter) show while it points, then disappear again after?
   - Anything odd: arm blocking the view, arm staying visible, flicker?
2. If all good, the job is done: set Status to closed and say so. If the arm blocks the view, show only LowerArm, Hand and the gadget (drop UpperArm from ARM in WebClient).
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-7/findings.md (F16)

## Leads to re-check
- F16: needs the user's first-person retest.

## Results to reuse
- StarterPlayerScripts.WebClient: ARM table, setArm, BindToRenderStep "WebArmsFirstPerson" (above the PreSimulation pose loop).
- ReplicatedStorage.WebFx.line: beams parented to folder() (workspace.WebFxLocal).
- jobs/2026-12-02-web-shooter-polish-7/methods.md (gadget fit, pose and cocoon checks).

## Waiting on me
None

## Don't redo
Arm aim, Z alternation, cocoon, round-default bands, fixed-C0 welds (all accepted). Mesh-read shape (F14).

## Gotchas
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or any argument starting with `/`. Python is not installed.
- Edit-mode joint checks lie; check poses in play (methods step 3).
- The camera rewrites LocalTransparencyModifier only when its own value changes; F16 relies on that.
- A fresh chat on resume is already ~50% context full; aim for one unit of work per chat.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range; script_grep uses Luau patterns (no `|`).

## Studio/Blender state
- Place saved in Studio: yes, v203. Studio in Edit mode, no playtest.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session d6e779a9-123f-4542-a0d3-a7c2e290367a at 2026-12-02 18:26 (carried over from jobs/2026-12-02-web-shooter-polish-6/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:27 by session d6e779a9-123f-4542-a0d3-a7c2e290367a
- Resumed by session 9711d361-b3ea-4c7d-ac57-fd68ee796150 at 2026-12-02 18:28
- Hand-off #2 saved 2026-12-02 18:42 by session 9711d361-b3ea-4c7d-ac57-fd68ee796150
- Resumed by session fe3692d0-0a48-405a-ac21-fec75f0b3f05 at 2026-12-02 18:35
- Closed, continued in jobs/2026-12-02-web-shooter-polish-8/
