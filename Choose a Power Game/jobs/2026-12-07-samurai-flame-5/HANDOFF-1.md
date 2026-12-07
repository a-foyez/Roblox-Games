# Hand-off: Samurai flame mode (5)

## Goal
"I want the Samurai ability we added yesterday to have a flame ability, inspired by demon slayer. When you activate, pressing E if thats best, then it activates the flame while slowly draining your stamina. The attacks while this is active should do more damage and give a temporary burning effect on the person thats hit with it. The trail while this is active should be similar in real life when you fling flame around, where it has a cool sortof spreading effect, do some research if need be to get it right.

the flame animations should be very dynamic and look cool. ive added a reference photo for how the flame should look on the sword when it is active."
Reference photo (summarised): "Roblox Katana - Flame Effect Schematic", "Demon Slayer inspired parallel flame effect". Same katana (blade ~3.2 studs, hilt ~1.1, total ~4.5). Flames run along the whole blade, layered orange/red outer tongues with yellow-white cores, licking back toward the guard (flowing off the blade like it is moving tip-first), thicker toward the tip, small ember sparks floating off; no flame on guard or hilt.
Correction (owner playtest, 2026-12-07 16:05): "i want it to be like the reference photo, sortof cartoony flames like in Demon Slayer" and like the other power's (Set Ablaze) flame, not "a red smoke effect".
Correction (owner playtest 3, 2026-12-07 16:57): flames should "go up", not "point to the player"; "maybe make the flame reduce slightly near the tip so it still looks like a sharp sword aswell".
Correction (owner playtest 5, 2026-12-07 17:31): by wider "i meant along the blade", "so that the flame looked more continuous".
Source: user message + attached image, 2026-12-07 15:05; corrections 2026-12-07 16:05, 16:57 and 17:31

## Done when
E toggles flame mode on the Samurai; stamina drains slowly while on; slashes/lunge deal more damage and apply a temporary burn; flaming trail with a real-fire spreading look; flame on the blade matching the reference; owner playtested and happy.
Source: proposed by session 91c6d77c from the goal, 2026-12-07 15:10 (not yet confirmed by owner)

## Don'ts
"follow the design methodology" (docs/design-philosophy.md + docs/power-standards.md: interview with numbered questions + lettered options before VFX). No nerfs unless asked. No smoke-texture particle flames (lessons, fire VFX line).
Source: samurai job Don'ts (user 2026-12-06), carried over; owner playtest 2026-12-07 16:05

## Status
Flame mode works; burn level accepted; swings keep the flame on the blade (playtest 5). Owner playtest 5: flames "still slightly floating", the core flame poked in and out of the tip, wanted width along the blade only. Built F11 (stretch along the blade, deeper sink, fixed-length core flame), place v482. Waiting on the owner's sixth playtest.

## Route so far
1. jobs/2026-12-07-samurai-flame/: interview D1-D4, flung-fire research F2, code map F3.
2. jobs/2026-12-07-samurai-flame-2/: server half F5, client half F6, rebuild with flame meshes F7.
3. jobs/2026-12-07-samurai-flame-3/: continuity/burn pass F8, rising flames + tip taper F9.
4. jobs/2026-12-07-samurai-flame-4/: flame feet on the blade F10.
5. This job: tip poke fix + along-blade width F11.

## Next action
Read the owner's sixth playtest. If bases still float, take a Play capture (meshes show) and try sink toward 0.2, or move the spots onto the edge part (x ~0.05) instead of x=0. If it looks right, move on to the swing trail look, then ask the owner to confirm Done when.

## Read first
1. This file. 2. findings.md F11, then F10. 3. SamuraiClient: grep `stretch`, `sink`, `sheath` rather than reading it whole (poseTongue ~line 145, makeFlame ~173, flame on/off ~553).

## Leads to re-check
- None (F11 just built; owner playtest is the check).

## Results to reuse
- Set Ablaze flame pieces: ReplicatedStorage.SetAblaze (F7). Flame state is attributes only: SamuraiFlame (owner character), SamuraiBurnUntil (victim, server time).
- Samurai live pieces: ServerScriptService.Samurai, StarterPlayerScripts.SamuraiClient, CombatConfig.SAMURAI, Registry Samurai.

## Waiting on me
Owner's sixth playtest: is the core flame no longer poking out of the tip; do the flame bases sit on the blade now; is the fire wide and continuous along the blade without being fat across it.

## Don't redo
The interview (D1-D4), the server half (F5), the mesh rebuild (F7), the continuity/burn pass (F8), the rising/taper pass (F9), the feet pass (F10), the tip/width pass (F11). Burn level is accepted and swings keep the flame on the blade: don't retune them unasked.

## Gotchas
- Flame meshes DO show in MCP screen captures (particles don't), so a capture can check the blade look in Play if needed.
- Lessons: blade trails FaceCamera off, LightEmission well under 1; weapon flames must rise; widen along the blade only.
- Flame chain passes the 70 DPS cap on purpose (owner pick D2); don't "fix" it.
- Burning bodies are found only through landed-hit broadcasts, so a burn set some other way won't show.

## Studio/Blender state
- Place saved in Studio: yes, v482 (F11)
- Rojo in sync: not used
- .blend files: none for this job
- Only in Studio (not in this folder): CombatConfig.SAMURAI flame/burn fields, ServerScriptService.Samurai flame code, SamuraiClient flame code, Registry Samurai Description

## Queue
None

## Chain so far
- Started by session f81f0dd4-c01b-477b-9816-20d1409efa6c at 2026-12-07 17:42 (continues jobs/2026-12-07-samurai-flame-4/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-07 17:43 by session f81f0dd4-c01b-477b-9816-20d1409efa6c
- Resumed by session cd2834d3-3afc-4253-bb03-806101f262cd at 2026-12-07 17:05 (system clock; earlier than the save time above)
