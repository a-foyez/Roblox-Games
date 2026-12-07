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
Closed at hand-off #3, continued in jobs/2026-12-07-samurai-flame-3/

## Route so far
1. Previous job jobs/2026-12-07-samurai-flame/: interview D1-D4, flung-fire research F2, code map F3, plan F4.
2. Built the server half: CombatConfig flame/burn numbers + asserts, Samurai toggle/drain/x1.3/burn loop (F5).
3. Built the client half: E toggle, blade fire, flame trails + shed tongues, burning bodies, Registry text (F6).

## Next action
Read the owner's playtest report (asked at the end of hand-off #2) and tune SamuraiClient numbers from it (all sizes/rates/colours are in makeFlame and ignite, F6). If they're happy, close the job.

## Read first
1. This file. 2. findings.md F5, F6, D4. 3. docs/lessons.md lines 96-99. 4. SamuraiClient: grep makeFlame / ignite / "SamuraiFlame" rather than reading it whole.

## Leads to re-check
- None (F6 just built; owner playtest is the check).

## Results to reuse
- Server messages unchanged ("slash"/"lunge"/"stab"); flame state is attributes only: SamuraiFlame (owner character), SamuraiBurnUntil (victim, server time).
- Samurai live pieces: ServerScriptService.Samurai, StarterPlayerScripts.SamuraiClient, CombatConfig.SAMURAI, Registry Samurai.

## Waiting on me
Owner playtest of flame mode (steps in the hand-off #2 reply): blade flame look, flame trail, burning target, drain, damage.

## Don't redo
The interview (D1-D4), the server half (F5), the client half (F6).

## Gotchas
- Lessons 99: blade trails FaceCamera off, LightEmission well under 1.
- Lessons 27: particles don't show in MCP captures; owner must judge in playtest.
- Flame chain passes the 70 DPS cap on purpose (owner pick D2); don't "fix" it.
- Burning bodies are found only through landed-hit broadcasts (no workspace scan), so a burn set some other way won't show.

## Studio/Blender state
- Place saved in Studio: yes, v475 (both halves of flame mode)
- Rojo in sync: not used
- .blend files: none for this job
- Only in Studio (not in this folder): CombatConfig.SAMURAI flame/burn fields, ServerScriptService.Samurai flame code, SamuraiClient flame code, Registry Samurai Description

## Queue
None

## Chain so far
- Started by session ae47a0e8-397b-4074-b43e-eda33a662406 at 2026-12-07 15:28 (continues jobs/2026-12-07-samurai-flame/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-07 15:30 by session ae47a0e8-397b-4074-b43e-eda33a662406
- Resumed by session 2f75e1dd-5456-474d-bf40-3b56d2458282 at 2026-12-07 15:59
- Hand-off #2 saved 2026-12-07 16:12 by session 2f75e1dd-5456-474d-bf40-3b56d2458282
- Resumed by session 310eca75-7632-4774-a510-9e52cf4a14d8 at 2026-12-07 16:04
- Closed, continued in jobs/2026-12-07-samurai-flame-3/
