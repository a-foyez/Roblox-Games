# Findings: test-arena map selection

## Facts
- F1 SETTLED: Terminal panel = StarterPlayerScripts.TestArenaClient; server = ServerScriptService.TestArena; teleport remote Remotes.TestTeleport. Source: script_read
- F2 SETTLED: ArenaTemplates holds 7 Models (Highrise, Farm, Colosseum, MoonBase, Beach, GhostTown, CargoShip), each with Spawns (4) and a KillZone; ArenaZones handles KillZone by tag, so clones work. Source: execute_luau, script_read ArenaZones
- F3 SETTLED: Test maps cloned to pivot + (0,10000,-index*50000), named Test_MapName, one per map, destroyed when no player is on it (onMap table). Freed by toPad (death/Apply/Reset/back to arena), leaving to lobby, Fighting change, PlayerRemoving. Source: TestArena edit
- F4 SETTLED: Client log ScrollingFrame + addLog removed; MAPS grid of buttons fires TestTeleport(mapName) and closes panel. Both scripts pass loadstring. Source: execute_luau
- F5 LEAD: Spawn lands +3 studs above a Spawns child after RequestStreamAroundAsync; not playtested. Source: code only

## Decisions
- D1: Reuse TestTeleport with a string arg instead of a new remote. Why: smallest change, same rate limit and canTest gate. Rejected: new remote (more wiring).
