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
CLOSED 2026-12-03 20:24 at the user's request: "its fine close the job". The v233 playtest was not done. Earlier status: Built and saved (place v233), including the user's change from 20:19: "it should only teleport you once you click apply. move the apply and reset button below the map selection aswell. and when you click a map it should have the same highlight as the other selections". It compiles. Waiting on the user's playtest (solo and 2 players).

## Route so far
1. Found terminal UI (TestArenaClient) and server (TestArena); see findings: F1.
2. Maps = ReplicatedStorage.ArenaTemplates (7 maps, each with Spawns + tagged KillZone); see findings: F2.
3. Server: shared clone per map, freed when empty; see findings: F3, D1.
4. Client: log box removed, MAPS grid added; see findings: F4.
5. User change: map click selects + highlights, Apply teleports, buttons moved below maps; see findings: F6.

## Next action
Read the user's playtest report; fix anything they report (spawn height, map not loading, highlight, Apply flow).

## Read first
1. jobs/2026-12-03-test-map-select/findings.md

## Leads to re-check
F5 (untested in play).

## Results to reuse
Edits live in the place: ServerScriptService.TestArena (releaseMap, mapFor, toMap; TestTeleport takes a map name; TestLoadout takes a 3rd map arg) and StarterPlayerScripts.TestArenaClient (MAPS grid with chosenMap, Apply/Reset row at LayoutOrder 7).

## Waiting on me
User playtest: open the terminal, click a map and check it highlights like a power (no teleport yet); click Apply and check you land on it (try with and without a power picked); with 2 players pick the same map + Apply and check you see each other; fall off / die and check you return to the test arena pad.

## Don't redo
Both scripts' code changes (loadstring-checked, saved v233).

## Gotchas
Reset at the terminal respawns you on the pad and frees your map (by design). Apply with powers respawns you then sends you to the selected map; with no map selected it leaves you on the pad.

## Studio/Blender state
- Place saved in Studio: yes, v233 at 2026-12-03 20:20
- Rojo in sync: not used
- .blend files: none
- Only in Studio (not in this folder): the two script edits above

## Queue
None

## Chain so far
- Started by session b8493621-16cc-45ff-a3e6-a2ecb62483b6 at 2026-12-03 20:08
- Hand-off #1 saved 2026-12-03 20:16 by session b8493621-16cc-45ff-a3e6-a2ecb62483b6
- Resumed by session 5f565a72-d58a-4b00-aeea-df1f74a3dd71 at 2026-12-03 20:18
- Hand-off #2 saved 2026-12-03 20:22 by session 5f565a72-d58a-4b00-aeea-df1f74a3dd71
- Resumed by session cbed92b3-d6b3-4584-b1eb-f9e1529b869a at 2026-12-03 20:24
- Closed 2026-12-03 20:24 by session cbed92b3-d6b3-4584-b1eb-f9e1529b869a (user request; v233 playtest not done)
