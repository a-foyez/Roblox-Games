# Notes 1b: reference text pass, rest (agent, 6 Dec 2026)

Follows notes-1-text.md; no repeats. Paths are under `reference/`.

## Arena GUIDE.md (7, `models/arenas/*/export/GUIDE.md`), shared rules
- One FBX + one `colour-<arena>.luau`; run it in the command bar with the model selected; never rename meshes (colour comes from the hex at the end of each name; import loses colours). Script restores true size, anchors all, sets Roblox materials, PreciseConvexDecomposition on solids, barriers, slip zones, ladder trusses, lighting. Import may arrive turned 180 degrees: fine.
- Heights given from the fight floor (= 0). Floors: round 204 (colosseum, beach, moon base), square 180 (farm), deck 270x120 (cargo ship), street 240x135 (ghost town), two 180x80 roofs + 20 gap + 3 bridges (highrise).
- Kill zone: -12 (beach, cargo), -10 (ghost town), -40 (highrise, under -32 scaffolding); walled arenas need none (add a deep safety net only).
- Height limit +80 (ghost town +100); only cargo ship has a ceiling mesh; elsewhere the game must stop players above it.
- `Barrier_*` = solid invisible walls on arena edges only, up to the limit. `SlipZone_*` = invisible non-colliding boxes tagged `SlipZone` (about 10 studs over each unreachable top): walkers pushed off, flyers pass. Needs `SlipZone.client.luau` (StarterPlayerScripts) + `SlipZone.server.luau` (ServerScriptService, exploiter backstop). Rule: every standable surface is reachable without powers, or a slip zone (colosseum, highrise GUIDE).
- `Ladder_*` are looks; script adds invisible TrussParts. `Deco_*` (and `City*`) never collide; exception: colosseum avatar statues solid, Slate, DoubleSided.
- No spawn points in any model; place spawns on the fight floor.
- Separate meshes kept for later map events: crane (highrise), rocket (moon base), windmill sails (farm).
- Quirks: moon ground needs DoubleSided or shows holes; colosseum darkens/saturates hex (`SATURATION`, `DARKEN`) so Studio light doesn't wash it out; Default hull fills gaps between pieces (invisible floor), hence PreciseConvexDecomposition.
- Tris 31k-119k; lighting sunny midday except ghost town (dusty haze) and moon (black starfield, no sun, haze off, bright ambient).

## JSON files (`models/**`), by kind
- **layout.json** (most): `note` string states axes + origin, then `pieces` keyed `<Group>_<Name>_<HEX>` with `size`, `tris`, and either `offset` (from a body part centre, `part`: RightHand/LeftLowerArm, built for a scale-1 block R15; scale with the character) or `centre` (in a rig frame, `rig`), optional `place`, `color`. Extras per asset: `pivots`, `shut_deg`, `gun_pivot`, `fuseTips`, `rows`, `limb_tip`, `stance` (euler degrees per joint).
- Axes: weapons/assets in Roblox axes, tip/aim along -Z (BattleAxe, Lucille, Trident, Racket, DeployableUnit); characters and ManaBallista in Blender axes (-Y or +Y forward, Z up). Always read the note first.
- Effect layouts (DiamondCrusher, HumanMissile) = bare map of unit-sized pieces (largest side ~1) with size+tris, scaled by code. Inferno/SetAblaze add `layers`/`orbLayers`/`beamLayers`: `[hex, n, n, n]` per shell, outer dark to inner white (field meaning not stated; guess scale/transparency/brightness).
- **clips.json** (Guardian, Tesla, DeployableUnit): `Fps` 60, `Joints`, `Pivots`, `Clips{name:{Length, Frames[]}}`; each frame is a flat number list per joint (rotation only for Guardian, 3 per joint; pos+rot, 6 per joint, for Tesla/Deployable); optional `Drives`, `HideY`, `Pieces` per joint.
- **avatar-joints.json** (colosseum statue): R15 joints with part0/part1 and world pivot (= Attachment0 position), Studio coords Y up.
- **figures.json** (diamond-crusher): raw board figures (verts, quad faces, RGBA colour) per stage (windup...).

## Changelogs (`<Style>/<Style> - Changelog.md`)
- Action Battle, Cozy Casual, Horror, Plain: header only, no entries.
- Bright and Fun: the only one with entries. Superpower-relevant: 5 Dec 2026, Superpower `Style.md` ground smash: impacts never use circles, rings, ground lines or spheres; use broken ground plates, rock chunks, dust ("that style I've explicitly prohibited"). 22 Nov 2026, Superpower `Style.md` arenas: unreachable tops get SlipZone boxes, Barrier walls only on arena edges. 15 Nov 2026 V19 immune: chunky pieces removed. Rest is Beast Busters.
- **Answer to the key question:** "Superpower" is filed as a **Bright and Fun** game everywhere (B&F Changelog, M07-M13 headers, B&F 3/4/5 notes S69, S75, V22-V24). No file says B&F recipes may be used by an Action Battle game; the Action Battle notes never mention Superpower or any recipe. START HERE says "Never mix styles", "One style per game", and recipes start "from the nearest recipe in the same style" (VFX Recipes, Map Recipes summaries). START HERE's table puts "fighting, sword, PvP, battle games" under Action Battle. **CLASH:** our game is Superpower's descendant (B&F lineage) but fits Action Battle by genre; reusing V22-V24 / M07-M13 for an Action Battle game breaks one-style-per-game. Owner must pick the style (START HERE: "Not sure which style? Ask the owner").

## Map Recipes M01-M06 (`Map Recipes.md`), all Bright and Fun + Supercell-like, Beast Busters, squad last-standing on 550/360 maps
- M01 Golden Meadow: pinwheel hub (4 turned quarters = fair routes), moat + bridges, gem spawner centre; "pure ocean" edge; props square to grid.
- M02 Treasure Island: M01 pinwheel on stepped coasts, same piece counts; far islets 20+ studs off so unjumpable.
- M03 Sky Temple: floating islands over clouds; golden hour refused (glare), midday light kept.
- M04 Golden Heaven: Golden Cross layout; each layout "a bit more unique"; no shadow; fewer trees in the centre.
- M05 Castle: walled courtyard in moat; empty at 129 props, filled maps run 300-530 props of many kinds; edges not "too square-like".
- M06 Frostfall: icy moats; flat ice bridges; one dark water colour; matte sea with sparse ripples; sea runs past the fog.
- CLASH: all are large squad maps with gathering; this game is a 1v1v1v1 arena (M07-M13 shape fits better).
