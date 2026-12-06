# Methods: design philosophy from the reference folder

## Deep pass (hand-off #2): every design-relevant file group, nothing skimmed by headings only
Goal of each step: write findings (F-numbers, source path) and tick the Coverage table in findings.md. Read images
with the Read tool (it shows them). Use Explore/general-purpose subagents for big sweeps; every brief must include:
"If you get a context checkpoint note, finish your current item and return a report starting
`AGENT HAND-OFF (PARTIAL):` with what is done, what is left and where results are written." Subagents write their
notes to `jobs/2026-12-06-design-philosophy/notes-<step>.md` (project folder; the hook blocks the scratchpad) so the
main chat reads conclusions, not raw files.

1. **Text, in full** (main chat or one agent): `reference/VFX Recipes.md` (38 KB, approved recipes: most important),
   `reference/Character and Model Design Method.md` (all sections, esp. 3 Build, 7 Import, 8 Aura/VFX, 9 Sounds,
   worked example), `reference/VFX Method.md` section 11, `reference/00 START HERE.md` (re-read in full: model shapes,
   FBX settings), `reference/Map Design Method.md` + `Map Recipes.md` (arena rules for a 1v1v1v1 fight: summary only),
   every `models/*/*/*.md` or json spec if present. Other style folders: Changelogs only, to spot rules moved to methods.
2. **Screenshots:** `reference/Screenshots/Catalogue.md`, then look at S05 and every screenshot the catalogue links to
   fighting, VFX, weapons, characters or arenas (not just Action Battle). Write what each teaches in one line.
3. **Model renders:** for every folder in `reference/models/{assets,characters,effects,arenas}/` look at its renders
   (at least the front/main one; all for guardian, werewolf, tesla, inferno, lucille, impale-trident). Note shape
   language, bevel size, zone count, palette, how blocky.
4. **Blender build scripts:** read 3 in full (`models/assets/tesla/build-tesla.py`, `models/characters/guardian/...`,
   `models/effects/inferno/...`), then Grep all `build-*.py` for bevel, modifiers, shade_flat/smooth, materials,
   export settings, poly counts. Write the build recipe as numbered steps in findings.
5. **Blender files (if the Blender MCP is connected, ToolSearch "Blender"):** open 2-3 `.blend` files read-only
   (get_objects_summary, get_object_detail_summary, a viewport screenshot); never save over them.
   If Blender is closed, ask the owner to open it, or note "not checked".
6. **Code, in full:** read `reference/moves/Combat.luau`, `CombatConfig.luau`, `MoveFx.luau`, `MoveAnims*`,
   `Ragdoll*`, `TestDummies*`, and two full power pairs (Inferno + InfernoClient, Lucille + LucilleClient). Then for
   EVERY `reference/moves/*.luau`, compare with the live place's script of the same name (Studio MCP script_read; in
   Edit mode; Play mode blocks execute_luau): same / reference newer / place newer, and list differences in patterns.
7. **Animations:** `reference/animations/build_moves.py` and `pack_moves.js` (how clips are made: rest poses, timing,
   easing), preview images; mp4s can't be watched: note them.
8. **Rewrite `docs/design-philosophy.md`:** fold in everything new (keep it under ~200 lines; detail goes to
   power-standards.md with a source). List anything that changes an already-approved rule as a new "Clash" for the
   owner (D2). Update the Coverage table to 100% (each group read, or skipped with a reason).
9. Reply with what changed, in plain English.

## Reading order used in hand-off #1 (done)
Action Battle notes, VFX Method 1-10, Character method headings, power-standards.md.
