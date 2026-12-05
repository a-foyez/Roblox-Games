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
docs/power-standards.md: sections 1-3, 5, 7 done (all 16 power rows); section 4 part 1 done (FX modules). Section 4 part 2 (MoveFx, clients, audio), 6 and 8 not written yet.

## Route so far
1. Old jobs: inventory (F2-F5), plan (D1-D3), group A into sections 1-3, 5 (F9).
2. Group B (all server modules) into sections 3 and 7 (F10-F13); Laser/Teleport rows (F14).
3. Group C part 1: LaserFx, TeleportFx, WebFx into section 4 (F15).

## Next action
Get the Studio id with list_roblox_studios (F1 changes on restart). Group C part 2 into section 4: grep, don't read whole files. MoveFx (951): script_grep "function MoveFx", "Sound", "Tween", "ParticleEmitter". Then grep all scripts for "Sound" / "SoundId" / "PlaySound" (audio is still unknown: none in the three FX modules), "FieldOfView"/"CameraShake"/"Camera", "Highlight", "ContextActionService"/"UserInputService", "MoveAnims", "LoadAnimation". Read short ranges only where a pattern needs it. Replace the "part 1 ... still to do" line at the top of section 4. Hand off after ~2,500 lines read.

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
Inventory (F2-F5). Groups A, B and the Laser/Teleport rows (F9-F14). LaserFx, TeleportFx, WebFx (F15). Their content is in docs/power-standards.md.

## Gotchas
- Bash: no backslash line continuations; the stay-in-project hook blocks sed address ranges like '/^## X/,/^## Y/p': use Grep or line numbers. Put multi-step node code in a .js file in the job folder.
- Bash: run from the project root with project-relative or literal paths; temp files go in the job folder. No Python: use node.
- System prompt fills ~45% of context: read about 2,000-3,000 lines of Luau per chat, then hand off. Remaining: C part 2 (MoveFx + client grep, 1 chat); D models (methods "Inspect a power model" for all 14 in F5) + WebShooter.blend; E write sections 6 and 8 and finish.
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
- Started by session 3a34d939-2877-499f-9f06-5077ec806b94 at 2026-12-05 18:21 (continues jobs/2026-12-05-power-standards-3/)
- Hand-off #1 saved 2026-12-05 18:22 by session 3a34d939-2877-499f-9f06-5077ec806b94
- Resumed by session 4c1583fe-e595-44fa-ab1e-84a6a5b3212e at 2026-12-05 18:25
- Hand-off #2 saved 2026-12-05 18:34 by session 4c1583fe-e595-44fa-ab1e-84a6a5b3212e
- Resumed by session e01e9c59-01c7-44df-a565-3bf1b8787b70 at 2026-12-05 18:18
