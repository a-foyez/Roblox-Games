# Notes 6b: reference/moves vs live place

Method: one read-only execute_luau pass (Edit mode) gave each live script's line count, byte length and a
checksum; the same checksum was computed on the 54 reference files. Equal checksum = identical text.
Where they differ, declared names (top-level locals/functions/table keys) were compared, not full text.

All 54 exist in the place. Differ (live is newer in every case: it is longer and adds features):

| Name | Ref lines | Place lines | Newer | One-line difference |
|---|---|---|---|---|
| BearTrap | 250 | 251 | place | adds a `hitFor` helper (small refactor of hit handling) |
| Combat | 278 | 329 | place | adds `Combat.kingSwing` and `Combat.kingHit` (King Engine power) |
| CombatConfig | 1010 | 1115 | place | adds `C.king*` (King Engine) and `C.crusherDamage/Wind` (Diamond Crusher) config |
| Missile | 400 | 405 | place | same functions; +5 lines of small tweaks inside them (not itemised) |
| MoveAnims | 2792 | 3300 | place | +508 lines of keyframe data (clips not itemised; live has Crusher*, Wolf*, Turret, Tesla) |
| MoveFx | 991 | 1017 | place | +26 lines, same top-level names (not itemised) |
| MoveFxRelay | 68 | 133 | place | adds server-side relay for Dash/DoubleJump/Jump/WallSlide/WallOff/WallKick with `besideWall`/`airborne` checks |

The other 47 match exactly (same checksum).

## bodyOf answer
Yes. Live CombatConfig has `C.segDist`, `C.bodyOf` and `C.solidRay` (reference has them too, lines 746, 754,
762). So the reference and the place agree: bodyOf lives in CombatConfig. power-standards.md saying "reach
bodyOf through Ballista" is the odd one out; treat it as a CLASH to settle (the owner settles clashes in
favour of the reference, so CombatConfig.bodyOf wins unless Ballista re-exports it).
