# Findings: Teleportation power

Current state only, under 8 KB. Each fact has a source and is SETTLED or LEAD.

## Facts
- F1 SETTLED: Powers are data in ReplicatedStorage.AbilityRegistry (Powers table: Id, Name, Description, Cooldown, Key, NerfPool, OnApply). Self-check at lines 69-74 asserts every power has exactly 3 NerfPool ids that exist in Nerfs. Source: script_read 2026-11-28 20:10.
- F2 SETTLED: ServerScriptService.AbilityService runs active powers: Actions[id](player, e, hum, root) table (lines 124-144); remote handler lines 146-161 takes only (player, key: string), checks standing() + Cooldown. e.nerfs is a set of nerf ids. Source: script_read 20:10.
- F3 SETTLED: Client owns character physics. Server sends AbilityRemote:FireClient(player, "Blink", ...) and the client moves its own root (DraftClient lines 357-382). Keys sent by DraftClient lines 342-349: R and E only. Q = everyone's dash (MovementController). Source: script_read 20:11.
- F4 SETTLED: Keys in use: Q dash, R PhaseDash, E Shockwave. Source: F3 + registry.
- F5 LEAD: Draft/auction offers powers from ReplicatedStorage.AuctionPowers (separate list, line 9 has PhaseDash). Not read fully; check whether the draft also reads Registry.Powers. Source: script_grep 20:10.
- F6 LEAD: Arena wall names unknown (prompt says "Barrier" or "ArenaWall"). Check Workspace.TestArena and ReplicatedStorage.ArenaTemplates for wall part names/tags before coding the barrier check.
- F7 SETTLED: AbilityService has sphere() helper, inSafeZone(), hitDummies(). Source: script_read 20:10.

## Decisions (mine, not built yet)
- D1: Power Id "Teleport", Name "Teleportation", Key "F", Cooldown 8, range 120 studs. Why: R/E/Q taken (F4). Rejected: T (far from WASD).
- D2: Client (DraftClient input block) on F: camera:ViewportPointToRay(center of viewport), raycast 120 studs excluding own character, send abilityRemote:FireServer("F", hit.Position, hit.Normal-free). Server handler gets an optional 2nd arg `aim: unknown`; only Teleport reads it. Why: keeps one remote and one cooldown path.
- D3: Server validation in Actions.Teleport: aim must be a finite Vector3 within range+5 of root; re-raycast root->aim (exclude characters) and stop at the first hit; if the hit part is a barrier (CollectionService tag "Barrier", or name Barrier/ArenaWall), step 3 studs back along the hit normal (flattened) then raycast down 50 studs for ground; otherwise land on the hit surface + 3 studs up. Reject if no ground found or destination in SafeZone. Server then FireClient(owner, "Teleport", destCFrame) and FireAllClients("TeleportFx", from, to). Why: never trust the client (CLAUDE.md); client owns physics (F3).
- D4: VFX module ReplicatedStorage.TeleportFx (client-side): fold-in 0.25 s (character LocalTransparencyModifier/Transparency to 1, neon sphere + optional mesh "FoldMesh" shrinking to a dot, ParticleEmitter burst sucked inward, owner camera FOV +15 then snap), move, fold-out 0.3 s (reverse + ring shockwave + arrival squash via a quick root offset or Animation if an asset id is given). Uses placeholder Parts until assets exist; reads optional assets from ReplicatedStorage.TeleportAssets.
- D5: Nerf prep only: Teleport NerfPool = {} and AbilityRegistry self-check skips powers with NerfsPending = true; AbilityService gets applyNerfs(e, nerfId) hook with an empty "RandomReattachment" comment branch. Keep Teleport out of AuctionPowers until it has 3 nerfs (prompt: no nerfs yet). Rejected: 3 placeholder nerfs (would be voted on and do nothing).
