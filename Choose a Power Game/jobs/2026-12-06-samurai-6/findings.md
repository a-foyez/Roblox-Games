# Findings: Samurai power

Current state only, under 8 KB. SETTLED = verified; LEAD = re-check before relying on it.

## Facts
- F1 SETTLED: A power = Registry entry + CombatConfig.SAMURAI + ServerScriptService.Samurai + StarterPlayerScripts.SamuraiClient (+ optional ReplicatedStorage.SamuraiFx). LMB bound at priority 3000 returning Sink while Equipped == Id. Source: docs/power-standards.md 1, 2, 4.
- F2 SETTLED: Melee hitbox to reuse: box in front of the root by the flat camera look, `ComboBoxer.victims(...)` (lag rewind, mates, walls). Gap pattern for no-stamina attacks (Combo Boxer). Source: power-standards 3.
- F3 SETTLED: Body animation = clips baked in Blender (reference/animations/build_moves.py + pack_moves.js) into ReplicatedStorage.MoveAnims named Samurai + action, played with MoveFx.clip/loop/letGo; joint masks let legs keep walking. Other creators' animation ids don't load. Source: power-standards 4, design-philosophy 3, lessons.
- F4 SETTLED: Base melee is punching (StarterPlayerScripts.MeleeController exists); no sword Tool anywhere in the place. Sword meshes to look at for style only: ReplicatedStorage.Guardian.Sword_* and ManaBallista.Greatsword*. Source: execute_luau scan 2026-12-06 20:40.
- F5 SETTLED: Keys used: F,E,R,T,G,C,Y,U,Z,Click,V,B,N,J,K,L; newer powers use their own name (Kickstar, Mjolnir, Impale, Copy...). Use Key = "Samurai". Source: script_grep on AbilityRegistry 2026-12-06 20:40.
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
- Registry: Id/Key "Samurai", Rarity B, Cooldown 0, NerfsPending = true. CombatConfig.SAMURAI.
- Slashes (LMB, target in reach): box 8w x 8h x 7 deep in front (ComboBoxer.victims). R-L 35, L-R 35, overhead 45; Cost 5 st each; Gap 0.55 s (one cycle 115 dmg / 1.65 s = ~70 DPS, at the cap). Chain resets to R-L after 1 s idle.
- Lunge (LMB, nearest valid body in front, flat dist 7-14, clear line): 0.15 s wind-up tell, dash ~8 studs forward (owner client moves itself), stab box 4x6x6 at the tip: 60 dmg, Cost 15, Gap 0.9 s. No target in either range = plain slash into air (no cost, D: no target = no cost).
- Draw: first equip of the round only, 0.7 s, no attacks; saya welded to left hip while the power is owned; katana in the saya when another power is equipped (D6).
- Clips (MoveAnims): SamuraiDraw, SamuraiIdle (Ko-Gasumi loop), SamuraiRun (upper-body guard mask, legs keep walking), SamuraiSlashRL, SamuraiSlashLR, SamuraiOverhead (~33 f), SamuraiLunge (~42 f). Both hands on the tsuka in every clip but Draw.
- Model: build-katana.py; katana 4.5 studs (blade 3.2, hilt 1.1) + saya, ~15-20 zones, gold habaki accent.
- Feel: gold trail (white core, pale gold edge), star impact + dark smoke, shake 0.8, hit-stop 0.07, flash 0.25, lunge FOV kick.
- Build order: 1 model in Blender (renders for approval) -> 2 clips -> 3 server/config/registry -> 4 client + FX -> 5 owner play-test.

## Build results
- F9 SETTLED: katana 15 zones (samurai-2 build-katana.py), 1264 tris, GRIP_AT 0.86; saya shares the katana frame. D10: owner approved renders, exported 20:51.
- D11 Owner chose an Open Cloud upload (done, F10). Source: owner reply "Upload via Open Cloud", 2026-12-06 20:55.
- F10 SETTLED: Uploaded once each (never re-upload): Katana model asset 119915140171019, Saya model asset 100626623337769, both Approved. Inserted as packages (PackageLink kept) to ReplicatedStorage.SamuraiKatana / SamuraiSaya. Importer kept the scale (sizes = layout) but dropped every colour (grey a3a2a5) and yawed the model 180 deg; repaired on this copy: Color from each part's name hex, model turned 180 deg about Y, WorldPivot = the grip point (layout origin), all parts Anchored, CanCollide/CanTouch/CanQuery false, Massless. Check: Blade/Kashira/Saya Body/Kojiri/Kurikata offsets from the pivot = Katana-layout.json (err 0.000, rotation 0). Pivot frame = layout frame: blade along -Z, edge -X, saya same frame = sheathed. Capture looked right. Place saved, version 445. Repairs live only on this package copy: a package update would bring the grey/turned version back (owner not yet asked). Source: execute_luau + screen_capture + save_place 2026-12-06 21:00.

## Clips (step 2)
- F12 SETTLED (2026-12-06 21:24): jobs/2026-12-06-samurai-4/assets/build-samurai-clips.py writes renders/clips-sheet.png (rows Draw, Idle, Run, SlashRL, SlashLR, Overhead, Lunge; 4 frames), samurai-clips.luau (live format), samurai-priority.json, samurai-layout.json, samurai-clips.blend. Owner on round 1 sheet: "Looks fine, fix hands" (2026-12-06 22:15).
- F13 SETTLED (samurai-4 #3): two-hand solve fixed by alternating right/left solves with shared seeds (lessons); GRIP_GAP 0.45.
- F14 SETTLED (samurai-5): round 3 slash blade goals tuned (in the CLIPS table of build-samurai-clips.py); left hand <= 0.146 on every key, right hand <= 0.21, blade <= 4 deg. Owner approved ("Looks good, splice").

## Splice (step 2 done)
- F15 SETTLED (2026-12-06 22:55, session 49d5241c): the 7 Samurai clips are spliced into ReplicatedStorage.MoveAnims (before the `}` closing Clips) and the 5 PRIORITY entries (Draw/SlashRL/SlashLR/Overhead 3, Lunge 2) into MoveFx. A require of a test copy gave: Draw 43 f, Idle 121 f + RootPos (loop), Run 41 f (loop), SlashRL/LR 33 f, Overhead 34 f, Lunge 43 f + RootPos; every row = joints x 3. Live MoveAnims now 492,553 chars. Place saved, version 451. Written with ScriptEditorService:UpdateSourceAsync (`.Source =` is capped at 200,000 chars).

## Step 3 (server/config/registry/client)
- F16 SETTLED (2026-12-06 22:46, session 8071a45a): AbilityRegistry.Powers.Samurai added just before the `}` closing Powers (Id/Key "Samurai", Rarity B, Cooldown 0, NerfsPending, OnApply stamps SamuraiPower; Description lists inputs, costs, damage). CombatConfig.SAMURAI added before `return C`: Damage {35,35,45}, Clips {SamuraiSlashRL, SamuraiSlashLR, SamuraiOverhead}, Cost 5, Gap 0.55, Reset 1, Box (8,8,7), LungeMin 7, LungeMax 14, Windup 0.15, Dash 8, LungeBox (4,6,6), LungeDamage 60, LungeCost 15, LungeGap 0.9, Draw 0.7; plus a `do` block of asserts (costs <= STAMINA_MAX, chain <= 70 DPS, LungeMin >= Box.Z, one clip per slash). Both required from clones OK first. Place saved v452. Not done: ServerScriptService.Samurai, AbilityService wiring, SamuraiClient, PowerBar.COST.
