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
Closed at hand-off #3, continued in jobs/2026-12-06-samurai-3/ (step 1 done: katana + saya in ReplicatedStorage, F10).

## Route so far
1. Part 1 (jobs/2026-12-06-samurai/): docs read (F1-F7), owner interview D1-D8, design P1.
2. Owner approved P1 and Done when (D9).
3. Build template found (F8); assets/build-katana.py written and run; round 1 renders (F9, methods 0-3).

## Next action
Renders approved and FBX exported (D10). Get the meshes into Studio: ask the owner whether they import assets/export/Katana.fbx and Saya.fbx with Studio's 3D Importer themselves or want an Open Cloud upload (lessons: ask before any upload, record ids once). Then build step 2: the clips (F3, design P1 clip list).

## Read first
1. This file. 2. findings.md (F3, F6, F9, design P1). 3. methods.md. 4. assets/build-katana.py only if the owner asks for changes.

## Leads to re-check
None.

## Results to reuse
- Design P1, D1-D9 and F9 in findings.md.
- assets/build-katana.py, assets/katana.blend, assets/renders/round1-*.png.
- Style references in Studio: ReplicatedStorage.Guardian.Sword_* (F4).

## Waiting on me
None (renders approved, D10). Next owner question: how to import the FBX into Studio.

## Don't redo
Reading the docs (F1-F8). The owner interview (D1-D8). P1 approval (D9). The round-1 build (F9): rerun or tweak the script, don't rewrite it.

## Gotchas
- Animations are not Animation assets: clips are baked in Blender (reference/animations/build_moves.py, pack_moves.js) into ReplicatedStorage.MoveAnims; procedural Transform writes in PreSimulation (lessons). Two-hand grip needs both arms posed every clip.
- A fresh chat starts near 50% context, so the checkpoint fires at once: finish a whole step before handing off (lessons).
- The stay-in-project hook blocks `node -e` scripts containing regex escapes like `\\n`: use Write/Edit for file rewrites.
- System clock on this PC reads earlier than some part-1 times; use `date` for log times.

## Studio/Blender state
- Place saved in Studio: not touched this job
- Rojo in sync: not used
- .blend files: jobs/2026-12-06-samurai-2/assets/katana.blend saved (round 1); FBX + layout exported to assets/export/ (EXPORT = True, D10); not yet in Studio
- Only in Studio (not in this folder): None from this job

## Queue
None

## Chain so far
- Started by session bbdc1891-9226-4e4c-943d-ae2fd633a786 at 2026-12-06 20:43 (continues jobs/2026-12-06-samurai/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 20:45 by session bbdc1891-9226-4e4c-943d-ae2fd633a786
- Resumed by session d9f53a96-629c-4014-a61b-e6fd248db8f3 at 2026-12-06 20:44
- Hand-off #2 saved 2026-12-06 20:49 by session d9f53a96-629c-4014-a61b-e6fd248db8f3
- Resumed by session 5f533bfc-2ccb-4c30-ad36-206416e011c6 at 2026-12-06 20:51
- Closed, continued in jobs/2026-12-06-samurai-3/
