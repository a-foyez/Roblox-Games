# Hand-off: teleport-only (remove old powers and nerfs)

## Goal
can you remove the old superpowers and nerfs. 

the only one to keep is the brand new teleportation one
Source: user message, 2026-11-28 20:40

## Done when
can you remove the old superpowers and nerfs. the only one to keep is the brand new teleportation one
Source: user message, 2026-11-28 20:40 (no separate criteria given; plus answers in D1, D2 from 2026-11-28 20:48)

## Don'ts
None given. Project rules apply (CLAUDE.md).
Source: user message, 2026-11-28 20:40

## Status
Investigation done and both design questions answered (D1, D2). No edits made yet.

## Route so far
1. Mapped every place powers/nerfs live (see findings: F1-F6).
2. Asked the user how Draft and Auction should behave with only Teleport (see findings: D1, D2).

## Next action
Edit ReplicatedStorage.AbilityRegistry: delete Juggernaut, PhaseDash, Shockwave, Leap and all 12 nerfs, drop the now-unused health/speed/jump helpers; then follow the edit list in methods.md.

## Read first
- jobs/2026-11-28-teleport-only/findings.md
- jobs/2026-11-28-teleport-only/methods.md

## Leads to re-check
- F5 (TestArena / TestArenaClient nerf UI): not read in full yet; read before editing.

## Results to reuse
None (no edits yet).

## Waiting on me
None.

## Don't redo
- The investigation in F1-F6 and the user's answers D1, D2.

## Gotchas
- script_grep uses Lua patterns: "a|b" does not work, search one word at a time.
- Draft.Run crashes on cards(offer, ...) if offer has nil entries, and vote/nerf steps index NerfPool[1..3].

## Studio/Blender state
- Place saved in Studio: no change made, nothing to save
- Rojo in sync: not used
- .blend files: none
- Only in Studio (not in this folder): all game scripts

## Queue
None

## Chain so far
- Started by session e54975a5-5eeb-4a9b-881a-c008fba54c00 at 2026-11-28 20:40
- Hand-off #1 saved 2026-11-28 20:49 by session e54975a5-5eeb-4a9b-881a-c008fba54c00
- Resumed by session e2937acc-6027-4997-917d-565a5680e011 at 2026-11-28 20:50
