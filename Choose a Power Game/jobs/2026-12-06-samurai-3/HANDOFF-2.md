# Hand-off: Samurai power, part 3 (stance/attack clips, server, client)

## Goal
"I want you to create a Samurai ability for the game. You should create a sword following the attached schematic using blender. Then in Roblox, this is how it should work. The Player unsheaths the sword the first time they equip it, and at no other point during the round. The unsheath should look very cool and realistic, while also keeping it fairly quick. Then while the player is standing still, they should be in a sortof Ko Gasumi pose. they will hold the katana with two hands at all times besides unsheathing. Then when they run, it should mainly be with their legs and have their sword in a sortof guard position. Then there should be a few attacks that the player cycles through. A right to left slash, a left to right slash, and a up to down slash, maybe have a random cycle or make it look natural. then if the player is slightly out of range for these attacks, the player should do a sortof lunge and stabbing motion with the sword aiming to penetrate the player to deal damage. if anything is unclear ask, and follow the design methodology i fed you earlier"
Schematic (attached image, summarised): "Roblox Katana Weapon Schematic". Total length ~4.5 studs: blade ~3.2 studs, hilt ~1.1 studs. Parts: 1 Blade (Ha) curved steel, MeshPart/Wedge, sharp edge, gold habaki at the base; 2 Guard (Tsuba) dark bronze oval disc with cut-outs; 3 Hilt/Grip (Tsuka) navy wrap (tsuka-ito) with white diamond pattern, grey caps, kashira at the end; attachment points for hand/grip on the hilt; 4 Sheath (Saya) near-black, slightly curved, two navy bands near the mouth.
Source: user message, 2026-12-06 ~20:20 (carried from jobs/2026-12-06-samurai/ and jobs/2026-12-06-samurai-2/)

## Done when
katana + saya built in Blender per schematic and imported; Samurai power in Registry/CombatConfig/server/client; first-equip unsheath, Ko-Gasumi idle, guard run, cycling R-L / L-R / overhead slashes, lunge-stab when target slightly out of slash range; play-tested by the user vs dummies.
Source: proposed by session fca4f1c6 2026-12-06 20:33; confirmed by owner "Approve P1", 2026-12-06 20:43 (D9)

## Don'ts
"follow the design methodology i fed you earlier" (docs/design-philosophy.md + docs/power-standards.md; interview with numbered questions + lettered options before modelling). No nerfs (NerfsPending = true) unless asked.
Source: user message 2026-12-06; power-standards 5

## Status
Build step 1 done: katana + saya built (F9), approved (D10), uploaded once each and in ReplicatedStorage with colours/yaw repaired, place saved v445 (F10). Step 2 (clips): pipeline read and planned (F11, methods.md "Clip pipeline"); no clip keyed yet.

## Route so far
1. Part 1 (jobs/2026-12-06-samurai/): docs read (F1-F7), interview D1-D8, design P1, approved D9.
2. Part 2 (jobs/2026-12-06-samurai-2/): katana built by script (F8, F9), renders approved and FBX exported (D10), Open Cloud upload chosen (D11), uploaded/inserted/repaired (F10).
3. Part 3: clip pipeline read; plan = separate Samurai bake script, append to live MoveAnims (F11).

## Next action
Build step 2, following methods.md "Clip pipeline" steps 8 then 7: (a) script_read the live ReplicatedStorage.MoveAnims header + one clip (format) and reference/moves/BattleDanceClient.client.luau (prop weld + MoveFx calls); note both in methods. (b) Write jobs/2026-12-06-samurai-3/assets/build-samurai-clips.py: rig + KatanaProxy, a small two-hand solver, the 7 clips (SamuraiDraw, SamuraiIdle loop, SamuraiRun loop UPPER, SamuraiSlashRL, SamuraiSlashLR, SamuraiOverhead ~33 f, SamuraiLunge ~42 f), still renders, bake to assets/samurai-clips.luau. (c) Check renders by eye, show the owner a contact sheet before putting clips in Studio. Do not read build_moves.py again beyond the line numbers in methods. Optional owner question at a natural stop: keep the models as packages or unlink them (F10).

## Read first
1. This file. 2. findings.md (F10, F11, design P1). 3. methods.md "Clip pipeline" only.

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed.
- jobs/2026-12-06-samurai-2/assets/: build-katana.py, katana.blend, export/ (Katana.fbx, Saya.fbx, Katana-layout.json), renders/.
- Design P1, D1-D11, F1-F10 in findings.md.

## Waiting on me
None.

## Don't redo
Docs, interview, P1 approval, the katana build, the upload/insert/repair (F10). Upload folder approval is done (assets/export of samurai-2).

## Gotchas
- Animations are not Animation assets: clips are baked in Blender into ReplicatedStorage.MoveAnims; procedural Transform writes in PreSimulation (lessons). Two-hand grip needs both arms posed every clip.
- A fresh chat starts near 50% context: finish a whole step before handing off (lessons).
- Studio MCP id changes per Studio restart: run list_roblox_studios first.
- The stay-in-project hook blocks `node -e` scripts with regex escapes: use Write/Edit for rewrites. Use `date` for log times.

## Studio/Blender state
- Place saved in Studio: yes, version 445 (Team Create), with ReplicatedStorage.SamuraiKatana + SamuraiSaya
- Rojo in sync: not used
- .blend files: jobs/2026-12-06-samurai-2/assets/katana.blend saved; FBX exported and uploaded
- Only in Studio (not in this folder): the colour/yaw repairs on the two package copies (recipe in F10)

## Queue
None

## Chain so far
- Started by session 5f533bfc-2ccb-4c30-ad36-206416e011c6 at 2026-12-06 21:00 (continues jobs/2026-12-06-samurai-2/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 21:00 by session 5f533bfc-2ccb-4c30-ad36-206416e011c6
- Resumed by session 781ebdf6-a399-4a80-b2d8-0cbf887879a9 at 2026-12-06 21:01
- Hand-off #2 saved 2026-12-06 21:04 by session 781ebdf6-a399-4a80-b2d8-0cbf887879a9
- Resumed by session 4626f990-57f1-4e35-ba2c-994693e5d5e4 at 2026-12-06 21:05
