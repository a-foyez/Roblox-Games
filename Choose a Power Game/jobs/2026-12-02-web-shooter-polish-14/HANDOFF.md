# Hand-off: web-shooter polish 14 (friend owned web power, X did nothing; [WebX] trace added v212, waiting on two-player retest; C swing edge aim added v231)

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
User answer 2026-12-02 ~20:05: friend owned the web power ("Yes, they owned it").
"for the web shooters, can you make it target the closest edge the player is looking at if theyre looking into space"
Source: user message 2026-12-03 ~20:00 (done as F30, not playtested).
Carried over from jobs/2026-12-02-web-shooter-polish-13/ (closed at hand-off #3), and -12 before it.

## Done when
The user playtests and confirms: the cocoon looks like a web, the arm points at the target when firing, the gadget looks sleek.
Source: implied by the same message ("I am rejecting the previous output again").

## Don'ts
Do not take shortcuts.
Source: same message.

## Status
CLOSED 2026-12-03 20:10 at the user's request: "can you close the jobs for now, ill reopen or make a new one if the X issue persists. the other mechanics are good". F27 (friend's X) left open, no retest done; the [WebX] trace is still in the place (v231) so a reopened job can use it straight away, or delete it per methods.md step 4. Earlier status:
Cocoon, alternation, bands, wrist, first-person lines and arm, C swing accepted. Z removed (v210, not retested). F27: friend owned the web power yet tapping X at a player did nothing. No code reason found, so v212 adds a temporary [WebX] trace (F29, D7) on client and server. C swing now catches the nearest edge when aimed into the sky (F30, D8, built and math-checked, not playtested). Place saved v231. Waiting on a two-player retest.

## Route so far
1. Old jobs: arm aim, alternation, cocoon, round bands, first-person arm accepted (F23, D4).
2. F25: Shift+Z never reaches the game; D5 added C, D6 removed Z (v210).
3. F27: X tap path has no per-player code; user confirmed the friend owned the power.
4. D7/F29: temporary [WebX] warns added (v212); F28 comment fixed.
5. F30/D8: C swing edge aim (WebClient edgeAim), saved v231.

## Next action
1. Ask the user for a Team Test: friend in the arena taps X at a player with F9 open (Client tab); the user checks the Server tab. Ask them to copy every line starting [WebX] and say whether C worked for the friend.
2. Read the trace with methods.md "Read the [WebX] trace" and fix the gate it names.
3. Remove all [WebX] warns and whyNot, compile-check, save.
4. Retest: aim C into the sky just past a roof or wall edge: the web should catch that edge; aiming at open sky with nothing within 30 deg does nothing. Friend's X wraps; C swings while sprinting; Z does nothing; releasing C drops both arms (F17).

## Read first
- jobs/2026-12-02-web-shooter-polish-14/findings.md (F21, F27, F29, F30)
- jobs/2026-12-02-web-shooter-polish-14/methods.md ("Read the [WebX] trace" only)

## Leads to re-check
- F27: the [WebX] trace output from the friend's retest decides the cause.
- F29: confirm with script_grep "WebX" that the 6 warns + whyNot are still in v212 before the retest.
- F30: playtest feel not checked; user retest decides whether 30 deg is too wide or narrow (EDGE_MAX in WebClient).

## Results to reuse
- F21 code map (v212). F27 gate list. F29 trace and how to read it (methods.md).

## Waiting on me
- User: two-player retest with F9 open and the [WebX] lines copied back; did C work for the friend; does C catch edges when aimed into the sky.

## Don't redo
Everything accepted in Status. F25 tracing. D5/D6. F30 edgeAim build and Edit math check. F27 code reads of tap/hold paths client and server, and the grep for other X binds (none).

## Gotchas
- In a playtest X/C do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- X held 0.3 s+ with no player near the crosshair does nothing (zip only pulls bodies).
- script_read / execute_luau Edit fail while Studio is in Play; ask the user to stop the playtest.
- script_read range needs end_line_one_indexed_inclusive.
- execute_luau returns only the first value: return one formatted string.
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, regex like `$)`, or arguments starting with `/`. Python is not installed.
- A fresh chat on resume is ~50% context full; one unit of work per chat. Read WebClient in ranges only.

## Studio/Blender state
- Place saved in Studio: yes, v231 (Team Create). Studio is in Edit.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes, including the temporary [WebX] trace.

## Queue
None.

## Chain so far
- Started by session 94c94ef7-7e59-45b2-bed6-a0a9d7919128 at 2026-12-02 20:07 (carried over from jobs/2026-12-02-web-shooter-polish-13/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 20:08 by session 94c94ef7-7e59-45b2-bed6-a0a9d7919128
- Resumed by session 8286236f-c873-424b-90e5-68b5e03d85b8 at 2026-12-02 20:09
- Resumed by session 2515061f-abc2-46f9-9d55-240fa2092ace at 2026-12-03 20:00 (new request F30, not a resume of the retest)
- Hand-off #2 saved 2026-12-03 20:04 by session 2515061f-abc2-46f9-9d55-240fa2092ace
- Resumed by session ad533145-5609-43c2-8c02-3d2748860aa1 at 2026-12-03 20:05
- Closed 2026-12-03 20:10 by session ad533145-5609-43c2-8c02-3d2748860aa1 (user request; F27 open)
