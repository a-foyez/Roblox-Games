# Hand-off: Samurai flame mode (2)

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
Server half built and saved (F5, place v474). Client half (E key, blade flame, fire trail, burning bodies) not started. Not playtested.

## Route so far
1. Previous job jobs/2026-12-07-samurai-flame/: interview D1-D4, flung-fire research F2, code map F3, plan F4.
2. Built the server half: CombatConfig flame/burn numbers + asserts, Samurai toggle/drain/x1.3/burn loop (F5).

## Next action
Build the client half in StarterPlayerScripts.SamuraiClient per F4 (client plan) and D4: E key fires ("Samurai","flame") when Equipped == "Samurai" (pattern: WebClient 640-654); blade flame on any body with attr SamuraiFlame; layered fire trail + shed tongues on "slash"/"stab" while flaming; burning look on bodies with SamuraiBurnUntil > server time (reuse SetAblazeClient 225-330 pieces). loadstring-check, save, then ask the owner to playtest (particles don't show in MCP captures).

## Read first
1. This file. 2. findings.md F2-F5 and D4. 3. docs/lessons.md lines 96-99 (FaceCamera/LightEmission on trails). 4. docs/power-standards.md lines 201-257 (VFX). 5. SamuraiClient lines 38, 101-160, 240-330 only.

## Leads to re-check
- F5 line numbers in ServerScriptService.Samurai moved (code added); grep, don't trust F3 line numbers for that script.

## Results to reuse
- Server messages unchanged ("slash"/"lunge"/"stab"); flame state is attributes only: SamuraiFlame (owner character), SamuraiBurnUntil (victim, server time).
- Samurai live pieces: ServerScriptService.Samurai, StarterPlayerScripts.SamuraiClient, CombatConfig.SAMURAI, Registry Samurai.

## Waiting on me
None

## Don't redo
The interview (D1-D4) and the server half (F5).

## Gotchas
- Lessons 99: blade trails FaceCamera off, LightEmission well under 1.
- Lessons 27: particles don't show in MCP captures; owner must judge in playtest.
- Flame chain passes the 70 DPS cap on purpose (owner pick D2); don't "fix" it.
- Registry Description doesn't mention flame yet: update it with the client half.

## Studio/Blender state
- Place saved in Studio: yes, v474 (server half of flame mode)
- Rojo in sync: not used
- .blend files: none for this job
- Only in Studio (not in this folder): CombatConfig.SAMURAI flame/burn fields, ServerScriptService.Samurai flame code

## Queue
None

## Chain so far
- Started by session ae47a0e8-397b-4074-b43e-eda33a662406 at 2026-12-07 15:28 (continues jobs/2026-12-07-samurai-flame/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-07 15:30 by session ae47a0e8-397b-4074-b43e-eda33a662406
- Resumed by session 2f75e1dd-5456-474d-bf40-3b56d2458282 at 2026-12-07 15:59
