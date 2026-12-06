# Hand-off: Samurai power, part 8 (playtest and fixes)

## Goal
"I want you to create a Samurai ability for the game. You should create a sword following the attached schematic using blender. Then in Roblox, this is how it should work. The Player unsheaths the sword the first time they equip it, and at no other point during the round. The unsheath should look very cool and realistic, while also keeping it fairly quick. Then while the player is standing still, they should be in a sortof Ko Gasumi pose. they will hold the katana with two hands at all times besides unsheathing. Then when they run, it should mainly be with their legs and have their sword in a sortof guard position. Then there should be a few attacks that the player cycles through. A right to left slash, a left to right slash, and a up to down slash, maybe have a random cycle or make it look natural. then if the player is slightly out of range for these attacks, the player should do a sortof lunge and stabbing motion with the sword aiming to penetrate the player to deal damage. if anything is unclear ask, and follow the design methodology i fed you earlier"
Schematic (attached image, summarised): "Roblox Katana Weapon Schematic". Total length ~4.5 studs: blade ~3.2 studs, hilt ~1.1 studs. Parts: 1 Blade (Ha) curved steel, MeshPart/Wedge, sharp edge, gold habaki at the base; 2 Guard (Tsuba) dark bronze oval disc with cut-outs; 3 Hilt/Grip (Tsuka) navy wrap (tsuka-ito) with white diamond pattern, grey caps, kashira at the end; attachment points for hand/grip on the hilt; 4 Sheath (Saya) near-black, slightly curved, two navy bands near the mouth.
Source: user message, 2026-12-06 ~20:20 (carried from jobs/2026-12-06-samurai/ through -samurai-4/)

## Done when
katana + saya built in Blender per schematic and imported; Samurai power in Registry/CombatConfig/server/client; first-equip unsheath, Ko-Gasumi idle, guard run, cycling R-L / L-R / overhead slashes, lunge-stab when target slightly out of slash range; play-tested by the user vs dummies.
Source: proposed by session fca4f1c6 2026-12-06 20:33; confirmed by owner "Approve P1", 2026-12-06 20:43 (D9)

## Don'ts
"follow the design methodology i fed you earlier" (docs/design-philosophy.md + docs/power-standards.md; interview with numbered questions + lettered options before modelling). No nerfs (NerfsPending = true) unless asked.
Source: user message 2026-12-06; power-standards 5

## Status
Done 2026-12-06 23:20: owner playtested vs dummies, all good; trail smoothed (F20) and accepted ("the trail is good for now you can close the job"). Place saved v457. Nerfs not added (NerfsPending stays true). Follow-up idea (not started): E-key flaming sword ability with burn on hit, reusing SetAblaze burn and WebClient E handling; to be its own job with an interview.
## Route so far
1. samurai/: docs, interview D1-D8, design P1 approved (D9).
2. samurai-2/: katana built (F8, F9), approved and exported (D10), uploaded and repaired in Studio (D11, F10).
3. samurai-3/ to samurai-5/: clip pipeline (F11), clip script (F12), solver fix (F13), tuning (F14), splice (F15).
4. samurai-6: Registry + CombatConfig.SAMURAI (F16); server module + wiring (F17).
5. samurai-7: SamuraiClient + PowerBar.COST (F18); MoveFx load crash fixed (F19).

## Next action
Get the owner playtest result (asked in the hand-off reply: equip Samurai in the Test Arena vs dummies; check the draw on first equip, saya at the left hip, katana in both hands in Ko-Gasumi idle, guard run, R-L / L-R / overhead cycle, lunge-stab from 7-14 studs, gold trail, hit star/smoke/flash/shake, PowerBar cost 5-15, and any snap/pop when a swing or the draw ends). Fix each report in SamuraiClient (or server/config), check in Edit, save, ask for a retest. Likely tuning points: saya/katana placement (SAYA, GRIP constants), trail attachment span, dash speed, swing-end pops (F19: re-bake swings onto SamuraiRun/Idle frame 1 and add MoveFx AXE entries, then drop the Samurai skip in MoveFx). When the owner is happy, mark Done and ask about nerfs (NerfsPending).

## Read first
1. This file. 2. findings.md F17, F18, F19 only. Read SamuraiClient in Studio only around the lines a report points at. Nothing else whole.

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed. Weld to RightHand with C0 = CFrame.Angles(0,0,rad(90)) (methods 11).
- Clip assets in jobs/2026-12-06-samurai-4/assets/ (build-samurai-clips.py, now eases loop ends; samurai-layout.json = saya weld frame).
- Clip names in MoveAnims: SamuraiDraw, SamuraiIdle (loop), SamuraiRun (loop), SamuraiSlashRL, SamuraiSlashLR, SamuraiOverhead, SamuraiLunge (F15).
- Server messages and attributes: F17.
- MoveFx fresh-load probe (F19, lessons): loadstring(MoveFx.Source) with setfenv giving `script` = MoveFx and a `require` that clones each ReplicatedStorage module before requiring it.

## Waiting on me
None
## Don't redo
Everything through samurai-7: docs, interview, P1, katana, clips, splice, Registry, CombatConfig, ServerScriptService.Samurai and its AbilityService wiring, SamuraiClient, PowerBar.COST, the MoveFx crash fix (F15-F19). Do not re-read samurai-clips.luau, ComboBoxer, LucilleClient or MoveFx whole.

## Gotchas
- After any MoveAnims/MoveFx change run the fresh-load probe: a failing MoveFx assert breaks every power (F19).
- Edit-mode `require` caches modules: probes must clone the module first.
- Every one-shot clip needs a MoveFx PRIORITY entry (already added for the Samurai ones).
- Studio MCP id changes per Studio restart: run list_roblox_studios first.
- MoveAnims Source is ~490 KB: write it with ScriptEditorService:UpdateSourceAsync (lessons).
- script_read with a line range needs should_read_entire_file = false plus start_line_one_indexed and end_line_one_indexed_inclusive.

## Studio/Blender state
- Place saved in Studio: yes, version 456
- Rojo in sync: not used
- .blend files: samurai-4/assets/samurai-clips.blend and samurai-2/assets/katana.blend saved, untouched since
- Only in Studio (not in this folder): Registry/CombatConfig edits (F16, F17), ServerScriptService.Samurai and AbilityService lines (F17), SamuraiClient and the PowerBar.COST line (F18), MoveFx Samurai pose-check skip and eased SamuraiRun/Idle loop ends (F19), package colour/yaw repairs (F10), spliced MoveAnims/MoveFx (rebuildable from samurai-4 assets)

## Queue
None

## Chain so far
- Started by session 13871caf-26f6-46cc-b761-67e68c1de8a8 at 2026-12-06 23:02 (continues jobs/2026-12-06-samurai-7/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 23:04 by session 13871caf-26f6-46cc-b761-67e68c1de8a8
- Resumed by session 0c305453-1ec1-4223-bed2-43d739c66dad at 2026-12-06 23:07
