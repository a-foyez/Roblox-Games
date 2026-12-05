# Hand-off: power-standards-4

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
Continues jobs/2026-12-05-power-standards-3/ (closed at its hand-off #3). docs/power-standards.md: sections 1-3, 5, 7 done (all 16 power rows). Sections 4, 6, 8 not written yet.

## Route so far
1. Old jobs: inventory (F2-F5), plan (D1-D3), group A into sections 1-3, 5 (F9).
2. Group B (all server modules) into sections 3 and 7 (F10-F13).
3. Laser Eyes and Teleport rows from AbilityService into section 7 (F14).

## Next action
Group C into section 4 (VFX and audio): grep for patterns rather than reading whole files. Start with ReplicatedStorage.LaserFx (208), WebFx (208), TeleportFx (151), then MoveFx (951, grep "function"/"Sound"/"Tween"/"ParticleEmitter"), then client scripts by grep ("Sound", "TweenService", "ParticleEmitter", "Beam", "Highlight", "Camera", "ContextAction"/"UserInputService"). Write findings into section 4 as you go. Hand off after ~2,500 lines.

## Read first
1. docs/power-standards.md (do not re-read scripts already covered)
2. jobs/2026-12-05-power-standards-4/findings.md
3. jobs/2026-12-05-power-standards-4/methods.md

## Leads to re-check
F2-F5 (script list and models): re-run the line-count execute_luau only if a script path fails to read.

## Results to reuse
docs/power-standards.md sections 1-3, 5 and 7 (all 16 rows).

## Waiting on me
None

## Don't redo
Inventory (F2-F5). Group A (F9), group B (F10-F13) incl. all of Guardian, Laser/Teleport rows (F14): their content is in docs/power-standards.md.

## Gotchas
- Bash: no backslash line continuations; the stay-in-project hook also blocks sed address ranges like '/^## X/,/^## Y/p' (reads them as paths): use Grep or line numbers instead. Put multi-step node code in a .js file in the job folder.
- Bash: run from the project root with project-relative or literal paths; temp files go in the job folder (the hook blocks $TEMP and ../..; rm of $VAR/* is blocked). No Python: use node.
- System prompt fills ~45% of context: read about 2,000-3,000 lines of Luau per chat, then hand off. Remaining groups: C client scripts + FX modules (~9,000 lines: 2 chats, grep for patterns); D models (methods "Inspect a power model" for all 14 in F5) + WebShooter.blend; E write sections 6-8 and finish.
- Read-only job: write nothing in Studio. Don't pitch new powers.

## Studio/Blender state
- Place saved in Studio: not changed by this job
- Rojo in sync: not used
- .blend files: none made; existing ones in jobs/2026-12-01-web-shooter/assets/
- Only in Studio (not in this folder): all game scripts and models (read-only here)
- docs/power-standards.md updated (committed with this hand-off)

## Queue
None

## Chain so far
- Started by session 3a34d939-2877-499f-9f06-5077ec806b94 at 2026-12-05 18:21 (continues jobs/2026-12-05-power-standards-3/)
- Hand-off #1 saved 2026-12-05 18:22 by session 3a34d939-2877-499f-9f06-5077ec806b94
- Resumed by session 4c1583fe-e595-44fa-ab1e-84a6a5b3212e at 2026-12-05 18:25
