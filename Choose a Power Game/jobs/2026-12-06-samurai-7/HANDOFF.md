# Hand-off: Samurai power, part 7 (client, playtest)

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
Closed at hand-off #3, continued in jobs/2026-12-06-samurai-8/

## Route so far
1. samurai/: docs, interview D1-D8, design P1 approved (D9).
2. samurai-2/: katana built (F8, F9), approved and exported (D10), uploaded and repaired in Studio (D11, F10).
3. samurai-3/ to samurai-5/: clip pipeline (F11), clip script (F12), solver fix (F13), tuning (F14), splice (F15).
4. samurai-6: Registry + CombatConfig.SAMURAI (F16); server module + wiring (F17).
5. samurai-7: SamuraiClient + PowerBar.COST (F18).

## Next action
Get the owner playtest result (asked in the hand-off reply: equip Samurai in the Test Arena vs dummies; check the draw on first equip, saya at the left hip, katana in both hands in Ko-Gasumi idle, guard run, R-L / L-R / overhead cycle, lunge-stab from 7-14 studs, gold trail, hit star/smoke/flash/shake, PowerBar cost 5-15). Fix each report in SamuraiClient (or server/config), loadstring-check in Edit, save, ask for a retest. Likely tuning points: saya/katana placement (SAYA, GRIP constants), trail attachment span, dash speed. When the owner is happy, mark Done and ask about nerfs (NerfsPending).

(Old step 4 brief, done, F18:) write StarterPlayer.StarterPlayerScripts.SamuraiClient (--!strict LocalScript). First script_read ComboBoxerClient lines 600-670 only (click bind at priority 3000 while Equipped == "Samurai", FireServer("Samurai", cam look)) and LucilleClient lines 117-175 and 321-345 only (prop weld + Heartbeat wear loop + MoveFx.loop). Client must: weld ReplicatedStorage.SamuraiKatana to RightHand by pivot with C0 = CFrame.Angles(0,0,rad(90)) while Equipped == "Samurai", else weld it into the saya; weld SamuraiSaya to LowerTorso with the frame in jobs/2026-12-06-samurai-4/assets/samurai-layout.json while SamuraiPower; play SamuraiDraw when SamuraiDrawnAt is under Draw s old; MoveFx.loop SamuraiIdle standing / SamuraiRun moving; on "slash" play Clips[step], on "lunge" play SamuraiLunge, owner dashes Dash studs over DashTime after Windup (FOV kick); on "stab"/"slash" with landed: gold trail, star impact, shake 0.8, hit-stop 0.07 (F7, P1 Feel). Then add `Samurai = tostring(C.SAMURAI.Cost)` to PowerBar.COST (line ~47). Check in Edit with execute_luau (loadstring the source), save, then ask the owner to playtest vs dummies.

## Read first
1. This file. 2. findings.md F17, F18 only. Read SamuraiClient in Studio only around the lines a report points at. Nothing else whole (resume alone costs ~50%).

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed. Weld to RightHand with C0 = CFrame.Angles(0,0,rad(90)) (methods 11).
- Clip assets in jobs/2026-12-06-samurai-4/assets/ (build-samurai-clips.py, samurai-layout.json = saya weld frame, renders/).
- Clip names in MoveAnims: SamuraiDraw, SamuraiIdle (loop), SamuraiRun (loop), SamuraiSlashRL, SamuraiSlashLR, SamuraiOverhead, SamuraiLunge (F15).
- Server messages and attributes: F17.

## Waiting on me
Owner playtest report vs dummies (step 5).

## Don't redo
Everything through samurai-6: docs, interview, P1, katana, clips, splice, Registry, CombatConfig, ServerScriptService.Samurai and its AbilityService wiring, SamuraiClient, PowerBar.COST (F15-F18). Do not re-read samurai-clips.luau, ComboBoxer, LucilleClient or MoveFx whole.

## Gotchas
- Every one-shot clip needs a MoveFx PRIORITY entry (already added for the Samurai ones).
- Studio MCP id changes per Studio restart: run list_roblox_studios first.
- Script Source of 200,000+ chars needs ScriptEditorService:UpdateSourceAsync (lessons).
- Source edits by string search: assert the anchor and read the value back (lessons; DashTime first went missing).
- script_read with a line range needs should_read_entire_file = false plus both line numbers.

## Studio/Blender state
- Place saved in Studio: yes, version 454
- Rojo in sync: not used
- .blend files: samurai-4/assets/samurai-clips.blend and samurai-2/assets/katana.blend saved, untouched since
- Only in Studio (not in this folder): Registry/CombatConfig edits (F16, F17), ServerScriptService.Samurai and AbilityService lines (F17), SamuraiClient and the PowerBar.COST line (F18), package colour/yaw repairs (F10), spliced MoveAnims/MoveFx (rebuildable from samurai-4 assets)

## Queue
None

## Chain so far
- Started by session ef10d06d-75bb-433a-8dd7-4cda85d71a2f at 2026-12-06 22:59 (continues jobs/2026-12-06-samurai-6/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 23:00 by session ef10d06d-75bb-433a-8dd7-4cda85d71a2f
- Resumed by session bd1a1a6f-1115-49fe-95f2-19d065eda852 at 2026-12-06 22:51
- Hand-off #2 saved 2026-12-06 22:55 by session bd1a1a6f-1115-49fe-95f2-19d065eda852

- Resumed by session 13871caf-26f6-46cc-b761-67e68c1de8a8 at 2026-12-06 23:00
- Closed, continued in jobs/2026-12-06-samurai-8/
