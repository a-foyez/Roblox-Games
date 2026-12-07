# Hand-off: Samurai flame mode (6)

## Goal
"I want the Samurai ability we added yesterday to have a flame ability, inspired by demon slayer. When you activate, pressing E if thats best, then it activates the flame while slowly draining your stamina. The attacks while this is active should do more damage and give a temporary burning effect on the person thats hit with it. The trail while this is active should be similar in real life when you fling flame around, where it has a cool sortof spreading effect, do some research if need be to get it right.

the flame animations should be very dynamic and look cool. ive added a reference photo for how the flame should look on the sword when it is active."
Reference photo (summarised): "Roblox Katana - Flame Effect Schematic", "Demon Slayer inspired parallel flame effect". Same katana (blade ~3.2 studs, hilt ~1.1, total ~4.5). Flames run along the whole blade, layered orange/red outer tongues with yellow-white cores, licking back toward the guard (flowing off the blade like it is moving tip-first), thicker toward the tip, small ember sparks floating off; no flame on guard or hilt.
Correction (owner playtest, 2026-12-07 16:05): "i want it to be like the reference photo, sortof cartoony flames like in Demon Slayer" and like the other power's (Set Ablaze) flame, not "a red smoke effect".
Correction (owner playtest 3, 2026-12-07 16:57): flames should "go up", not "point to the player"; "maybe make the flame reduce slightly near the tip so it still looks like a sharp sword aswell".
Correction (owner playtest 5, 2026-12-07 17:31): by wider "i meant along the blade", "so that the flame looked more continuous".
Correction (owner playtest 6): "could you make sure the flame gets right to the tip aswell"; edge "looks very bright white" and "looks cluttered", "i wanted a nice continuous flame"; "it also looks abit fat looking head on"; "there should be an animation of the flame extending to the blade rather than randomly appearing, and the opposite way when the flame dissappears".
Correction (owner playtest 7): "the flame is still floating at the tip, look at the blender model again if you have to to make sure the flame goes along the blade. also tje bright white going off diagonal to the blade edge looks weird. i want the base of the flame to be parallel to the edge of the blade"
Source: user message + attached image, 2026-12-07 15:05; corrections 2026-12-07 16:05, 16:57, 17:31 playtest 6 (session cd2834d3, system clock 17:06) and playtest 7 (session 715fe1f7, 17:18)

## Done when
E toggles flame mode on the Samurai; stamina drains slowly while on; slashes/lunge deal more damage and apply a temporary burn; flaming trail with a real-fire spreading look; flame on the blade matching the reference; owner playtested and happy.
Source: proposed by session 91c6d77c from the goal, 2026-12-07 15:10 (not yet confirmed by owner)

## Don'ts
"follow the design methodology" (docs/design-philosophy.md + docs/power-standards.md: interview with numbered questions + lettered options before VFX). No nerfs unless asked. No smoke-texture particle flames (lessons, fire VFX line).
Source: samurai job Don'ts (user 2026-12-06), carried over; owner playtest 2026-12-07 16:05

## Status
Owner playtest 7: flame floated off the tip and the white core ran diagonal to the edge. Built F13 (anchors follow the curved blade measured from katana.blend; each flame base lies along the blade; core flame aims at the real tip), place v484. Waiting on the owner's eighth playtest.

## Route so far
1. jobs/2026-12-07-samurai-flame/: interview D1-D4, research F2, code map F3.
2. jobs/2026-12-07-samurai-flame-2/: server F5, client F6, flame meshes F7.
3. jobs/2026-12-07-samurai-flame-3/: F8, F9.
4. jobs/2026-12-07-samurai-flame-4/: F10.
5. jobs/2026-12-07-samurai-flame-5/: F11, F12, F13 (curved-blade anchors, bases along the blade).

## Next action
Read the owner's eighth playtest. If flames sit on the wrong side of the blade (e.g. under the spine), offset spots toward the edge using the F13 Blender numbers. If the bases look right but the fire leans oddly, restore a small lean toward the guard by rotating about Z inside poseTongue. If it looks right, move on to the swing trail look, then ask the owner to confirm Done when.

## Read first
1. This file. 2. findings.md F13, then F12. 3. SamuraiClient: grep bladeMid, sheathEnd, rise rather than reading it whole.

## Leads to re-check
- None (F12 just built; owner playtest is the check).

## Results to reuse
- Set Ablaze flame pieces: ReplicatedStorage.SetAblaze (F7). Flame state is attributes only: SamuraiFlame (owner character), SamuraiBurnUntil (victim, server time).
- Samurai live pieces: ServerScriptService.Samurai, StarterPlayerScripts.SamuraiClient, CombatConfig.SAMURAI, Registry Samurai.

## Waiting on me
Owner's eighth playtest: is the fire on the blade all the way to the tip; are the flame bases parallel to the edge; is the diagonal white gone.

## Don't redo
The curved-blade measurement (F13; numbers are in the MID_X table). The interview (D1-D4), the server half (F5), the mesh rebuild (F7), the continuity/burn pass (F8), the rising/taper pass (F9), the feet pass (F10), the tip/width pass (F11), the tip-reach/glare/thin/extend pass (F12). Burn level is accepted and swings keep the flame on the blade: don't retune them unasked.

## Gotchas
- Flame meshes DO show in MCP screen captures (particles don't), so a capture can check the blade look in Play if needed.
- Lessons: blade trails FaceCamera off, LightEmission well under 1; weapon flames must rise; widen along the blade only; only the innermost layer Neon.
- Flame chain passes the 70 DPS cap on purpose (owner pick D2); don't "fix" it.
- Burning bodies are found only through landed-hit broadcasts, so a burn set some other way won't show.
- The system clock in session cd2834d3 read earlier than the times logged by the session before it; times are as the clock gave them.

## Studio/Blender state
- Place saved in Studio: yes, v484 (F13)
- Rojo in sync: not used
- .blend files: none changed; katana.blend only read via library load (Blender scene untouched)
- Only in Studio (not in this folder): CombatConfig.SAMURAI flame/burn fields, ServerScriptService.Samurai flame code, SamuraiClient flame code, Registry Samurai Description

## Queue
None

## Chain so far
- Started by session 715fe1f7-0d51-4e5a-9213-cfce45752f46 at 2026-12-07 17:40 (continues jobs/2026-12-07-samurai-flame-5/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-07 17:42 by session 715fe1f7-0d51-4e5a-9213-cfce45752f46
