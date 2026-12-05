# Hand-off: power-standards-5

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
docs/power-standards.md: sections 1-3, 5, 7 done; section 4 nearly done (FX modules, MoveFx, audio, shake, rules). Left: input/Highlight/anim grep for section 4, models (section 6), checklist (section 8).

## Route so far
1. Old jobs: inventory (F2-F5), plan (D1-D3), group A into sections 1-3, 5 (F9).
2. Group B (all server modules) into sections 3 and 7 (F10-F14).
3. Group C: LaserFx, TeleportFx, WebFx (F15); MoveFx + client sounds (F16) into section 4.

## Next action
Get the Studio id with list_roblox_studios. Finish section 4 with greps only: "ContextActionService", "UserInputService.InputBegan", "Highlight", "LoadAnimation", "MoveAnims.Props" across clients; read short ranges only where a pattern needs it, then drop the "Still to do" line at the top of section 4. Then group D: methods "Inspect a power model" for the 14 models in F5 (one execute_luau per 3-4 models), write section 6; then WebShooter.blend (methods). Hand off after ~2,500 lines read.

## Read first
1. docs/power-standards.md section 4 (sections 1-3, 5, 7 only if needed)
2. jobs/2026-12-05-power-standards-4/findings.md
3. jobs/2026-12-05-power-standards-4/methods.md

## Leads to re-check
F1 (Studio id): re-run list_roblox_studios. F2-F5 (script list and models): re-run the line-count execute_luau only if a script path fails to read.

## Results to reuse
docs/power-standards.md sections 1-3, 5, 7 and section 4 part 1.

## Waiting on me
None

## Don't redo
Inventory (F2-F5). Groups A, B, Laser/Teleport rows (F9-F14). LaserFx, TeleportFx, WebFx, MoveFx sounds/shake/rules, TeslaClient sound helper (F15-F16). Their content is in docs/power-standards.md.

## Gotchas
- Bash: no backslash line continuations; the stay-in-project hook blocks sed address ranges: use Grep or line numbers. Multi-step node code goes in a .js file in the job folder. No Python.
- System prompt fills ~45% of context: about 2,000-3,000 lines of Luau per chat, then hand off. script_grep caps at 50 matches.
- The shell clock (`date`) reads earlier than some older log times; use it anyway.
- Read-only job: write nothing in Studio. Don't pitch new powers.

## Studio/Blender state
- Place saved in Studio: not changed by this job
- Rojo in sync: not used
- .blend files: none made; existing ones in jobs/2026-12-01-web-shooter/assets/
- Only in Studio (not in this folder): all game scripts and models (read-only here)
- docs/power-standards.md and docs/lessons.md updated (committed with this hand-off)

## Queue
None

## Chain so far
- Started by session e01e9c59-01c7-44df-a565-3bf1b8787b70 at 2026-12-05 18:20 (continues jobs/2026-12-05-power-standards-4/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-05 18:20 by session e01e9c59-01c7-44df-a565-3bf1b8787b70
- Resumed by session 99243a7b-ffc4-44f2-bbc8-735427651646 at 2026-12-05 18:20
