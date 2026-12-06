# Hand-off: Samurai power (katana model + stance/attack animations)

## Goal
"I want you to create a Samurai ability for the game. You should create a sword following the attached schematic using blender. Then in Roblox, this is how it should work. The Player unsheaths the sword the first time they equip it, and at no other point during the round. The unsheath should look very cool and realistic, while also keeping it fairly quick. Then while the player is standing still, they should be in a sortof Ko Gasumi pose. they will hold the katana with two hands at all times besides unsheathing. Then when they run, it should mainly be with their legs and have their sword in a sortof guard position. Then there should be a few attacks that the player cycles through. A right to left slash, a left to right slash, and a up to down slash, maybe have a random cycle or make it look natural. then if the player is slightly out of range for these attacks, the player should do a sortof lunge and stabbing motion with the sword aiming to penetrate the player to deal damage. if anything is unclear ask, and follow the design methodology i fed you earlier"
Schematic (attached image, summarised): "Roblox Katana Weapon Schematic". Total length ~4.5 studs: blade ~3.2 studs, hilt ~1.1 studs. Parts: 1 Blade (Ha) curved steel, MeshPart/Wedge, sharp edge, gold habaki at the base; 2 Guard (Tsuba) dark bronze oval disc with cut-outs; 3 Hilt/Grip (Tsuka) navy wrap (tsuka-ito) with white diamond pattern, grey caps, kashira at the end; attachment points for hand/grip on the hilt; 4 Sheath (Saya) near-black, slightly curved, two navy bands near the mouth.
Source: user message, 2026-12-06 ~20:20

## Done when
Not stated beyond the Goal. Proposed (confirm with user): katana + saya built in Blender per schematic and imported; Samurai power in Registry/CombatConfig/server/client; first-equip unsheath, Ko-Gasumi idle, guard run, cycling R-L / L-R / overhead slashes, lunge-stab when target slightly out of slash range; play-tested by the user vs dummies.
Source: proposed by session fca4f1c6, 2026-12-06 20:33 (not yet confirmed)

## Don'ts
"follow the design methodology i fed you earlier" (docs/design-philosophy.md + docs/power-standards.md; interview with numbered questions + lettered options before modelling). No nerfs (NerfsPending = true) unless asked.
Source: user message 2026-12-06; power-standards 5

## Status
Closed at hand-off #3, continued in jobs/2026-12-06-samurai-2/

## Route so far
1. Read lessons, design-philosophy, power-standards (F1-F7).
2. Owner interview answered: Q2 b, the rest a (D1-D8).
3. Wrote design P1 from D1-D8 and power-standards 3/5/8 (the 70 DPS cap sets Gap 0.55).

## Next action
Get the owner's approval or changes to design P1 (Waiting on me); record as D9. Then build step 1: write jobs/2026-12-06-samurai/assets/build-katana.py in Blender per the schematic (Goal) and F6, render 3/4 front, side, close-up for approval.

## Read first
1. This file. 2. findings.md. 3. docs/design-philosophy.md section 1 (visuals) before modelling. 4. docs/power-standards.md section 6 (models) before modelling; sections 1-4 only when scripting. 5. reference/animations/build_moves.py only when starting clips.

## Leads to re-check
None (F4, F5 settled 2026-12-06 20:40).

## Results to reuse
- Design P1 and D1-D8 in findings.md.
- Style references in Studio: ReplicatedStorage.Guardian.Sword_* (F4).

## Waiting on me
Owner approval of design P1 (findings.md "Proposed design"): slash 35/35/45, 5 stamina, Gap 0.55; lunge 60, 15 stamina, reach 7-14; draw 0.7 s; clip list; build order.

Answered interview (kept for reference; answers are D1-D8):
Q1 Rarity/strength: (a, rec.) B - strong but skill-limited, slashes ~35-45 dmg, lunge ~60; (b) A - heavier hits, more stamina; (c) S.
Q2 Cost: (a, rec.) slashes cost no stamina, only a Gap matched to the clip (like Combo Boxer), lunge costs ~15 stamina; (b) every attack costs a little; (c) nothing costs.
Q3 Unsheath on first equip: (a, rec.) ~0.6-0.8 s draw, can't attack during it, the saya stays worn on the left hip for the round; (b) saya vanishes after the draw; (c) faster ~0.4 s.
Q4 Lunge trigger: (a, rec.) automatic: click when the nearest enemy in front is beyond slash reach (~7 studs) but within lunge reach (~14 studs) -> lunge; (b) a separate key/right-click for the lunge; (c) hold click to charge the lunge.
Q5 Attack order: (a, rec.) natural chain: R-L -> L-R -> overhead, resetting to R-L after ~1 s idle; (b) random each click; (c) fixed loop with no reset.
Q6 When the player swaps to another hotbar power after drawing: (a, rec.) katana snaps back into the saya with no animation (the draw only ever plays once) and swapping back shows it in hand instantly; (b) katana stays in both hands all round, other powers fire around it; (c) katana is dropped/hidden.
Q7 Accent colour (one per power, not pure red/blue): (a, rec.) gold from the habaki, used for slash trails as white core + pale gold edge; (b) steel-white only; (c) another colour.
Q8 Blocking/parry: (a, rec.) none for now; (b) add later.

## Don't redo
Reading the three docs (summary in findings). The owner interview (D1-D8).

## Gotchas
- Animations are not Animation assets: clips are baked in Blender (reference/animations/build_moves.py, pack_moves.js) into ReplicatedStorage.MoveAnims; procedural Transform writes in PreSimulation (lessons). Two-hand grip needs both arms posed every clip.
- Context fills fast: power-standards.md is 40 KB; read only the sections listed.

## Studio/Blender state
- Place saved in Studio: not touched this chat
- Rojo in sync: not used
- .blend files: none yet
- Only in Studio (not in this folder): None from this job

## Queue
None

## Chain so far
- Started by session fca4f1c6-2820-483f-93ac-5460475493c6 at 2026-12-06 20:33
- Hand-off #1 saved 2026-12-06 20:37 by session fca4f1c6-2820-483f-93ac-5460475493c6
- Resumed by session 9b225b7b-bacd-4bdb-abad-dc1bf8146ebc at 2026-12-06 20:35
- Hand-off #2 saved 2026-12-06 20:54 by session 9b225b7b-bacd-4bdb-abad-dc1bf8146ebc
- Resumed by session bbdc1891-9226-4e4c-943d-ae2fd633a786 at 2026-12-06 20:41
- Closed, continued in jobs/2026-12-06-samurai-2/
