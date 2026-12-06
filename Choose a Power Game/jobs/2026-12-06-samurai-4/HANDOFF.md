# Hand-off: Samurai power, part 4 (clip script, server, client)

## Goal
"I want you to create a Samurai ability for the game. You should create a sword following the attached schematic using blender. Then in Roblox, this is how it should work. The Player unsheaths the sword the first time they equip it, and at no other point during the round. The unsheath should look very cool and realistic, while also keeping it fairly quick. Then while the player is standing still, they should be in a sortof Ko Gasumi pose. they will hold the katana with two hands at all times besides unsheathing. Then when they run, it should mainly be with their legs and have their sword in a sortof guard position. Then there should be a few attacks that the player cycles through. A right to left slash, a left to right slash, and a up to down slash, maybe have a random cycle or make it look natural. then if the player is slightly out of range for these attacks, the player should do a sortof lunge and stabbing motion with the sword aiming to penetrate the player to deal damage. if anything is unclear ask, and follow the design methodology i fed you earlier"
Schematic (attached image, summarised): "Roblox Katana Weapon Schematic". Total length ~4.5 studs: blade ~3.2 studs, hilt ~1.1 studs. Parts: 1 Blade (Ha) curved steel, MeshPart/Wedge, sharp edge, gold habaki at the base; 2 Guard (Tsuba) dark bronze oval disc with cut-outs; 3 Hilt/Grip (Tsuka) navy wrap (tsuka-ito) with white diamond pattern, grey caps, kashira at the end; attachment points for hand/grip on the hilt; 4 Sheath (Saya) near-black, slightly curved, two navy bands near the mouth.
Source: user message, 2026-12-06 ~20:20 (carried from jobs/2026-12-06-samurai/, -samurai-2/ and -samurai-3/)

## Done when
katana + saya built in Blender per schematic and imported; Samurai power in Registry/CombatConfig/server/client; first-equip unsheath, Ko-Gasumi idle, guard run, cycling R-L / L-R / overhead slashes, lunge-stab when target slightly out of slash range; play-tested by the user vs dummies.
Source: proposed by session fca4f1c6 2026-12-06 20:33; confirmed by owner "Approve P1", 2026-12-06 20:43 (D9)

## Don'ts
"follow the design methodology i fed you earlier" (docs/design-philosophy.md + docs/power-standards.md; interview with numbered questions + lettered options before modelling). No nerfs (NerfsPending = true) unless asked.
Source: user message 2026-12-06; power-standards 5

## Status
Closed at hand-off #3, continued in jobs/2026-12-06-samurai-5/
Build step 2 (clips) round 1 done: assets/build-samurai-clips.py written and run, contact sheet made and sent to the owner (F12). Left-hand reach misses on several keys still to tune. Nothing in Studio changed yet.

## Route so far
1. Part 1 (samurai/): docs, interview D1-D8, design P1 approved (D9).
2. Part 2 (samurai-2/): katana built (F8, F9), approved and exported (D10), uploaded and repaired in Studio (D11, F10).
3. Part 3 (samurai-3/): clip pipeline read (F11); methods 9-11.
4. This job: clip script round 1 written and run (F12, methods 12).

## Next action
Get the owner's reaction to assets/renders/clips-sheet.png (rows top to bottom: Draw, Idle, Run, SlashRL, SlashLR, Overhead, Lunge). Then tune the CLIPS key table in build-samurai-clips.py (methods 12 tuning ideas + owner notes) until no key is over 0.15 studs / 20 deg, rerun, Read the sheet, show the owner again. After their OK: splice into Studio (methods 13), then build step 3 (registry/config/server/client).

## Read first
1. This file. 2. findings.md F12. 3. methods.md items 11-13 of "Clip pipeline". 4. assets/renders/clips-sheet.png (Read it). In build-samurai-clips.py open only the CLIPS table (search "CLIPS = {").

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed. Weld to RightHand with C0 = CFrame.Angles(0,0,rad(90)) (methods 11).
- assets/build-samurai-clips.py (run: methods 12); samurai-clips.luau (bake, live format); samurai-priority.json (MoveFx PRIORITY); samurai-layout.json (saya frame from the Root joint); samurai-clips.blend; renders/.
- Live MoveAnims numbers: 3 decimals, leading zero dropped (.481, -.069), zero written 0 (checked 2026-12-06 21:22).

## Waiting on me
Owner: feedback on assets/renders/clips-sheet.png (sent 2026-12-06 21:25).

## Don't redo
Docs, interview, P1 approval, katana build, upload/repair (F10), reading MoveAnims/MoveFx/LucilleClient/build_moves.py (methods 9-10), writing the clip script and solver (F12).

## Gotchas
- Clips are baked in Blender into ReplicatedStorage.MoveAnims (x,y,z only, w >= 0, RootPos flat); every one-shot needs a MoveFx PRIORITY entry.
- Block rig reach: two hands only meet near the chest centre; twist the Waist for side positions (methods 11).
- A fresh chat starts near 50% context: tune and rerun before anything else (lessons).
- Studio MCP id changes per Studio restart: run list_roblox_studios first. Studio id this session: 390c24b6-2aec-4f43-835e-6c15493839fa.
- No `python` on PATH in Git Bash; the stay-in-project hook blocks regex-escaped args (also inside node -e) and reads outside the project (including tool-results files): use Read/Edit/Write on project files.

## Studio/Blender state
- Place saved in Studio: yes, version 445; nothing changed in this chat (read only)
- Rojo in sync: not used
- .blend files: Blender has jobs/2026-12-06-samurai-4/assets/samurai-clips.blend open and saved (the script rebuilds it every run); jobs/2026-12-06-samurai-2/assets/katana.blend saved, untouched
- Only in Studio (not in this folder): the colour/yaw repairs on the two package copies (recipe in F10)

## Queue
None

## Chain so far
- Started by session 4626f990-57f1-4e35-ba2c-994693e5d5e4 at 2026-12-06 21:09 (continues jobs/2026-12-06-samurai-3/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 21:10 by session 4626f990-57f1-4e35-ba2c-994693e5d5e4
- Resumed by session 771b20f1-c0ba-4495-b87e-321153e9fc0a at 2026-12-06 21:20
- Hand-off #2 saved 2026-12-06 21:27 by session 771b20f1-c0ba-4495-b87e-321153e9fc0a
- Resumed by session c0f10b67-731e-4cb2-806c-7cbc7308c99e at 2026-12-06 22:14
- Closed, continued in jobs/2026-12-06-samurai-5/
