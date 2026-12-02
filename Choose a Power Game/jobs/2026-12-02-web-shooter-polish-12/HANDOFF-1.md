# Hand-off: web-shooter polish 12 (Z while sprinting: cause found, Shift+Z never reaches the game; waiting on the user to pick a second swing key)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-11/ (and -10/ to -2/, -polish/).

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
"yes the arm shows, i realised z doesnt work while sprinting, can you fix this"
Source: user message 2026-12-02 ~19:15.

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Cocoon, Z alternation, bands, wrist position, first-person web lines and first-person arm (D4) accepted. Stuck left arm fix (F17) not retested. F24 (Z while sprinting) diagnosed as F25: Shift+Z never reaches Roblox (keyboard ghosting or Studio), not a code bug. TEMP prints removed, place saved v208. Waiting on the user to choose a second swing key (D5).

## Route so far
1. Old jobs: arm aim, Z alternation, cocoon, round bands, fixed-C0 welds, first-person beams and arm accepted (F23, D4).
2. polish-11: SprintController and the Z path read, nothing sprint-specific; TEMP trace added (v207).
3. The user playtested; the trace showed Z never arrives with Shift held while X does (F25). Prints removed, saved v208. Lesson added to docs/lessons.md.

## Next action
1. Ask the user (if not answered): which second key should also swing (suggest C; free keys in F26), and whether Shift+Z works in a published Roblox client (if yes, it is Studio swallowing it).
2. Add it to isSwingKey in WebClient (one line: `or k == Enum.KeyCode.C`), loadstring compile-check, save. Update the key list in docs/lessons.md line 11.
3. Ask the user to retest: sprint + new key swings; Z standing still swings; releasing drops both arms (F17).
4. Queue item: ask about the friend and X.
Explain code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-12/findings.md (F25, F26, D5)

## Leads to re-check
- F26: confirm the chosen key is not used elsewhere (script_grep the chosen KeyCode).

## Results to reuse
- F25 trace result (no more tracing needed).
- findings F21 code map (lines for v208).

## Waiting on me
The user's choice of a second swing key (asked 2026-12-02 ~19:41).

## Don't redo
Everything in Status as accepted. Tracing F24 (done, F25). Reading SprintController and the Z input path.

## Gotchas
- In a playtest Z/X do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- Holding Z is required: a tap released inside the 0.15 s wind-up does nothing (by design).
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, regex like `$)`, or arguments starting with `/`. Python is not installed. Use Edit/Write for file edits.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient in ranges only.
- script_read with a range needs `end_line_one_indexed_inclusive`; execute_luau returns only the first value.

## Studio/Blender state
- Place saved in Studio: yes, v208 (TEMP F24 prints removed). Studio is in Edit.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
- "Also another bug is that it didnt let my friend use the X ability, only Z" (user message 2026-12-02, after hand-off #2 of polish-11). The local trace showed X arriving fine for this user; ask whether the friend was in the arena (InTestArena), sprinting, or on another device/keyboard.

## Chain so far
- Started by session 2e7d601e-88ab-4eeb-9507-3de1e3990c79 at 2026-12-02 19:40 (carried over from jobs/2026-12-02-web-shooter-polish-11/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 19:41 by session 2e7d601e-88ab-4eeb-9507-3de1e3990c79
- Resumed by session 6cddc8e1-a16a-4d22-a963-676ce2da8459 at 2026-12-02 19:40
