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
Edit list steps 1-4 done and saved (v116); step 5 (AuctionPowers / Auction.lua) and the full playtest left.

## Route so far
1. Mapped every place powers/nerfs live (see findings: F1-F6).
2. Asked the user how Draft and Auction should behave with only Teleport (see findings: D1, D2).
3. Re-checked F5 (no TestArena edit needed) and did edit steps 1-4 (see findings: F7).

## Next action
methods.md step 5: replace ReplicatedStorage.AuctionPowers with a single Teleport entry (Id "Teleport"), drop the 20-count assert, then check Auction.lua (lot count, SettingsVote "powers on auction" options) works with a 1-item pool. Then run the Playtest steps in methods.md and send the user the final reply.

## Read first
- jobs/2026-11-28-teleport-only/findings.md
- jobs/2026-11-28-teleport-only/methods.md

## Leads to re-check
- F8: unused `blind` frame in DraftClient and un-indented vote block in Draft.Run (cosmetic; decide whether to tidy).

## Results to reuse
- F7: server playtest confirmed AbilityRegistry, AbilityService and Draft all require without error, Powers = {Teleport}.

## Waiting on me
None.

## Don't redo
- The investigation in F1-F6, the user's answers D1, D2, and edit steps 1-4 (F7).

## Gotchas
- script_grep uses Lua patterns: "a|b" does not work, search one word at a time.
- Draft.Run now pairs nerfs with powers by position only if every power got a nerf; fine while only Teleport exists (no nerfs).
- script_read with a line range needs end_line_one_indexed_inclusive and should_read_entire_file = false.

## Studio/Blender state
- Place saved in Studio: yes, v116 at 2026-11-28 20:52
- Rojo in sync: not used
- .blend files: none
- Only in Studio (not in this folder): all game scripts

## Queue
None

## Chain so far
- Started by session e54975a5-5eeb-4a9b-881a-c008fba54c00 at 2026-11-28 20:40
- Hand-off #1 saved 2026-11-28 20:49 by session e54975a5-5eeb-4a9b-881a-c008fba54c00
- Resumed by session e2937acc-6027-4997-917d-565a5680e011 at 2026-11-28 20:50
- Hand-off #2 saved 2026-11-28 20:53 by session e2937acc-6027-4997-917d-565a5680e011
