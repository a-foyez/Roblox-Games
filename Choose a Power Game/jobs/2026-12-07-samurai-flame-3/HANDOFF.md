# Hand-off: Samurai flame mode (3)

## Goal
"I want the Samurai ability we added yesterday to have a flame ability, inspired by demon slayer. When you activate, pressing E if thats best, then it activates the flame while slowly draining your stamina. The attacks while this is active should do more damage and give a temporary burning effect on the person thats hit with it. The trail while this is active should be similar in real life when you fling flame around, where it has a cool sortof spreading effect, do some research if need be to get it right.

the flame animations should be very dynamic and look cool. ive added a reference photo for how the flame should look on the sword when it is active."
Reference photo (summarised): "Roblox Katana - Flame Effect Schematic", "Demon Slayer inspired parallel flame effect". Same katana (blade ~3.2 studs, hilt ~1.1, total ~4.5). Flames run along the whole blade, layered orange/red outer tongues with yellow-white cores, licking back toward the guard (flowing off the blade like it is moving tip-first), thicker toward the tip, small ember sparks floating off; no flame on guard or hilt.
Correction (owner playtest, 2026-12-07 16:05): "i want it to be like the reference photo, sortof cartoony flames like in Demon Slayer" and like the other power's (Set Ablaze) flame, not "a red smoke effect".
Source: user message + attached image, 2026-12-07 15:05; correction 2026-12-07 16:05

## Done when
E toggles flame mode on the Samurai; stamina drains slowly while on; slashes/lunge deal more damage and apply a temporary burn; flaming trail with a real-fire spreading look; flame on the blade matching the reference; owner playtested and happy.
Source: proposed by session 91c6d77c from the goal, 2026-12-07 15:10 (not yet confirmed by owner)

## Don'ts
"follow the design methodology" (docs/design-philosophy.md + docs/power-standards.md: interview with numbered questions + lettered options before VFX). No nerfs unless asked. No smoke-texture particle flames (lessons, last line).
Source: samurai job Don'ts (user 2026-12-06), carried over; owner playtest 2026-12-07 16:05

## Status
Closed at hand-off #3, continued in jobs/2026-12-07-samurai-flame-4/

## Route so far
1. jobs/2026-12-07-samurai-flame/: interview D1-D4, flung-fire research F2, code map F3.
2. jobs/2026-12-07-samurai-flame-2/: server half F5, client half F6 (particles), owner playtest, rebuild with flame meshes F7.
3. This folder: owner playtest 2, continuous blade fire + Set Ablaze-style burn F8.

## Next action
Read the owner's third playtest report. If the blade now reads as one flame, tune the swing trail next (shed puffs, ribbons; owner said it needs work once the blade is continuous). Numbers are all in F8/F7. If the owner is happy, close the job.

## Read first
1. This file. 2. findings.md F8, then F7 (D1-D4 only if needed). 3. SamuraiClient: grep poseTongue / shed / ignite / sheath / "bigger toward the tip" rather than reading it whole.

## Leads to re-check
- None (F7 just built; owner playtest is the check).

## Results to reuse
- Set Ablaze flame pieces: ReplicatedStorage.SetAblaze (F7). Flame state is attributes only: SamuraiFlame (owner character), SamuraiBurnUntil (victim, server time).
- Samurai live pieces: ServerScriptService.Samurai, StarterPlayerScripts.SamuraiClient, CombatConfig.SAMURAI, Registry Samurai.

## Waiting on me
Owner's third playtest: does the blade fire read as one continuous flame; does the long sheath flame sit on the blade or wobble off it; is the burning target (big torso flame, limb flames, darkened body) a good toned-down Set Ablaze.

## Don't redo
The interview (D1-D4), the server half (F5), the mesh rebuild (F7), the continuity/burn pass (F8).

## Gotchas
- Flame meshes DO show in MCP screen captures (particles don't), so a capture can check the blade look in Play if needed.
- Lessons 99: blade trails FaceCamera off, LightEmission well under 1.
- Flame chain passes the 70 DPS cap on purpose (owner pick D2); don't "fix" it.
- Burning bodies are found only through landed-hit broadcasts, so a burn set some other way won't show.

## Studio/Blender state
- Place saved in Studio: yes, v477 (F8)
- Rojo in sync: not used
- .blend files: none for this job
- Only in Studio (not in this folder): CombatConfig.SAMURAI flame/burn fields, ServerScriptService.Samurai flame code, SamuraiClient flame code, Registry Samurai Description

## Queue
None

## Chain so far
- Started by session 310eca75-7632-4774-a510-9e52cf4a14d8 at 2026-12-07 16:31 (continues jobs/2026-12-07-samurai-flame-2/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-07 16:33 by session 310eca75-7632-4774-a510-9e52cf4a14d8
- Resumed by session 8e3a7841-65f4-456e-a9a9-342ec2860bd7 at 2026-12-07 16:38
- Hand-off #2 saved 2026-12-07 16:55 by session 8e3a7841-65f4-456e-a9a9-342ec2860bd7
- Resumed by session 826d114c-5429-484a-af20-e0de70f530d2 at 2026-12-07 16:57
- Closed, continued in jobs/2026-12-07-samurai-flame-4/
