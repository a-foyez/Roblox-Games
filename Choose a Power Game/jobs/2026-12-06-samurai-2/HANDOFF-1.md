# Hand-off: Samurai power, part 2 (katana model + stance/attack animations)

## Goal
"I want you to create a Samurai ability for the game. You should create a sword following the attached schematic using blender. Then in Roblox, this is how it should work. The Player unsheaths the sword the first time they equip it, and at no other point during the round. The unsheath should look very cool and realistic, while also keeping it fairly quick. Then while the player is standing still, they should be in a sortof Ko Gasumi pose. they will hold the katana with two hands at all times besides unsheathing. Then when they run, it should mainly be with their legs and have their sword in a sortof guard position. Then there should be a few attacks that the player cycles through. A right to left slash, a left to right slash, and a up to down slash, maybe have a random cycle or make it look natural. then if the player is slightly out of range for these attacks, the player should do a sortof lunge and stabbing motion with the sword aiming to penetrate the player to deal damage. if anything is unclear ask, and follow the design methodology i fed you earlier"
Schematic (attached image, summarised): "Roblox Katana Weapon Schematic". Total length ~4.5 studs: blade ~3.2 studs, hilt ~1.1 studs. Parts: 1 Blade (Ha) curved steel, MeshPart/Wedge, sharp edge, gold habaki at the base; 2 Guard (Tsuba) dark bronze oval disc with cut-outs; 3 Hilt/Grip (Tsuka) navy wrap (tsuka-ito) with white diamond pattern, grey caps, kashira at the end; attachment points for hand/grip on the hilt; 4 Sheath (Saya) near-black, slightly curved, two navy bands near the mouth.
Source: user message, 2026-12-06 ~20:20 (carried from jobs/2026-12-06-samurai/)

## Done when
katana + saya built in Blender per schematic and imported; Samurai power in Registry/CombatConfig/server/client; first-equip unsheath, Ko-Gasumi idle, guard run, cycling R-L / L-R / overhead slashes, lunge-stab when target slightly out of slash range; play-tested by the user vs dummies.
Source: proposed by session fca4f1c6 2026-12-06 20:33; confirmed by owner "Approve P1", 2026-12-06 20:43 (D9)

## Don'ts
"follow the design methodology i fed you earlier" (docs/design-philosophy.md + docs/power-standards.md; interview with numbered questions + lettered options before modelling). No nerfs (NerfsPending = true) unless asked.
Source: user message 2026-12-06; power-standards 5

## Status
Design P1 approved (D9). Build step 1 (katana model in Blender) not started; nothing changed in Studio or Blender.

## Route so far
1. Part 1 (jobs/2026-12-06-samurai/): docs read (F1-F7), owner interview D1-D8, design P1 written.
2. Owner approved P1 and Done when (D9).
3. Found the battle-axe build script to copy as the katana build template (F8).

## Next action
Build step 1: follow methods.md steps 0-1: copy the battle-axe script to assets/build-katana.py, replace build_axe() with the katana (blade 3.2 + hilt 1.1 = 4.5 studs, gold habaki, bronze tsuba with cut-outs, navy tsuka with white diamonds, grey caps/kashira) and the saya (near-black, curved, two navy bands), 15-20 zones, run it in Blender, render 3/4 front, side, close-up and the figure view, send the renders to the owner for approval.

## Read first
1. This file. 2. findings.md (F6, F8, design P1). 3. methods.md. 4. reference/models/assets/battle-axe/build-battle-axe.py. 5. docs/design-philosophy.md lines 15-40 only if F6 isn't enough. 6. docs/power-standards.md section 6 is already summarised in F6/F8; sections 1-4 only when scripting.

## Leads to re-check
None.

## Results to reuse
- Design P1 and D1-D9 in findings.md.
- Build template F8. Style references in Studio: ReplicatedStorage.Guardian.Sword_* (F4).

## Waiting on me
None (P1 approved). Next owner check: katana renders.

## Don't redo
Reading the docs (summary in findings F1-F8). The owner interview (D1-D8). P1 approval (D9).

## Gotchas
- Animations are not Animation assets: clips are baked in Blender (reference/animations/build_moves.py, pack_moves.js) into ReplicatedStorage.MoveAnims; procedural Transform writes in PreSimulation (lessons). Two-hand grip needs both arms posed every clip.
- The battle-axe script's HERE path is another PC's: change it before running or the save/render fails.
- System clock on this PC reads earlier than some part-1 times; use `date` for log times.
- Context fills fast: power-standards.md is 40 KB; read only the sections listed.

## Studio/Blender state
- Place saved in Studio: not touched this chat
- Rojo in sync: not used
- .blend files: none yet (Blender open with the default scene only)
- Only in Studio (not in this folder): None from this job

## Queue
None

## Chain so far
- Started by session bbdc1891-9226-4e4c-943d-ae2fd633a786 at 2026-12-06 20:43 (continues jobs/2026-12-06-samurai/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 20:45 by session bbdc1891-9226-4e4c-943d-ae2fd633a786
- Resumed by session d9f53a96-629c-4014-a61b-e6fd248db8f3 at 2026-12-06 20:44
