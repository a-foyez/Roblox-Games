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
Build step 1 done (katana + saya in ReplicatedStorage, F10). Step 2 (clips): live formats read and the whole clip script designed (methods.md items 9-11); the script is not written yet.

## Route so far
1. Part 1 (samurai/): docs, interview D1-D8, design P1 approved (D9).
2. Part 2 (samurai-2/): katana built (F8, F9), approved and exported (D10), uploaded and repaired in Studio (D11, F10).
3. Part 3 (samurai-3/): clip pipeline read (F11); live MoveAnims format, MoveFx PRIORITY/loop API, Lucille weld pattern (methods 9); baker helpers (methods 10); clip script design (methods 11).

## Next action
Write jobs/2026-12-06-samurai-4/assets/build-samurai-clips.py exactly from methods.md item 11 (use item 10 for the helpers; do not open build_moves.py), run it in Blender (load mcp__Blender__execute_blender_code; run pattern in methods "Blender katana build" step 0), fix solver errors until each key's hand error < 0.15 studs, Read assets/renders/clips-sheet.png, then show the owner the contact sheet before any Studio edit. Do the whole step in one chat before handing off.

## Read first
1. This file. 2. methods.md items 9, 10, 11 of "Clip pipeline" only. 3. findings.md design P1 if a number is needed.

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed. Weld to RightHand with C0 = CFrame.Angles(0,0,rad(90)) (methods 11).
- jobs/2026-12-06-samurai-2/assets/: build-katana.py, katana.blend, export/, renders/.
- Live MoveAnims format and MoveFx API: methods 9.

## Waiting on me
None.

## Don't redo
Docs, interview, P1 approval, katana build, upload/repair (F10), reading MoveAnims/MoveFx/LucilleClient/build_moves.py (methods 9-10).

## Gotchas
- Clips are baked in Blender into ReplicatedStorage.MoveAnims (x,y,z only, w >= 0, RootPos flat); every one-shot needs a MoveFx PRIORITY entry.
- Block rig reach: two hands only meet near the chest centre; twist the Waist for side positions (methods 11).
- A fresh chat starts near 50% context: write the script and run it before anything else (lessons).
- Studio MCP id changes per Studio restart: run list_roblox_studios first. Studio id this session: 390c24b6-2aec-4f43-835e-6c15493839fa.
- No `python` on PATH in Git Bash; the stay-in-project hook blocks regex-escaped args and reads outside the project (including tool-results files): use Read/Edit on project files.

## Studio/Blender state
- Place saved in Studio: yes, version 445; nothing changed in this chat (read only)
- Rojo in sync: not used
- .blend files: jobs/2026-12-06-samurai-2/assets/katana.blend saved; no clip .blend yet
- Only in Studio (not in this folder): the colour/yaw repairs on the two package copies (recipe in F10)

## Queue
None

## Chain so far
- Started by session 4626f990-57f1-4e35-ba2c-994693e5d5e4 at 2026-12-06 21:09 (continues jobs/2026-12-06-samurai-3/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 21:10 by session 4626f990-57f1-4e35-ba2c-994693e5d5e4
- Resumed by session 771b20f1-c0ba-4495-b87e-321153e9fc0a at 2026-12-06 21:20
