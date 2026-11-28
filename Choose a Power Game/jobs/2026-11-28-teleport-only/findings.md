# Findings: teleport-only

## Facts
- F1 SETTLED: ReplicatedStorage.AbilityRegistry holds Powers (Juggernaut, PhaseDash, Shockwave, Leap, Teleport) and 12 Nerfs. Teleport has NerfPool = {}, NerfsPending = true, Key F, Cooldown 0. Self-check asserts #NerfPool == 3 or NerfsPending. Source: script_read
- F2 SETTLED: ServerScriptService.AbilityService has Actions Teleport, PhaseDash, Shockwave; helpers shockwave(), sphere(), hitDummies(), consts DASH_DISTANCE, SHOCK_*, DUMMY_DAMAGE, TELEGRAPH_TIME used only by old powers. Teleport uses teleportTarget, isBarrier, inSafeZone, applyNerfs. Source: script_read
- F3 SETTLED: ServerScriptService.Draft.Run skips powers with NerfsPending; offers 3 random powers, then a nerf vote on power.NerfPool (3 cards), DRAFT_ROUNDS = 2. Source: script_read
- F4 SETTLED: ReplicatedStorage.AuctionPowers lists 20 entries (4 real + 16 placeholders, incl. placeholder id "Teleportation" not matching registry "Teleport") and asserts #POWERS == 20. Auction.lua uses table.clone(AuctionPowers), keeps only ids found in Registry.Powers (line 155). Source: script_read, script_grep
- F5 LEAD: TestArena (server, lines 88-142) and TestArenaClient (lines 170-261) build power/nerf picker UI from Registry, iterating NerfPool; probably fine with empty pool but not read in full. Source: script_grep
- F6 SETTLED: DraftClient handles "Blink" (line 395, PhaseDash only) and "Knockback" (line 413, also used by melee/ArenaZones/TestArena, KEEP). Source: script_grep

## Decisions
- D1: Draft table offers Teleport with no nerf vote (skip vote step when NerfPool is empty; offer only as many cards as exist). Why: user picked it. Rejected: disabling Draft table; keeping old powers.
- D2: AuctionPowers becomes only the real Teleport (Id "Teleport"); drop all placeholders and the 20-count assert. Why: user picked it. Rejected: keeping 16 placeholders. Check Auction.lua lot count still works with a 1-item pool.
