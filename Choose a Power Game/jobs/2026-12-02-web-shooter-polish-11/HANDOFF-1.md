# Hand-off: web-shooter polish 11 (Z swing fails while sprinting: find the cause in play)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-10/ (and -9/ to -2/, -polish/).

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
Cocoon, Z alternation, bands, wrist position, first-person web lines and first-person arm (D4, v206) accepted. Stuck left arm fix (F17) still not retested. Open bug: Z does nothing while sprinting (F24); cause not found yet, only code read.

## Route so far
1. Old jobs: arm aim, Z alternation, cocoon, round bands, fixed-C0 welds, first-person beams accepted.
2. First-person arm: aim offset (F22) plus showing layered clothing with the posed arm (F23, D4), v206, user: "yes the arm shows".
3. New bug F24: Z while sprinting. SprintController and the Z input path read; nothing sprint-specific; four hypotheses listed in F24.

## Next action
1. Ask the user to start a playtest in the test arena (or start one via MCP only if needed). Add a temporary print inside WebClient (lessons: log inside the script that owns the state) at: InputBegan (KeyCode, processed), startSwing each early return (which check failed), and the post-wait re-check (swingHeld, canAct, reach). Have the user hold Shift + W and press Z at a wall/ceiling, then read the output (get_console_output).
2. Fix the root cause the log shows (F24 hypotheses a-d). If it is reach after the 0.15 s wind-up, check reach from the current root against the same point; if it is processed, find who sinks Z.
3. Remove the temporary prints, compile-check (loadstring in Edit), save. Ask the user to retest: Z standing, Z while sprinting, release drops both arms (F17).
Explain any code in plain English; add the cause to docs/lessons.md.

## Read first
- jobs/2026-12-02-web-shooter-polish-11/findings.md

## Leads to re-check
- F24: re-read WebClient startSwing (392-411) and reach (114-124) before editing; line numbers from v206.

## Results to reuse
- findings F21 code map; methods.md: in-play trace and Edit gadget-fit steps.
- SprintController: LeftShift, RenderStepped, WalkSpeed multiplier only.

## Waiting on me
None

## Don't redo
Everything in Status as accepted. Reading SprintController and the Z input path (F24: nothing sprint-specific).

## Gotchas
- In a playtest Z/X do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- A logger bound separately can't see WebClient's locals; log inside WebClient.
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, or arguments starting with `/` (awk/sed patterns too). Python is not installed.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient in ranges only.
- script_read with a range needs `end_line_one_indexed_inclusive`; execute_luau returns only the first value; script_grep uses Luau patterns.

## Studio/Blender state
- Place saved in Studio: yes, v206 (D4); no change since. Studio is in Edit.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session 443bd24b-7b1c-48aa-81ad-9da7072330bd at 2026-12-02 19:13 (carried over from jobs/2026-12-02-web-shooter-polish-10/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 19:14 by session 443bd24b-7b1c-48aa-81ad-9da7072330bd
- Resumed by session 3589dfe8-d363-4cca-9c88-ab5a552f9635 at 2026-12-02 19:14
