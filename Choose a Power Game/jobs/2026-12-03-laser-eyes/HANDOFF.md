# Hand-off: laser eyes adjustments

## Goal
for the game, the laser eyes need adjusting, these are the changes i want
15dps
the effect at the end of where the laser is hitting is basic sparkes. do a cooler flame effect.
in first person the laser should be visible, right now you can only see the effect at the end
theres a glitch in some of the maps (specifically tested in the moon map) where it doesnt target the way its intended, it randomly locks on a random part of the map no matter where your looking
Source: user message, 2026-12-03 21:30 (first message of session 7e3162f8-09b2-403b-bb00-d42e5472c326). Clarified later: "by 15dps i meant 15 damage per click", then picked "15 per hit, 10 hits/s" (2026-12-03 22:00).

## Done when
None stated by the user. Working definition: the user playtests and confirms all four changes.
Source: user message, 2026-12-03 21:30

## Don'ts
None stated.
Source: user message, 2026-12-03 21:30

## Status
Closed 2026-12-03 22:35 at the user's request ("close the job no need to handoff"). User confirmed all four changes work; later tweaks (first-person beam from top of screen, impact fire ~25% smaller) are in and saved by the user, not playtested.

## Route so far
1. Found the moon-map cause: the server's aim check rejected points far from the world origin (see findings: F1).
2. Fixed it: the check is now relative to the player's root (see findings: F1).
3. Flame impact and first-person beam rebuilt in LaserFx (see findings: F2, F3).
4. Damage set to 15 per tick after asking the user (see findings: F4, D1).

## Next action
Ask the user for playtest results (MoonBase aim, first-person beam lines, flame look, 15 numbers on dummies) and tune from what they report.

## Read first
1. jobs/2026-12-03-laser-eyes/findings.md

## Leads to re-check
None

## Results to reuse
- ServerScriptService.AbilityService: LASER_HIT = 15, aim check (msg - root.Position).Magnitude < 1000.
- ReplicatedStorage.LaserFx: workspace "LaserEyes" follower part, 4 flame emitters on "LaserImpact".

## Waiting on me
Playtest: hold E on MoonBase and sweep the camera; zoom to first person while firing; fire at floor/wall and judge flames; check dummies show 15.

## Don't redo
The four edits above; compile and Edit-mode Start/Update/Stop checks passed (methods.md).

## Gotchas
- ParticleEmitters don't show in MCP captures: the user must judge flames.
- First-person beam start is cam.CFrame * (0, 0.9, 0.2) (top of screen), not the head (F3).

## Studio/Blender state
- Place saved in Studio: yes, 2026-12-03 ~22:35 by the user (Ctrl+S after MCP save hit Roblox HTTP 500)
- Rojo in sync: not used
- .blend files: none
- Only in Studio (not in this folder): all script changes (AbilityService, LaserFx)

## Queue
None

## Chain so far
- Started by session 7e3162f8-09b2-403b-bb00-d42e5472c326 at 2026-12-03 21:30
- Hand-off #1 saved 2026-12-03 22:08 by session 7e3162f8-09b2-403b-bb00-d42e5472c326
- Resumed by session 2367a56f-080a-46e9-b42c-4c439ba0f58b at 2026-12-03 22:14
- Closed 2026-12-03 22:35 by session 2367a56f-080a-46e9-b42c-4c439ba0f58b (user request)
