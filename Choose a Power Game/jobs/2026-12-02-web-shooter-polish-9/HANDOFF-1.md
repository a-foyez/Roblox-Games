# Hand-off: web-shooter polish 9 (first-person arm look; stuck left arm fixed)

## Goal
You must patch the existing script with these EXACT technical implementations. Do not take shortcuts:
1. Fix the "Metal Stick" Cocoon (Visual Overhaul) [clone body parts, weld, 1.1x, Neon white 0.6 transparency, web Texture on all faces, Debris after 3 s]
2. Force Procedural Arm Animation (CFrame Math) [arm points at the target via the RightShoulder C0 in RenderStepped, lerp back after]
3. Slim Down the Web-Shooter Model [cuff ~1.05x the RightLowerArm, plates and nozzle no thicker than 0.05 studs]
Source: user message (pasted spec), 2026-12-02 ~16:30. Bracketed parts are summaries of the full spec in that message. Carried over from jobs/2026-12-02-web-shooter-polish-8/ (and -7/, -6/, -5/, -4/, -3/, -2/, -polish/).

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
Cocoon, Z alternation, bands, wrist position accepted; first-person web lines work. Stuck left arm fixed (F17, v204, not retested). First-person arm: camera ruled out (F19); in-play trace F20 suggests the arm does show after X but points straight down the view, so you see the band's round end up close ("glitchy"); not yet proven that WebClient writes LTM 0 in a real fire. No code changed since v204.

## Route so far
1. Old jobs: arm aim, Z alternation, cocoon, round bands, fixed-C0 welds all accepted (polish-7).
2. First-person beams moved out of the character (works); arm un-hide step at Camera+1 added (F21).
3. Stuck left arm: both arm timers reset (F17).
4. Camera/engine ruled out (F19).
5. Real fire traced in play (F20): capture shows the band end-on; separate logger saw LTM 1 (fire unconfirmed).

## Next action
1. Run methods "Trace first-person arms in play" with a temporary print inside WebArmsFirstPerson, to settle F20: does `on` go true and LTM 0 stick on a real X/Z fire.
2. If it does (arm shows, end-on): fix the look, not the hiding. In first person, aim the posed arm at a point offset down-right of the target (or blend the target toward the camera's right/down) so the forearm and gadget sit in the lower-right corner of the view instead of running along the view line; consider D2 (drop UpperArm from ARM). If it does not: fix why `on` is false. Remove the temp print, save the place.
3. Ask the user to retest: Z left and right (arm must drop after release), first person with Z and X (arm + gadget visible in lower corner while firing, hidden after, no flicker).
Explain any code in plain English.

## Read first
- jobs/2026-12-02-web-shooter-polish-9/findings.md
- jobs/2026-12-02-web-shooter-polish-9/methods.md (first section)

## Leads to re-check
- F20: whether WebArmsFirstPerson writes LTM 0 on a real fire (log inside WebClient).

## Results to reuse
- StarterPlayerScripts.WebClient: aimArm (142), blend/pointAt (175-197), ARM + setArm (208), WebArmsFirstPerson (226), PreSimulation pose loop (244), endSwing (320), startSwing (353), zip (427), webWrap (450), WebSwingCam (528).
- ReplicatedStorage.WebFx.line: beams parented to workspace.WebFxLocal (works in first person).

## Waiting on me
None

## Don't redo
Arm aim, Z alternation, cocoon, round-default bands, fixed-C0 gadget welds, first-person beams (all accepted). Camera/PlayerModule hypothesis (ruled out, F19).

## Gotchas
- In a playtest Z/X do nothing in the lobby unless the player has attribute InTestArena = true (CanFight).
- A logger bound separately can't see WebClient's local `poses`; log inside WebClient.
- The stay-in-project hook blocks Bash commands containing `../`, backslash line continuations, or arguments starting with `/`. Python is not installed.
- A fresh chat on resume is already ~50% context full; one unit of work per chat. Read WebClient (886 lines) in ranges only.
- execute_luau returns only the first value; script_read needs a line range; script_grep uses Luau patterns (no `|`).

## Studio/Blender state
- Place saved in Studio: yes, v204 (no edits since). Studio in Edit mode, playtest stopped.
- Rojo in sync: not used
- .blend files: none touched
- Only in Studio (not in this folder): all script and model changes.

## Queue
None

## Chain so far
- Started by session 587d2a6f-a5a3-4c69-96a6-d2e66ad0bf6f at 2026-12-02 18:58 (carried over from jobs/2026-12-02-web-shooter-polish-8/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-02 19:00 by session 587d2a6f-a5a3-4c69-96a6-d2e66ad0bf6f
- Resumed by session b4579adb-7612-4188-bb9c-bc6849aee05a at 2026-12-02 18:54
