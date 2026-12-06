# Findings: Samurai power

Current state only, under 8 KB. SETTLED = verified; LEAD = re-check before relying on it.

## Facts
- F1 SETTLED: A power = Registry entry + CombatConfig.SAMURAI + ServerScriptService.Samurai + StarterPlayerScripts.SamuraiClient (+ optional ReplicatedStorage.SamuraiFx). LMB bound at priority 3000 returning Sink while Equipped == Id. Source: docs/power-standards.md 1, 2, 4.
- F2 SETTLED: Melee hitbox to reuse: box in front of the root by the flat camera look, `ComboBoxer.victims(...)` (lag rewind, mates, walls). Gap pattern for no-stamina attacks (Combo Boxer). Source: power-standards 3.
- F3 SETTLED: Body animation = clips baked in Blender (reference/animations/build_moves.py + pack_moves.js) into ReplicatedStorage.MoveAnims named Samurai + action, played with MoveFx.clip/loop/letGo; joint masks let legs keep walking. Other creators' animation ids don't load. Source: power-standards 4, design-philosophy 3, lessons.
- F6 SETTLED: New models: flat-shaded, bevelled blocky (0.02-0.06 chamfer), 8-sided cylinders, 3-5 flat colours, one mesh per part+colour named Group_Zone_HEX, 10-25 zones for a prop, built from a script (build-katana.py), renders 3/4 front/side/close-up, every Blender step written to methods.md. Source: design-philosophy 1 + settled clash 5; power-standards 6; lessons.
- F8 SETTLED: Katana build template and part list: see jobs/2026-12-06-samurai-2/assets/build-katana.py and methods "Blender katana build" (trimmed 2026-12-06 21:25; build done).
- F7 SETTLED: New-power hit feel: shake 0.6-1.2 studs, hit-stop 0.06-0.08 s, flash 0.25 s; at least 6 VFX layers per hit; impacts use stars/shards, not rings. Source: design-philosophy settled clashes 1, 3, 7, 11.

- F11 SETTLED: Clip pipeline read; everything needed is in methods.md "Clip pipeline" items 9-11.

## Decisions
Source for D1-D8: owner reply "2. b / otherwise a for the rest", 2026-12-06 ~20:45 (options as listed in HANDOFF Waiting on me of hand-off #1).
- D1 Rarity B: slashes ~35-45 dmg, lunge ~60. Rejected: A, S.
- D2 Every attack costs a little stamina (slashes and lunge). Rejected: free slashes with only a Gap; nothing costs.
- D3 Unsheath ~0.6-0.8 s on first equip only, no attacks during it; saya stays on the left hip all round. Rejected: saya vanishes; 0.4 s draw.
- D4 Lunge is automatic: click with nearest enemy in front beyond slash reach (~7) but within ~14 studs. Rejected: own key; hold to charge.
- D5 Chain R-L -> L-R -> overhead, resets to R-L after ~1 s idle. Rejected: random; fixed loop.
- D6 Swapping power: katana snaps into the saya, no anim; swapping back = in hand instantly. Rejected: always in hand; hidden.
- D7 Accent gold (habaki): trails white core + pale gold edge. Rejected: steel-white; other.
- D8 No block/parry for now.

- D9 Owner approved design P1 and the proposed Done when as written. Source: owner reply "Approve P1", 2026-12-06 20:43.

## Design P1 (APPROVED, D9)
- Built and live (F16-F18); numbers in CombatConfig.SAMURAI. Full P1 text: jobs/2026-12-06-samurai-7/findings.md "Design P1". Feel targets: gold trail, star impact + smoke, shake 0.8, hit-stop 0.07.

## Build results
- F9 SETTLED: katana 15 zones (samurai-2 build-katana.py), 1264 tris, GRIP_AT 0.86; saya shares the katana frame. D10: owner approved renders, exported 20:51.
- D11 Owner chose an Open Cloud upload (done, F10). Source: owner reply "Upload via Open Cloud", 2026-12-06 20:55.
- F10 SETTLED: uploaded once (never re-upload): Katana 119915140171019, Saya 100626623337769, inserted as packages to ReplicatedStorage.SamuraiKatana / SamuraiSaya and repaired on this copy (colours from part-name hex, turned 180 deg, WorldPivot = grip, anchored, no collide/touch/query, Massless). A package update would undo the repairs. Full recipe: samurai-6/findings.md.

## Clips (step 2, done)
- F12-F15 SETTLED: clips built by samurai-4/assets/build-samurai-clips.py, owner-approved, spliced into MoveAnims (7 clips: Draw 43 f, Idle 121 f loop + RootPos, Run 41 f loop, SlashRL/LR 33 f, Overhead 34 f, Lunge 43 f + RootPos) and MoveFx PRIORITY (Draw/SlashRL/SlashLR/Overhead 3, Lunge 2). Details: samurai-6/findings.md.

## Step 3 (server/config/registry/client)
- F16 SETTLED (2026-12-06 22:46, session 8071a45a): AbilityRegistry.Powers.Samurai added just before the `}` closing Powers (Id/Key "Samurai", Rarity B, Cooldown 0, NerfsPending, OnApply stamps SamuraiPower; Description lists inputs, costs, damage). CombatConfig.SAMURAI added before `return C` with the P1 numbers (Damage, Clips, Cost, Gap, Reset, Box, Lunge*, Windup, Dash, Draw) and a `do` block of asserts (costs, 70 DPS cap, LungeMin >= Box.Z). Saved v452.
- F17 SETTLED (2026-12-06 22:58, session ef10d06d): ServerScriptService.Samurai written (--!strict; loads, chain self-check passes) and wired: AbilityService `local Samurai = require(...)` after the ComboBoxer require, `Actions.Samurai` before Bear Trap (same shape as ComboBoxer). CombatConfig.SAMURAI.DashTime = 0.12 added. Place saved v453. Behaviour: client sends Vector3 look; refused until SamuraiDrawnAt + Draw*0.9 (server stamps SamuraiDrawnAt = server time on the body's first Equipped == "Samurai"; clients play SamuraiDraw only if it is fresh); Gap pattern (s.last/s.gap); slash box Box via ComboBoxer.victims, cost only if a victim, chain step = nextStep (1 RL, 2 LR, 3 Overhead, back to 1 after Reset idle); no victim -> nearest valid body 7-14 flat studs within 50 deg of look and a clear solidRay -> lunge (LungeCost, LungeGap); stab box LungeBox at from + dir*Dash after Windup + DashTime. Broadcasts: ("Samurai", uid, "slash", step, dir, landed), ("Samurai", uid, "lunge", dir, from), ("Samurai", uid, "stab", dir, landed). Not done: SamuraiClient, PowerBar.COST.


- F18 SETTLED (2026-12-06 22:54, session bd1a1a6f): StarterPlayerScripts.SamuraiClient written (--!strict LocalScript, 13.7 KB, loadstring OK) and PowerBar.COST `Samurai = "5-15"` (Cost-LungeCost) added after Mirror. Place saved v454. Client: every SamuraiPower body wears clones of SamuraiKatana/SamuraiSaya (ScaleTo char scale, unanchored, Welds; saya on LowerTorso at RootRigAttachment * layout frame * GRIP; katana in RightHand with C0 GRIP * part rel while Equipped == "Samurai", else in the saya frame); SamuraiDraw once per fresh SamuraiDrawnAt (< Draw s old); loops SamuraiIdle (speed <= 1) / SamuraiRun (rate speed/16); click bound priority 3000 Sink, blocked until DrawnAt + Draw*0.9, client gap C.Gap, MoveFx.face, FireServer("Samurai", flat look). Events: slash = clip + trail + whoosh; lunge = clip, owner LinearVelocity dash + FOV +12; landed = MoveFx.star (hit-stop) + shards + smoke + flash + crack, own shake 0.8. Not yet seen in play: saya/katana placement, trail attachments (blade -0.5..-3.5 studs along -Z from grip), dash length.

- F19 SETTLED (2026-12-06 23:02, session 13871caf): owner "when i choose samurai, it does nothing". Cause: MoveFx self-check asserted at load ("SamuraiRun does not loop", then SamuraiIdle, then "SamuraiDraw starts off its pose"), so MoveFx and every client script requiring it (all powers) died. Fix: SamuraiRun/SamuraiIdle last 10 frames (and Idle RootPos) eased onto frame 1 in live MoveAnims; build-samurai-clips.py bake() does the same for loop clips. Samurai one-shots (Draw, SlashRL/LR, Overhead, Lunge) measured off every pose (swings start ~guard = SamuraiRun f1, end 0.1-0.24 off it; Draw ends 0.57+ off idle), so MoveFx now `continue`s past the start/end pose check for names starting "Samurai" (shortcut comment; PRIORITY check kept). Fresh-load probe: MoveFx loads. Place saved v456. Possible pops at swing ends; real fix = re-bake swings to start/end on SamuraiRun/Idle f1 and add AXE entries.
- F20 SETTLED (2026-12-06 23:12, session 0c305453): owner playtest: draw, idle, run, attacks and effects OK; only the trail looked messy (overlapping polygon layers). SamuraiClient trail changed: FaceCamera false, LightEmission 0.4, MinLength 0, Lifetime 0.14, Transparency 0.35->1, WidthScale 1->0.3. Compiles. Place saved v457. Waiting on owner retest.
