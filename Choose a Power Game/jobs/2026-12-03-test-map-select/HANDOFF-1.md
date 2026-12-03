# Hand-off: test-arena map selection

## Goal
can you add a map selection to the terminal. you can remove the bottom right output screen as i dont think its needed. it should just teleport you to the map if you select it, and if two players select the same map, it should teleport them to the same map
Source: user message, 2026-12-03 20:08

## Done when
it should just teleport you to the map if you select it, and if two players select the same map, it should teleport them to the same map
Source: user message, 2026-12-03 20:08

## Don'ts
None
Source: user message, 2026-12-03 20:08

## Status
Built and saved (place v232). Compiles; waiting on the user's playtest (solo + 2-player).

## Route so far
1. Found terminal UI (TestArenaClient) and server (TestArena); see findings: F1.
2. Maps = ReplicatedStorage.ArenaTemplates (7 maps, each with Spawns + tagged KillZone); see findings: F2.
3. Server: shared clone per map, freed when empty; see findings: F3, D1.
4. Client: log box removed, MAPS grid added; see findings: F4.

## Next action
Read the user's playtest report; fix anything they report (spawn height, map not loading, panel layout).

## Read first
1. jobs/2026-12-03-test-map-select/findings.md

## Leads to re-check
F5 (untested in play).

## Results to reuse
Edits live in the place: ServerScriptService.TestArena (releaseMap, mapFor, toMap; TestTeleport now takes a map name) and StarterPlayerScripts.TestArenaClient (MAPS grid).

## Waiting on me
User playtest: open the terminal, click a map, check you land on it; with 2 players pick the same map and check you see each other; fall off / die and check you return to the test arena pad.

## Don't redo
Both scripts' code changes (loadstring-checked, saved v232).

## Gotchas
Apply/Reset at the terminal respawns you on the pad and frees your map (by design).

## Studio/Blender state
- Place saved in Studio: yes, v232 at 2026-12-03 20:16
- Rojo in sync: not used
- .blend files: none
- Only in Studio (not in this folder): the two script edits above

## Queue
None

## Chain so far
- Started by session b8493621-16cc-45ff-a3e6-a2ecb62483b6 at 2026-12-03 20:08
- Hand-off #1 saved 2026-12-03 20:16 by session b8493621-16cc-45ff-a3e6-a2ecb62483b6
- Resumed by session 5f565a72-d58a-4b00-aeea-df1f74a3dd71 at 2026-12-03 20:18
