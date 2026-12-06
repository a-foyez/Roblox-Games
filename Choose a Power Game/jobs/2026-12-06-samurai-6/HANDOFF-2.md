# Hand-off: Samurai power, part 6 (server, client, playtest)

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
Build step 3a DONE: Registry Samurai + CombatConfig.SAMURAI in the place, saved v452 (F16). Next: server module, AbilityService wiring, client, PowerBar.COST.

## Route so far
1. samurai/: docs, interview D1-D8, design P1 approved (D9).
2. samurai-2/: katana built (F8, F9), approved and exported (D10), uploaded and repaired in Studio (D11, F10).
3. samurai-3/: clip pipeline read (F11).
4. samurai-4/: clip script written and run (F12); solver fixed (F13).
5. samurai-5/: slash goals tuned (F14); owner approved round 3; clips spliced and saved (F15).
6. samurai-6 #1-#2: Registry + CombatConfig.SAMURAI added and saved (F16).

## Next action
Build step 3b: write ServerScriptService.Samurai (--!strict ModuleScript; use(player, hum, root, msg, inSafeZone, hit): msg = Vector3 flat look; use gate, Gap pattern, chain step + Reset, box via ComboBoxer.victims, else lunge target = nearest Ballista.bodies() in front within LungeMin-LungeMax with C.solidRay clear, Windup then LungeBox at root + look*Dash; spend stamina last; Combat.onAttack; FireAllClients("Samurai", userId, verb, ...); clear/debug/PlayerRemoving). Copy ServerScriptService.ComboBoxer's structure (script_read it) and its Actions entry in AbilityService. Then SamuraiClient (methods 9 LucilleClient weld) and PowerBar.COST. Check in Edit with execute_luau, then ask the owner to playtest vs dummies.

## Read first
1. This file. 2. findings.md Design P1 (D9), F15, F16. 3. methods.md item 9 only (MoveFx calls, LucilleClient weld). 4. docs/power-standards.md lines 30-120 and 376-426 only (Read with offset/limit), and docs/design-philosophy.md lines 41-102 only: reading both whole plus lessons put the resume at 63% before any work.

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed. Weld to RightHand with C0 = CFrame.Angles(0,0,rad(90)) (methods 11).
- All clip assets stay in jobs/2026-12-06-samurai-4/assets/: build-samurai-clips.py, samurai-clips.luau, samurai-priority.json, samurai-layout.json, samurai-clips.blend, renders/.
- Clip names in MoveAnims: SamuraiDraw, SamuraiIdle (loop), SamuraiRun (loop), SamuraiSlashRL, SamuraiSlashLR, SamuraiOverhead, SamuraiLunge (F15).
- Saya weld frame: jobs/2026-12-06-samurai-4/assets/samurai-layout.json.

## Waiting on me
None.

## Don't redo
Everything in samurai to samurai-5: docs, interview, P1, katana build and upload (F10), clips (F12-F14), the splice (F15). Do not re-read samurai-clips.luau (53 KB) or re-splice: MoveAnims already has the Samurai clips.

## Gotchas
- Clips are baked in Blender into ReplicatedStorage.MoveAnims (x,y,z only, w >= 0, RootPos flat); every one-shot needs a MoveFx PRIORITY entry.
- Block rig reach: two hands only meet near the chest centre; twist the Waist for side positions (methods 11).
- Writing a script Source of 200,000+ chars needs ScriptEditorService:UpdateSourceAsync (lessons).
- Studio MCP id changes per Studio restart: run list_roblox_studios first.
- Blender execute_blender_code needs `result` to be a dict (a list is rejected).
- No `python` on PATH in Git Bash; the stay-in-project hook blocks regex-escaped args and reads outside the project: use Read/Edit/Write on project files.

## Studio/Blender state
- Place saved in Studio: yes, version 452 (clips + PRIORITY spliced; Registry Samurai + CombatConfig.SAMURAI)
- Rojo in sync: not used
- .blend files: samurai-4/assets/samurai-clips.blend and samurai-2/assets/katana.blend saved, untouched since
- Only in Studio (not in this folder): the Registry/CombatConfig edits (text in F16); the colour/yaw repairs on the two package copies (recipe in F10); the spliced MoveAnims/MoveFx (rebuildable from samurai-clips.luau + samurai-priority.json)

## Queue
None

## Chain so far
- Started by session 49d5241c-b3c3-434d-b783-f0d1193eac94 at 2026-12-06 22:56 (continues jobs/2026-12-06-samurai-5/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 22:57 by session 49d5241c-b3c3-434d-b783-f0d1193eac94
- Resumed by session 8071a45a-81e6-4a6d-9d64-88f2d1952a83 at 2026-12-06 22:45
- Hand-off #2 saved 2026-12-06 22:47 by session 8071a45a-81e6-4a6d-9d64-88f2d1952a83
- Resumed by session ef10d06d-75bb-433a-8dd7-4cda85d71a2f at 2026-12-06 22:47
