# Findings: teleport-only

## Facts
- F1 SETTLED: ReplicatedStorage.AbilityRegistry holds Powers (Juggernaut, PhaseDash, Shockwave, Leap, Teleport) and 12 Nerfs. Teleport has NerfPool = {}, NerfsPending = true, Key F, Cooldown 0. Self-check asserts #NerfPool == 3 or NerfsPending. Source: script_read
- F2 SETTLED: ServerScriptService.AbilityService has Actions Teleport, PhaseDash, Shockwave; helpers shockwave(), sphere(), hitDummies(), consts DASH_DISTANCE, SHOCK_*, DUMMY_DAMAGE, TELEGRAPH_TIME used only by old powers. Teleport uses teleportTarget, isBarrier, inSafeZone, applyNerfs. Source: script_read
- F3 SETTLED: ServerScriptService.Draft.Run skips powers with NerfsPending; offers 3 random powers, then a nerf vote on power.NerfPool (3 cards), DRAFT_ROUNDS = 2. Source: script_read
- F4 SETTLED: ReplicatedStorage.AuctionPowers lists 20 entries (4 real + 16 placeholders, incl. placeholder id "Teleportation" not matching registry "Teleport") and asserts #POWERS == 20. Auction.lua uses table.clone(AuctionPowers), keeps only ids found in Registry.Powers (line 155). Source: script_read, script_grep
- F5 SETTLED: TestArena (server) and TestArenaClient only loop over NerfPool; an empty pool just shows the power header with no nerf buttons. No edit needed. Source: script_read 2026-11-28 20:51
- F7 SETTLED: Steps 1-4 of the edit list are done in Studio (saved v116). Registry now has only Teleport, Nerfs = {}. AbilityService has only the Teleport action (sphere/hitDummies/shockwave/old consts, Debris/TweenService removed). DraftClient: R/E key sends and Blink branch removed, reveal shows "No nerf" when nerf is nil. Draft.Run: offers NerfsPending powers, offer = up to 3 existing cards, skips turn if none, skips vote when NerfPool isn't 3, pick falls back to offer[1]. Server playtest: require of all three modules OK, Powers = {Teleport}. Source: multi_edit + execute_luau 2026-11-28 20:51
- F8 SETTLED: unused `blind` frame removed from DraftClient. Draft.Run vote block indentation left as is (cosmetic only). Source: multi_edit 2026-11-28 20:56
- F9 SETTLED: Step 5 done (v117). AuctionPowers = { Teleport } only, 20-count assert dropped. Auction.Run clamps `total` to #pool so the client shows "lot 1 of 1". Grep finds no Juggernaut/PhaseDash/Shockwave/"Leap" anywhere. Server playtest: AuctionPowers, Auction, Registry require OK, console clean. Source: multi_edit + execute_luau 2026-11-28 20:57
- F6 SETTLED: DraftClient handles "Blink" (line 395, PhaseDash only) and "Knockback" (line 413, also used by melee/ArenaZones/TestArena, KEEP). Source: script_grep

## Decisions
- D1: Draft table offers Teleport with no nerf vote (skip vote step when NerfPool is empty; offer only as many cards as exist). Why: user picked it. Rejected: disabling Draft table; keeping old powers.
- D2: AuctionPowers becomes only the real Teleport (Id "Teleport"); drop all placeholders and the 20-count assert. Why: user picked it. Rejected: keeping 16 placeholders. Check Auction.lua lot count still works with a 1-item pool.
