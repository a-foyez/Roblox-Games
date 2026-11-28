# Methods: teleport-only

## Edit list (in order) — steps 1-4 DONE (F7); 5 and 6 left (6 needs no edit, F5)
1. AbilityRegistry: keep only Teleport; Nerfs = {}; remove health/speed/jump helpers; keep self-check.
2. AbilityService: remove PhaseDash/Shockwave actions, shockwave/sphere/hitDummies (check no other use), old consts; fix header comment.
3. DraftClient: remove the "Blink" branch only (keep Knockback and Teleport).
4. Draft.Run: include NerfsPending powers; offer = up to 3 cards that exist; if power has no NerfPool skip vote, insert no nerf (Describe handles nil nerf). Check DRAFT_ROUNDS=2 with 1 power (second round offer is empty -> skip turn).
5. AuctionPowers: single Teleport entry; Auction.lua: check lot count / settings vote options with 1 power.
6. TestArena + TestArenaClient: read, make sure empty Nerfs/NerfPool is fine.

## Playtest
1. start_stop_play true, get_console_output, check no errors from AbilityRegistry/AuctionPowers asserts.
2. Stop play, save_place.
