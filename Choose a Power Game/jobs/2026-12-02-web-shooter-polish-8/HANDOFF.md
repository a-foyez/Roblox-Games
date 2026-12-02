# Hand-off: web-shooter polish 8 (first-person arms hidden; stuck left arm fixed)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-7/ (and -6/, -5/, -4/, -3/, -2/, -polish/).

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
"the left arm is stuck pointing in the last position you used Z to swing, and the arms are not visible in the first person view, only the web shooters, and it looks glitchy"
Source: user message 2026-12-02 ~18:36 (retest of first person: lines visible "yes"; arm shows while pointing "no").

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Cocoon, Z alternation, bands, wrist position accepted. First-person web lines work. Stuck left arm after Z fixed (F17, v204, not retested). First-person arms still hidden, only gadgets show, "glitchy" (F18). Camera/engine ruled out: LTM 0 sticks and the posed arm renders (F19); the bug is in WebClient's local fire path. No code changed this chat.

## Route so far
1. Old jobs: arm aim, Z alternation, cocoon, round bands, fixed-C0 welds all accepted (polish-7 F12-F15b).
2. First person: beams moved out of the character (works); arm un-hide at Camera+1 does not work (polish-7 F16, F18).
3. Stuck left arm: endSwing reset only the right arm's timer; now both (F17).
4. Playtest: no PlayerModule; LTM 0 at Camera+1 is not overwritten; posed arm renders in first person (F19).

## Next action
1. Find why WebClient's local path doesn't show the arm (F19): read WebClient lines ~355-470 (local Z/X fire, aimArm at 364/422/438/459) and the WebArmsFirstPerson step (~226); if not clear from reading, run methods step 6 (real fire in first person). Also: gadgets show even when not posed in first person (camera never hides them) — likely the "glitchy" floating look; decide whether to hide gadgets while not posed (setArm to head LTM when not on). Fix the cause, don't stack guesses.
2. Ask the user to retest: Z left and right (arm must drop after release), and first person with Z and X (arm and gadget visible while pointing, hidden after, no flicker).
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-8/findings.md (F17, F18, F19)
- jobs/2026-12-02-web-shooter-polish-8/methods.md step 6

## Leads to re-check
- F19: is setArm(char, names, 0) reached for my own character when I fire Z/X, and for how long.

## Results to reuse
- StarterPlayerScripts.WebClient: ARM table and setArm (~line 208), BindToRenderStep "WebArmsFirstPerson" at Camera+1 (~line 226), PreSimulation pose loop (~line 244), endSwing (~line 320).
- ReplicatedStorage.WebFx.line: beams parented to workspace.WebFxLocal (works in first person).

## Waiting on me
None

## Don't redo
Arm aim, Z alternation, cocoon, round-default bands, fixed-C0 welds, first-person beams (all accepted). Mesh-read shape (polish-6 F14).

## Gotchas
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or any argument starting with `/` (also sed `/pattern/a`). Python is not installed.
- Edit-mode joint checks lie; check poses in play (methods step 3).
- A fresh chat on resume is already ~50% context full; aim for one unit of work per chat. Don't re-read all of WebClient (886 lines): read ranges.
- execute_luau returns only the first value; script_read needs end_line_one_indexed_inclusive with a range; script_grep uses Luau patterns (no `|`).

## Studio/Blender state
- Place saved in Studio: yes, v204 (no edits this chat). Studio in Edit mode, playtest stopped.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session fe3692d0-0a48-405a-ac21-fec75f0b3f05 at 2026-12-02 18:39 (carried over from jobs/2026-12-02-web-shooter-polish-7/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:41 by session fe3692d0-0a48-405a-ac21-fec75f0b3f05
- Resumed by session a05bfaaa-4fc0-45fd-aa9e-265b482b8951 at 2026-12-02 18:41
- Hand-off #2 saved 2026-12-02 18:53 by session a05bfaaa-4fc0-45fd-aa9e-265b482b8951
