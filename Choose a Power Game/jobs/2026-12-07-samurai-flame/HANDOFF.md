# Hand-off: Samurai flame mode

## Goal
"I want the Samurai ability we added yesterday to have a flame ability, inspired by demon slayer. When you activate, pressing E if thats best, then it activates the flame while slowly draining your stamina. The attacks while this is active should do more damage and give a temporary burning effect on the person thats hit with it. The trail while this is active should be similar in real life when you fling flame around, where it has a cool sortof spreading effect, do some research if need be to get it right.

the flame animations should be very dynamic and look cool. ive added a reference photo for how the flame should look on the sword when it is active."
Reference photo (summarised): "Roblox Katana - Flame Effect Schematic", "Demon Slayer inspired parallel flame effect". Same katana (blade ~3.2 studs, hilt ~1.1, total ~4.5). Flames run along the whole blade, layered orange/red outer tongues with yellow-white cores, licking back toward the guard (flowing off the blade like it is moving tip-first), thicker toward the tip, small ember sparks floating off; no flame on guard or hilt.
Source: user message + attached image, 2026-12-07 15:05

## Done when
E toggles flame mode on the Samurai; stamina drains slowly while on; slashes/lunge deal more damage and apply a temporary burn; flaming trail with a real-fire spreading look; flame on the blade matching the reference; owner playtested and happy.
Source: proposed by session 91c6d77c from the goal, 2026-12-07 15:10 (not yet confirmed by owner)

## Don'ts
"follow the design methodology" (docs/design-philosophy.md + docs/power-standards.md: interview with numbered questions + lettered options before VFX). No nerfs unless asked.
Source: samurai job Don'ts (user 2026-12-06), carried over

## Status
Closed at hand-off #3, continued in jobs/2026-12-07-samurai-flame-2/

## Route so far
1. Read lessons, design-philosophy, samurai-8 HANDOFF + F17/F18 (F1).
2. Owner interview answered: E toggle, 20 s drain, +30%, 3 s burn, layered fire arc (D1-D4).
3. Researched flung fire (F2), mapped Samurai/SetAblaze/WebClient code by line (F3), wrote the build plan (F4).

## Next action
Build the server half of F4: CombatConfig.SAMURAI flame/burn numbers + asserts (grep the asserts first, lessons 40/97), then ServerScriptService.Samurai flame toggle, drain, x1.3 and burn loop (read SetAblaze lines 50-170 for the drain/stop pattern first). loadstring-check, require a clone in Edit to check numbers, save. Then the client half (E key, blade flame, layered trail, shed tongues, burning bodies), then ask the owner to playtest.

## Read first
1. This file. 2. findings.md F2-F4 and D1-D4. 3. docs/lessons.md lines 40, 42, 76, 81, 96-99. 4. docs/power-standards.md lines 57-66, 93-99, 142-151 (config, drain, use gate, toggles) and 201-257 (VFX).

## Leads to re-check
None

## Results to reuse
- Samurai live pieces: ServerScriptService.Samurai, StarterPlayerScripts.SamuraiClient, CombatConfig.SAMURAI, Registry Samurai (samurai-8 F17, F18).
- Prior idea from samurai-8 Status: reuse SetAblaze burn and WebClient E handling.

## Waiting on me
None

## Don't redo
The interview (D1-D4): do not re-ask.

## Gotchas
- Lessons 99: blade trails FaceCamera off, LightEmission well under 1.
- Lessons 27: particles don't show in MCP captures; owner must judge in playtest.

## Studio/Blender state
- Place saved in Studio: yes, v457 (unchanged by this job)
- Rojo in sync: not used
- .blend files: none for this job
- Only in Studio (not in this folder): None from this job

## Queue
None

## Chain so far
- Started by session 91c6d77c-a083-462f-abdb-2ffa0f411b62 at 2026-12-07 15:10
- Hand-off #1 saved 2026-12-07 15:16 by session 91c6d77c-a083-462f-abdb-2ffa0f411b62
- Resumed by session 51a8ad8e-f382-4b2b-8a89-c7cbeb79e5c8 at 2026-12-07 15:16
- Hand-off #2 saved 2026-12-07 15:17 by session 51a8ad8e-f382-4b2b-8a89-c7cbeb79e5c8
- Resumed by session ae47a0e8-397b-4074-b43e-eda33a662406 at 2026-12-07 15:27
- Closed, continued in jobs/2026-12-07-samurai-flame-2/
