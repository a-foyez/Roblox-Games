# Findings: Teleportation power

Current state only, under 8 KB. Each fact has a source and is SETTLED or LEAD.

## Facts
- F1 SETTLED: Powers are data in ReplicatedStorage.AbilityRegistry (Powers table: Id, Name, Description, Cooldown, Key, NerfPool, OnApply). Self-check at lines 69-74 asserts every power has exactly 3 NerfPool ids that exist in Nerfs. Source: script_read 2026-11-28 20:10.
- F2 SETTLED: ServerScriptService.AbilityService runs active powers: Actions[id](player, e, hum, root) table (lines 124-144); remote handler lines 146-161 takes only (player, key: string), checks standing() + Cooldown. e.nerfs is a set of nerf ids. Source: script_read 20:10.
- F3 SETTLED: Client owns character physics. Server sends AbilityRemote:FireClient(player, "Blink", ...) and the client moves its own root (DraftClient lines 357-382). Keys sent by DraftClient lines 342-349: R and E only. Q = everyone's dash (MovementController). Source: script_read 20:11.
- F4 SETTLED: Keys in use: Q dash, R PhaseDash, E Shockwave. Source: F3 + registry.
- F5 SETTLED: ServerScriptService.Draft line 193 offers EVERY Registry.Powers id (`for id in Registry.Powers do table.insert(allIds, id)`), and its vote step needs the power's NerfPool. Auction uses AuctionPowers and only equips ids that exist in Registry (Auction line 155). TestArena (server line 88/113, TestArenaClient 170-214) lists all Registry.Powers and loops NerfPool (an empty pool is fine there). So D5 must also make Draft line 193 skip NerfsPending powers. Source: script_grep 2026-11-28 20:15.
- F6 SETTLED: No barrier tags exist (tags: KillZone, SlipZone only). Arena templates use invisible parts named "Barrier_*" (Transparency 1, 64-100 tall); Colosseum also has visible "Wall_NN" parts; Workspace.TestArena uses Walls.WallN/S/E/W (opaque, 30 tall); Lobby uses Boundary.Wall. Barrier check: part name starts with "Barrier" or "Wall" (also covers "ArenaWall" via find "Wall"), plus CollectionService tag "Barrier" for later. Source: execute_luau scan 20:15.
- F7 SETTLED: AbilityService has sphere() helper, inSafeZone(), hitDummies(). Source: script_read 20:10.

## Built (2026-11-28 20:24, session 2d64ca2f, place saved v112)
- B1 SETTLED: AbilityRegistry: Power type has NerfsPending; Teleport entry (Key F, Cooldown 0 since 20:40 v113 - stamina later, NerfPool {}, NerfsPending true); self-check allows NerfsPending. Draft (~line 193) skips NerfsPending powers.
- B2 SETTLED: AbilityService: isBarrier(); teleportTarget(hum, root, aim): re-cast root->aim+2 excluding all characters; barrier or steep face (Normal.Y<0.5) -> step 3 studs back along flat normal; drop-cast 60 down; reject barrier tops and SafeZone. applyNerfs(player, e, nerfType) with an empty RandomReattachment comment branch. Actions.Teleport validates Vector3, NaN, range 255 (TELEPORT_RANGE 250 since v114, was 120), then FireAllClients("Teleport", player, from, destCFrame). Actions now take a 5th arg aim; the handler passes it.
- B3 SETTLED: ReplicatedStorage.TeleportFx: Play(character, from, to, move?) - glass warp shell + neon core collapse (0.25 s, Back In, twist), inward particles, LocalTransparencyModifier fade, owner FOV punch; then move(), expand + ground ring + outward particles + Highlight flash + optional ArriveAnim. Optional assets: ReplicatedStorage.TeleportAssets.FoldMesh / FoldParticles / ArriveAnim.
- B4 SETTLED: DraftClient: F = camera ViewportPointToRay at screen centre, ignores all characters, sends only if hit is within 250 of root (was 120). OnClientEvent handles "Teleport" first (before the own-root check) so other players' fx play.

## Tested (2026-11-28 20:30, session b1603b67, playtest via MCP)
- F8 SETTLED: L1 was a bad test, not a bug. Spawn (-3000, 2.7, -100) faces -Z; TestArena Floor is 240x240 centred (-3000,-1,0), so 30 ahead (z=-130) is off the floor. Aim (-3000,0,-50) -> root moved to (-3000, 2.68, -50).
- F9 SETTLED: Barrier: aimed at WallE face (-2880, 6.9, -50) -> landed (-2883, 2.68, -50), on the floor 3 studs inside. Aim at WallN near spawn is rejected because the step-back point is inside SafeZone (z -119..-89) - correct per D3.
- F10 SETTLED: Bad input FireServer("F","x"), a point 500 studs away, Vector3 NaN: no move. No console errors all test.

## Leads
None

## Decisions (built, see B1-B4)
- D1: Power Id "Teleport", Name "Teleportation", Key "F", Cooldown 8, range 120 studs. Why: R/E/Q taken (F4). Rejected: T (far from WASD).
- D2: Client (DraftClient input block) on F: camera:ViewportPointToRay(center of viewport), raycast 120 studs excluding own character, send abilityRemote:FireServer("F", hit.Position, hit.Normal-free). Server handler gets an optional 2nd arg `aim: unknown`; only Teleport reads it. Why: keeps one remote and one cooldown path.
- D3: Server validation in Actions.Teleport: aim must be a finite Vector3 within range+5 of root; re-raycast root->aim (exclude characters) and stop at the first hit; if the hit part is a barrier (CollectionService tag "Barrier", or name Barrier/ArenaWall), step 3 studs back along the hit normal (flattened) then raycast down 50 studs for ground; otherwise land on the hit surface + 3 studs up. Reject if no ground found or destination in SafeZone. Server then FireClient(owner, "Teleport", destCFrame) and FireAllClients("TeleportFx", from, to). Why: never trust the client (CLAUDE.md); client owns physics (F3).
- D4: VFX module ReplicatedStorage.TeleportFx (client-side): fold-in 0.25 s (character LocalTransparencyModifier/Transparency to 1, neon sphere + optional mesh "FoldMesh" shrinking to a dot, ParticleEmitter burst sucked inward, owner camera FOV +15 then snap), move, fold-out 0.3 s (reverse + ring shockwave + arrival squash via a quick root offset or Animation if an asset id is given). Uses placeholder Parts until assets exist; reads optional assets from ReplicatedStorage.TeleportAssets.
- D5: Nerf prep only: Teleport NerfPool = {} and AbilityRegistry self-check skips powers with NerfsPending = true; AbilityService gets applyNerfs(e, nerfId) hook with an empty "RandomReattachment" comment branch. Also skip NerfsPending powers in Draft line 193 (F5). Keep Teleport out of AuctionPowers until it has 3 nerfs (prompt: no nerfs yet). Rejected: 3 placeholder nerfs (would be voted on and do nothing).


