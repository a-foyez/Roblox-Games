# Hand-off: web-shooter polish 11 (Z swing fails while sprinting: trace added, waiting on the user's playtest)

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
Closed at hand-off #3, continued in jobs/2026-12-02-web-shooter-polish-12/

## Route so far
1. Old jobs: arm aim, Z alternation, cocoon, round bands, fixed-C0 welds, first-person beams and arm accepted (F23, D4).
2. F24: SprintController and the Z input path read twice; nothing sprint-specific. Hypotheses a-e in findings F24 (e = keyboard ghosting).
3. TEMP F24 prints added (InputBegan for Z/X with processed + shift; startSwing start/aim/wind-up refusals), compile OK, saved v207.

## Next action
1. Ask the user whether they did the playtest (Shift + W, press Z at a wall/ceiling, also try X while sprinting and Z standing). Then get_console_output and read the `[F24]` lines (methods: Read the F24 trace).
2. Fix the root cause the log shows. If there is no `[F24] key Z` line at all while sprinting, it is the keyboard (ghosting) or Studio focus, not the code: tell the user and offer a second swing key / gamepad L1 instead.
3. Remove every `-- TEMP F24` line, compile-check (loadstring in Edit), save. Ask the user to retest: Z standing, Z sprinting, release drops both arms (F17).
Explain any code in plain English; add the cause to docs/lessons.md.

## Read first
- jobs/2026-12-02-web-shooter-polish-11/findings.md (F24)
- jobs/2026-12-02-web-shooter-polish-11/methods.md (last section: Read the F24 trace)

## Leads to re-check
- F24: the TEMP F24 prints are still in WebClient (script_grep "TEMP F24": expect 4 lines).

## Results to reuse
- findings F21 code map (lines shifted ~+3 after line 394 by the prints); methods.md trace steps.
- SprintController: LeftShift, RenderStepped, WalkSpeed multiplier only.

## Waiting on me
The user's playtest of Z while sprinting with the trace (asked 2026-12-02 ~19:20).

## Don't redo
Everything in Status as accepted. Reading SprintController and the Z input path (nothing sprint-specific). Adding the trace.

## Gotchas
- In a playtest Z/X do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- A logger bound separately can't see WebClient's locals; log inside WebClient.
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, or arguments starting with `/`. Python is not installed.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient in ranges only.
- script_read with a range needs `end_line_one_indexed_inclusive`; execute_luau returns only the first value.

## Studio/Blender state
- Place saved in Studio: yes, v207 (TEMP F24 prints in WebClient). Studio is in Edit.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes, including the temporary prints.

## Queue
- "Also another bug is that it didnt let my friend use the X ability, only Z" (user message 2026-12-02, after hand-off #2). Unclear yet whether the friend was sprinting, in the arena (InTestArena), or on a different keyboard/device; ask, and check the `[F24] key X` trace lines for that player. Likely tied to F24.

## Chain so far
- Started by session 443bd24b-7b1c-48aa-81ad-9da7072330bd at 2026-12-02 19:13 (carried over from jobs/2026-12-02-web-shooter-polish-10/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 19:14 by session 443bd24b-7b1c-48aa-81ad-9da7072330bd
- Resumed by session 3589dfe8-d363-4cca-9c88-ab5a552f9635 at 2026-12-02 19:14
- Hand-off #2 saved 2026-12-02 19:21 by session 3589dfe8-d363-4cca-9c88-ab5a552f9635
- Resumed by session 2e7d601e-88ab-4eeb-9507-3de1e3990c79 at 2026-12-02 19:35
- Closed, continued in jobs/2026-12-02-web-shooter-polish-12/
