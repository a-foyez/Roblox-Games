# Hand-off: Samurai power, part 5 (finish clips, splice, server, client)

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
Build step 2 (clips) round 3 done: both hands on the grip in every key (F14). Sheet sent to the owner at 22:33; waiting for their verdict. Nothing in Studio changed yet.

## Route so far
1. samurai/: docs, interview D1-D8, design P1 approved (D9).
2. samurai-2/: katana built (F8, F9), approved and exported (D10), uploaded and repaired in Studio (D11, F10).
3. samurai-3/: clip pipeline read (F11); methods 9-11.
4. samurai-4/: clip script written and run (F12); owner "Looks fine, fix hands"; solver fixed (F13).
5. samurai-5/: slash blade goals tuned by probe, round 3 run and sent (F14).

## Next action
Owner approved (see Waiting on me): splice into Studio (methods 13: samurai-clips.luau into MoveAnims, samurai-priority.json into MoveFx PRIORITY, require check in Edit), save the place, then build step 3 (registry/config/server/client). If they want changes: tune the CLIPS table with the probe (methods 12), full run, resend.

## Read first
1. This file. 2. findings.md F12-F14. 3. methods.md items 12-13 of "Clip pipeline" (and item 9 before the Studio splice).

## Leads to re-check
None.

## Results to reuse
- Asset ids (never re-upload): Katana 119915140171019, Saya 100626623337769 (F10).
- ReplicatedStorage.SamuraiKatana / SamuraiSaya: pivot = grip point, blade -Z, edge -X; saya in the same frame = sheathed. Weld to RightHand with C0 = CFrame.Angles(0,0,rad(90)) (methods 11).
- All clip assets stay in jobs/2026-12-06-samurai-4/assets/: build-samurai-clips.py, samurai-clips.luau, samurai-priority.json, samurai-layout.json, samurai-clips.blend, renders/.
- Live MoveAnims numbers: 3 decimals, leading zero dropped (.481, -.069), zero written 0.

## Waiting on me
None. Owner approved the round 3 sheet and asked to splice: "Looks good, splice" (2026-12-06 ~22:40). Do the splice first (methods 13). samurai-clips.luau may be large: check its size before sending it through execute_luau; if over ~40 KB, send it in chunks (append to a StringValue, then splice) so one call does not flood the context.

## Don't redo
Docs, interview, P1 approval, katana build, upload/repair (F10), reading MoveAnims/MoveFx/LucilleClient/build_moves.py (methods 9-10), the clip script, the two-arm solver fix (F12, F13), the slash tune (F14).

## Gotchas
- Clips are baked in Blender into ReplicatedStorage.MoveAnims (x,y,z only, w >= 0, RootPos flat); every one-shot needs a MoveFx PRIORITY entry.
- Block rig reach: two hands only meet near the chest centre; twist the Waist for side positions (methods 11).
- A fresh chat starts near 50% context: do the splice + require check as one step before handing off.
- Studio MCP id changes per Studio restart: run list_roblox_studios first.
- Blender execute_blender_code needs `result` to be a dict (a list is rejected).
- No `python` on PATH in Git Bash; the stay-in-project hook blocks regex-escaped args and reads outside the project: use Read/Edit/Write on project files.

## Studio/Blender state
- Place saved in Studio: yes, version 445; unchanged since samurai-4 (read only)
- Rojo in sync: not used
- .blend files: Blender has jobs/2026-12-06-samurai-4/assets/samurai-clips.blend open and saved by the round 3 run (samurai-clips.luau/json rebaked); jobs/2026-12-06-samurai-2/assets/katana.blend saved, untouched
- Only in Studio (not in this folder): the colour/yaw repairs on the two package copies (recipe in F10)

## Queue
None

## Chain so far
- Started by session c0f10b67-731e-4cb2-806c-7cbc7308c99e at 2026-12-06 22:21 (continues jobs/2026-12-06-samurai-4/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 22:23 by session c0f10b67-731e-4cb2-806c-7cbc7308c99e
- Resumed by session 7b763847-96a7-4011-89d9-3678c553e2aa at 2026-12-06 22:24
- Hand-off #2 saved 2026-12-06 22:37 by session 7b763847-96a7-4011-89d9-3678c553e2aa
- Resumed by session 49d5241c-b3c3-434d-b783-f0d1193eac94 at 2026-12-06 22:38
