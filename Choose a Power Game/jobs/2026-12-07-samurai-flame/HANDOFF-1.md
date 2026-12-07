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
Interview done (D1-D4). Nothing built in Studio yet.

## Route so far
1. Read lessons, design-philosophy, samurai-8 HANDOFF + F17/F18 (F1).
2. Owner interview answered: E toggle, 20 s drain, +30%, 3 s burn, layered fire arc (D1-D4).

## Next action
Research how flung fire looks (web search: flame trail spreading, torch swung through air) and write it as F2. Then list_roblox_studios, read ServerScriptService.Samurai, SamuraiClient and the SetAblaze burn code (script_grep "Ablaze"), and write a short build plan in findings (server: E toggle msg, drain via stamina attributes, damage x1.3, burn; client: blade flame emitters, layered trail, shed tongues). Build server first, check in Edit, then client.

## Read first
1. This file. 2. findings.md D1-D4. 3. jobs/2026-12-06-samurai-8/findings.md F17, F18 (server messages, client structure). 4. docs/power-standards.md sections 3-5 by line range (grep "^## ").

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
- Resumed by session 51a8ad8e-f382-4b2b-8a89-c7cbeb79e5c8 at 2026-12-07 15:17
