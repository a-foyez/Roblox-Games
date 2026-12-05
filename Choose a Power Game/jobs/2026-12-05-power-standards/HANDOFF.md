# Hand-off: power-standards

## Goal
"this is a gemini prompt. follow it closely but do what is best. the main goal is to learn the existing powers, design (including how the models look), how they work. so that you can produce to the same level. they are all made with claude through blender. i want you to learn to create the models to the same level."

Pasted prompt: "Scan our project directories (including ServerScriptService, ReplicatedStorage, and StarterPlayerScripts) to read the existing Luau scripts for the superpowers we already have in the game.
Your ONLY task is to learn and document how these powers are designed and coded. Do NOT pitch, suggest, or write any new superpowers or scripts.
Analyze the files and output a comprehensive breakdown of our "Superpower Architecture." Focus on:

1. Code Structure: How are the abilities modularized? How do the client and server communicate (RemoteEvents/RemoteFunctions)?
2. Mechanics & Variables: How are cooldowns, hitboxes, damage, and visual/audio effects standardized across the scripts?
3. Design Philosophy: Based on the existing powers, what is the baseline power level, and how are the drawbacks/nerfs balanced?

Output this as a set of rules and coding guidelines so that when I ask you to build a new power later, you know exactly what standards to follow."
Source: user message, 2026-12-05 17:43

## Done when
"Output this as a set of rules and coding guidelines so that when I ask you to build a new power later, you know exactly what standards to follow."
Source: user message (pasted prompt), 2026-12-05 17:43

## Don'ts
"Do NOT pitch, suggest, or write any new superpowers or scripts."
Source: user message (pasted prompt), 2026-12-05 17:43

## Status
Closed at hand-off #3, continued in jobs/2026-12-05-power-standards-2/

## Route so far
1. Read docs/lessons.md (F7) and web-shooter job notes on the Blender pipeline (F6, F8).
2. Listed all scripts with line counts and all ReplicatedStorage models (F2-F5).
3. Chose the deliverable and reading plan (D1-D3).
4. Read group A and wrote docs/power-standards.md sections 1-3, 5 (F9).

## Next action
Read group B (server power modules, F2) with methods.md "Read a group": short ones first (Meditation, Shuttle, Ballista, ComboBoxer, WebShooter, Beast, BearTrap, Shield, Shockwave), skim Guardian last. Add per-power rows to section 7 and confirm/extend the hitbox, Gap and validation rules in sections 2-3. Hand off after ~2,500 lines.

## Read first
1. docs/power-standards.md (already written; do not re-read group A scripts)
2. jobs/2026-12-05-power-standards/findings.md
3. jobs/2026-12-05-power-standards/methods.md

## Leads to re-check
F2-F5 (script list and models): re-run the line-count execute_luau only if a script path fails to read.

## Results to reuse
docs/power-standards.md sections 1-3 and 5 (from group A).

## Waiting on me
None

## Don't redo
Inventory of scripts and models (F2-F5). Group A scripts (AbilityRegistry, AbilityService, Combat, CombatConfig, CanFight, PowerBar): their content is in docs/power-standards.md. Reading docs/lessons.md beyond the normal start rule.

## Gotchas
- System prompt fills ~45% of context: read about 2,000-3,000 lines of Luau per chat, then hand off. Planned groups: A core (Next action); B server power modules (14, ~4,800 lines: read Guardian last, skim); C client scripts + LaserFx/WebFx/TeleportFx (~9,000 lines: read in 2 chats, grep for patterns rather than whole files where possible); D models (methods "Inspect a power model" for all 14 in F5) + WebShooter.blend; E write sections 6-8 and finish.
- Read-only job: write nothing in Studio. Don't pitch new powers.

## Studio/Blender state
- Place saved in Studio: not changed by this job
- Rojo in sync: not used
- .blend files: none made; existing ones in jobs/2026-12-01-web-shooter/assets/
- Only in Studio (not in this folder): all game scripts and models (read-only here)
- docs/power-standards.md is new (committed with this hand-off)

## Queue
None

## Chain so far
- Started by session 097dc30c-c0c2-49b7-bf30-b959d3fa539c at 2026-12-05 17:48
- Hand-off #1 saved 2026-12-05 17:52 by session 097dc30c-c0c2-49b7-bf30-b959d3fa539c
- Resumed by session 6ca6b3ab-76bb-4c37-b199-2a63c870c264 at 2026-12-05 17:53
- Hand-off #2 saved 2026-12-05 17:51 by session 6ca6b3ab-76bb-4c37-b199-2a63c870c264
- Resumed by session e0f91018-b078-49f7-a551-84d7fc9fd52a at 2026-12-05 17:52
- Closed, continued in jobs/2026-12-05-power-standards-2/
