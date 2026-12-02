# Hand-off: web-shooter polish 10 (first-person arm hidden by layered clothing: write fix D4 next)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-9/ (and -8/ to -2/, -polish/).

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
Closed at hand-off #3, continued in jobs/2026-12-02-web-shooter-polish-11/

Cocoon, Z alternation, bands, wrist position accepted; first-person web lines work. Stuck left arm fixed (F17, not yet retested). First-person arm offset (F22, v205) retested: "Arm does not show, only gadget" (user 2026-12-02 ~19:03). Root cause found (F23): the avatar's layered-clothing sweater culls the arm skin, so hiding the sweater hides the arm. Fix D4 is planned but NOT written (Studio was in Play).

## Route so far
1. Old jobs: arm aim, Z alternation, cocoon, round bands, fixed-C0 welds all accepted.
2. First-person beams moved out of the character (works); arm un-hide at Camera+1 (F21).
3. Stuck left arm: both arm timers reset (F17).
4. Camera ruled out (F19); un-hide works, the problem was the end-on look (F20).
5. First person aims the arm ~33 deg down and out (F22, D3), v205. Retest: arm still hidden.
6. Live play measure: arm LTM is 0 but the sweater (WrapLayer) culls its skin (F23). Fix D4 planned.

## Next action
1. Stop the playtest if one is running (ask the user first: it is theirs). In Edit, change setArm in WebClient (~line 209): after the names loop, also set LocalTransparencyModifier = v on every Accessory's Handle in char that has a WrapLayer child (D4). Compile-check (loadstring). Save the place.
2. Ask the user to retest (Play, test arena, same avatar with the sweater): (a) first person (zoom all the way in), X tap, X hold and Z: the firing arm with its sleeve and gadget in the lower corner on that side while firing, hidden again after, no flicker; (b) Z swing left and right, release: both arms drop back (F17); (c) third person unchanged. Report: arm visible yes/no, does the sweater body block the view, too low/high/far in, anything glitchy.
3. Tune from the answer: fpAim numbers 0.55 (down) and 0.35 (out); if the garment body blocks the view, consider D2. Save the place after.
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-10/findings.md

## Leads to re-check
None

## Results to reuse
- StarterPlayerScripts.WebClient: setArm (209-224), WebArmsFirstPerson (226-241), fpAim (~245), PreSimulation pose loop (~268), others in F21.
- methods.md: in-play trace and Edit gadget-fit steps.

## Waiting on me
None

## Don't redo
Arm aim, Z alternation, cocoon, round-default bands, fixed-C0 gadget welds, first-person beams (all accepted). Camera hypothesis (ruled out, F19). Tracing the un-hide (works, F20). Finding why the arm hides in first person (layered clothing, F23).

## Gotchas
- In a playtest Z/X do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- A logger bound separately can't see WebClient's local `poses`; log inside WebClient.
- The stay-in-project hook blocks Bash commands containing `../`, backslash continuations, or arguments starting with `/`. Python is not installed.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient in ranges only.
- script_read with a range needs `end_line_one_indexed_inclusive`; execute_luau returns only the first value; script_grep uses Luau patterns.

## Studio/Blender state
- Place saved in Studio: yes, v205 (fpAim added); no script change since. At hand-off the user's playtest was running (Play mode); the only change made in it was a temporary 8 s sweater-hide test in the client, which has ended and is discarded when play stops.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session 3f747173-3ee0-426a-824f-110a670cc194 at 2026-12-02 18:57 (carried over from jobs/2026-12-02-web-shooter-polish-9/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 18:58 by session 3f747173-3ee0-426a-824f-110a670cc194
- Resumed by session 927e65c9-4e74-418a-9c1a-5a5c2e4a4a15 at 2026-12-02 19:00
- Hand-off #2 saved 2026-12-02 19:07 by session 927e65c9-4e74-418a-9c1a-5a5c2e4a4a15
- Resumed by session 443bd24b-7b1c-48aa-81ad-9da7072330bd at 2026-12-02 19:08
- Closed, continued in jobs/2026-12-02-web-shooter-polish-11/
