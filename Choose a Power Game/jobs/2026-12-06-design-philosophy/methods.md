# Methods: design philosophy from the reference folder

## Reading order (keep context small)
1. `reference/Action Battle/` : Overview, then 4 Weapons and Tools, 5 VFX, 6 UI, 7 Lighting, Changelog
   (read the Quick summary of each first; skip other style folders).
2. `reference/VFX Method.md`, `reference/VFX Recipes.md`, `reference/Character and Model Design Method.md`
   (Map notes only for a one-line mention: arenas are not this job).
3. `reference/Screenshots/Catalogue.md`, then open only S05 (the one Action Battle picture) and 2-3 model renders
   (`reference/models/*/*/renders/*.png`, e.g. tesla, guardian, human-missile).
4. Code: read `reference/moves/CombatConfig.luau`, `Combat.luau`, `MoveFx.luau`, then one full power pair not in
   the place (e.g. `Inferno.luau` + `InfernoClient.client.luau`); for the rest, Grep for differences from
   power-standards.md (cooldown handling, remotes, hitbox calls) rather than reading whole files.
5. One Blender script (`reference/models/assets/tesla/build-tesla.py`) for the modelling method.
For a wide sweep, an Explore subagent may summarise many files; give it the hand-off line from the skill.

## Writing the doc
1. `docs/design-philosophy.md`: three sections (Visual & Aesthetic, Coding Architecture, Mechanics & Game Feel),
   each a few rules with numbers, source path per rule, "detail: docs/power-standards.md section N".
2. A "Clashes for the owner" list (reference vs power-standards.md / live place).
3. CLAUDE.md: one line under Rules ("Before conceptualising, scripting or modelling a power, read
   docs/design-philosophy.md"). Check size: `node scripts/check-handoff.js --claude-md`.
4. lessons.md: update the existing "Building a new power" rule to name both docs.
5. Reply to the user with the summary of the three sections (plain English).
