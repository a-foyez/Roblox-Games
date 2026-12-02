# Hand-off: web-shooter polish 12 (swing key moved from Z to C; next: friend's X did nothing in a Team Test)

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
"yes C works, remove Z as a keybind. and my friend was in a team playtest with me"
Source: user message 2026-12-02 ~19:50. Friend's X: "Nothing happened" (no web at all), user message ~19:55.

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Closed at hand-off #3, continued in jobs/2026-12-02-web-shooter-polish-13/
Cocoon, alternation, bands, wrist, first-person lines and arm accepted. C swing works (user confirmed). Z removed entirely (D6, v210, saved, not retested). Friend's X bug (F27) not investigated. Stuck-arm fix F17 still not retested.

## Route so far
1. Old jobs: arm aim, alternation, cocoon, round bands, first-person arm accepted (F23, D4).
2. F25: Shift+Z never reaches the game; D5 added C (v209), user confirmed it works.
3. D6: Z removed; Registry Key/Description and the 4 FireServer tags renamed "Z" -> "C" (v210).

## Next action
1. Investigate F27 (friend's X did nothing in a 2-player Team Test, while swing worked for them). Read in Edit mode (script_read fails during play): WebClient isCombatKey/InputBegan X path (~526-560) and its target pick, then the WebShooter server X ("wrap"/yank) validation. Look for anything tied to the first player, to `LocalPlayer` vs other players, or to range/target checks.
2. Fix the root cause, compile-check, save. Explain the code in plain English.
3. Ask the user to retest with the friend: friend's X wraps/yanks; C swings while sprinting; Z does nothing; power card shows [C/X]; releasing C drops both arms (F17).

## Read first
- jobs/2026-12-02-web-shooter-polish-12/findings.md (F21 code map, D6, F27)

## Leads to re-check
- F27: whether the friend's X can be reproduced or explained from code (read only, no playtest unless needed).

## Results to reuse
- F21 code map; D6 verification (no "Z" tags or KeyCode.Z left in any script).

## Waiting on me
None.

## Don't redo
Everything in Status as accepted. F25 tracing. D5/D6 key change.

## Gotchas
- In a playtest Z/X do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- Holding the swing key is required: a tap released inside the 0.15 s wind-up does nothing (by design).
- script_read / execute_luau Edit fail while Studio is in Play; ask the user to stop the playtest.
- multi_edit `replace_all` can report success and change nothing: verify counts with execute_luau.
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, regex like `$)`, or arguments starting with `/`. Python is not installed. Use Edit/Write for file edits.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient in ranges only.

## Studio/Blender state
- Place saved in Studio: yes, v210. Studio is in Edit.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
- Friend's X bug (now F27, Next action 1).

## Chain so far
- Started by session 2e7d601e-88ab-4eeb-9507-3de1e3990c79 at 2026-12-02 19:40 (carried over from jobs/2026-12-02-web-shooter-polish-11/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 19:41 by session 2e7d601e-88ab-4eeb-9507-3de1e3990c79
- Resumed by session 6cddc8e1-a16a-4d22-a963-676ce2da8459 at 2026-12-02 19:40
- Hand-off #2 saved 2026-12-02 19:59 by session 6cddc8e1-a16a-4d22-a963-676ce2da8459
- Resumed by session 2a1e3506-ef1f-4d0b-b08d-d45f04d2c6e8 at 2026-12-02 19:57
- Closed, continued in jobs/2026-12-02-web-shooter-polish-13/
