# Findings: design philosophy from the reference folder

Current state only, under 8 KB. Each fact has a source and is SETTLED (verified, will not change) or
LEAD (may have changed, re-check before relying on it). Rewrite or drop facts that go stale.

## Facts
- F1 SETTLED: Reference copied from `C:\Users\Abdul\Downloads\ClaudeReference\OneDrive_1_12-6-2026 (1)` to
  `reference/`; `.gitignore` has `reference/` (added by the user from Claude's command). Source: ls, tail .gitignore.
- F2 SETTLED: Contents (247 MB): 359 png, 66 md, 62 luau, 37 py, 29 blend (+27 blend1), 27 fbx, 22 json, 15 webp,
  13 jpg, 6 mp4, 4 js. Folders: style folders `Action Battle`, `Bright and Fun`, `Cozy Casual`, `Horror`, `Plain`
  (8 notes + Changelog each); method notes at the top (`Character and Model Design Method.md`, `VFX Method.md`,
  `VFX Recipes.md`, `Map Design Method.md`, `Map Recipes.md`); `models/{arenas,assets,characters,effects}/<name>/`
  each with `build-<name>.py` (Blender), `export/`, `renders/`; `animations/` (build_moves.py, pack_moves.js,
  baked.luau, previews); `moves/` (54 files: server module + `<Name>Client.client.luau` per power, Combat,
  CombatConfig, MoveFx, MoveAnims, Ragdoll, TestDummies...); `Screenshots/` (S01-S41 + Catalogue.md). Source: find.
- F3 SETTLED: It is the owner's own "Roblox Style Bible" (not third-party). Index rules: pick ONE style
  (fighting/PvP = **Action Battle**); priority owner's latest word > game's Style.md > style note > method notes;
  models built in Blender from bevelled blocks/wedges/6-8-sided cylinders, flat shading, no Subdivision/Skin/smooth
  spheres ("Roblox-made, a little blocky, not too blocky"); VFX built for the owner's VFX Studio plugin
  (EmitCount/EmitDelay/EmitDuration attributes) and ask the owner what he wants (lettered options) before any VFX;
  no gore; no crowded text; FBX export settings listed. Source: reference/00 START HERE.md.
- F4 SETTLED: Every power in `reference/moves/` is in the live place, incl. BattleDance, Bulldozer, ExplosiveBarrel,
  Impale, Inferno, Kickstar, Lucille, SetAblaze, Enraged, RageMeter (client scripts in PlayerScripts). Those 8 are only
  missing from power-standards.md section 7's table, so `moves/` is the place's own code, not new patterns.
  Source: Studio MCP script_search 2026-12-06 16:06 (place in Play mode).
- F6 SETTLED: Action Battle style: red #FF2A3A vs blue #2E9BFF glow, dark base #2A2230, steel #C8D0DA, white impact
  core; no blood; cool dim light so glows stand out; big readable health bars, little text. VFX dials: sharp
  slashes/shards/impact stars/shockwave rings; snap 0-0.05 s, burst 0.15-0.4 s, fade 0.3-0.6 s; Brightness 4-6 on
  hits only, nothing glows idle; dark smoke behind every hit; 30-60 particles per hit; every hit shake 0.6-1.2 studs,
  hit-stop 0.06-0.08 s, flash 0.1-0.15 s. Source: reference/Action Battle/0,4,5,6,7.
- F5 SETTLED: `docs/power-standards.md` (418 lines, power-standards jobs 1-6) already holds detailed code, VFX,
  audio, model and balance rules from the live place. Source: read 2026-12-06.

## Coverage (tick as each group is fully read; target 100%)
| Group | Status |
|---|---|
| 00 START HERE, Action Battle notes | read |
| VFX Method | read 1-10; 11 not |
| Character and Model Design Method | headings + section 6 only |
| VFX Recipes, Map notes, other style Changelogs | not read |
| Screenshots (S01-S58 + Catalogue) | not looked at |
| Model renders (27 folders) | not looked at |
| build-*.py (37) and .blend (29) | not read / not opened |
| moves/*.luau (62) vs live place | names matched only (F4), not compared |
| animations/ | not read |

## Decisions
- D1: Output = new `docs/design-philosophy.md` (the three sections asked for, short, pointing to power-standards.md
  for detail) plus a one-line pointer in CLAUDE.md and lessons.md. Why: a chat "I'll remember" is lost next chat;
  CLAUDE.md is read every session. Rejected: only answering in chat (not permanent); rewriting power-standards.md
  (it is verified against the live place; add to it only where the reference is newer).
- D2: Where reference and power-standards.md clash, follow the index's priority order and list the clash for the
  user to decide; never silently override. Why: index Step 3 and CLAUDE.md rule on user corrections.
- D3: Owner, 2026-12-06 16:20: "Follow the reference" for all 5 clashes in docs/design-philosophy.md. Applies to new powers;
  existing powers unchanged until asked. Noted at the top of power-standards sections 4 and 6.
