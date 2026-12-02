# Hand-off: web-shooter polish 13 (friend tapped X at a player; tap path has no per-player code; asking if friend had the web power)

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
Carried over from jobs/2026-12-02-web-shooter-polish-12/ (closed at hand-off #3).

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
Cocoon, alternation, bands, wrist, first-person lines and arm accepted. C swing works (user confirmed). Z removed (D6, v210, saved, not retested). F27 (friend's X did nothing): user says the friend TAPPED X AT A PLAYER, so hold-at-nothing is ruled out. Tap path (client and server) re-read: no per-player code, the server always answers a wrap with a visible "shot". Remaining silent gates: friend's character had no WebPower (another power card, most likely in a team test), not in the arena (CanFight), stamina below ShotCost, or chat box focused. Waiting on the user's answer. F17 still not retested.

## Route so far
1. Old jobs: arm aim, alternation, cocoon, round bands, first-person arm accepted (F23, D4).
2. F25: Shift+Z never reaches the game; D5 added C, D6 removed Z (v210).
3. F27: X path read client and server; every gate is shared with C, so the likely cause was X held at nothing.
4. F27 update: user says tapped at a player; tap path re-read, no per-player code; WebPower is only set by AbilityRegistry 124 for the web power's owner.

## Next action
1. Ask the user (if not already answered): did the friend have the Web Shooter power card themselves (it only works for the player who owns it), and did C swing work for the friend in that same test? Were they in the arena?
2. If the friend had no web power: by design, tell the user; nothing to fix. If they had it and C worked but X didn't: real bug; add one temporary client warn in webWrap()/InputBegan naming which gate failed (canAct parts, Gap, stamina) and ask for a two-player retest with the friend's console (F9 / Developer Console).
3. Fix F28 (WebClient line 3 comment "hold Z" -> "hold C") with the next code change; save.
4. Retest with the friend: friend's X wraps/yanks; C swings while sprinting; Z does nothing; power card shows [C/X]; releasing C drops both arms (F17).

## Read first
- jobs/2026-12-02-web-shooter-polish-13/findings.md (F21 code map, F27 update)

## Leads to re-check
- F27: the user's answer (friend had the web power? C worked for them?) decides between "by design" and a real bug.

## Results to reuse
- F21 code map with line numbers (v210). F27 update gate list (client and server tap path).

## Waiting on me
- User: did the friend own the web power card, did their C work, were they in the arena.

## Don't redo
Everything in Status as accepted. F25 tracing. D5/D6 key change. F27 code read of tap and hold paths, client and server (don't re-read unless code changed).

## Gotchas
- In a playtest X/C do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- Holding the swing key is required: a tap released inside the 0.15 s wind-up does nothing (by design).
- X held 0.3 s+ with no player near the crosshair does nothing (zip only pulls bodies).
- script_read / execute_luau Edit fail while Studio is in Play; ask the user to stop the playtest.
- script_read with should_read_entire_file=false needs end_line_one_indexed_inclusive (not end_line_one_indexed).
- multi_edit `replace_all` can report success and change nothing: verify counts with execute_luau.
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, regex like `$)`, or arguments starting with `/`. Python is not installed. Use Edit/Write for file edits.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient in ranges only.

## Studio/Blender state
- Place saved in Studio: yes, v210 (no changes this chat). Studio is in Edit.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None.

## Chain so far
- Started by session 2a1e3506-ef1f-4d0b-b08d-d45f04d2c6e8 at 2026-12-02 20:05 (carried over from jobs/2026-12-02-web-shooter-polish-12/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 20:07 by session 2a1e3506-ef1f-4d0b-b08d-d45f04d2c6e8
- Resumed by session d31490fa-ceb0-4eb1-a687-bde033e9ac01 at 2026-12-02 20:00
- Hand-off #2 saved 2026-12-02 20:03 by session d31490fa-ceb0-4eb1-a687-bde033e9ac01
