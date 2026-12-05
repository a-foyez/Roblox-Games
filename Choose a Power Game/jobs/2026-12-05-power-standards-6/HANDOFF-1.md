# Hand-off: power-standards-6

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
docs/power-standards.md: sections 1-5 and 7 done; section 6 done except the Blender build method and the F19 lead. Left: WebShooter.blend into section 6, section 8 checklist.

## Route so far
1. Old jobs: inventory (F2-F5), plan (D1-D3), group A into sections 1-3, 5 (F9).
2. Group B (all server modules) into sections 3 and 7 (F10-F14).
3. Group C (FX modules, MoveFx, sounds, input, clips) into section 4 (F15-F17).
4. Group D Studio part: 14 models inspected into section 6 (F18); open lead F19.

## Next action
1. F19: script_grep "Neon" in ShieldClient, MissileClient, ComboBoxerClient; fix the LEAD note in section 6.
2. methods "Inspect the web-shooter .blend" (ToolSearch "Blender" first; ask before opening if Blender has unsaved work); replace the "Blender build method" placeholder line in section 6 with the steps seen (objects, modifiers, material slots, tri counts, export settings), plus the Quality-First rules in F8.
3. Section 8 checklist built from sections 1-7 (one tick-list: Registry, CombatConfig, module, client, remotes validation, VFX/audio, model, balance). Then the job is done: tell the user.

## Read first
1. jobs/2026-12-05-power-standards-6/findings.md (F6, F8, F18, F19)
2. jobs/2026-12-05-power-standards-6/methods.md ("Inspect the web-shooter .blend")
3. docs/power-standards.md section 6 (lines 296-345); for step 3 the section headings only, reading sections as needed

## Leads to re-check
F1 (Studio id): re-run list_roblox_studios. F19 (glow material at run time).

## Results to reuse
docs/power-standards.md sections 1-7.

## Waiting on me
None

## Don't redo
Inventory (F2-F5). Groups A, B, C (F9-F17). Model inspection of all 14 models (F18): numbers are in section 6.

## Gotchas
- Bash: no backslash line continuations; the stay-in-project hook blocks sed address ranges: use Grep or line numbers. Multi-step node code goes in a .js file in the job folder. No Python.
- System prompt fills ~45% of context: little room per chat; hand off at the next checkpoint.
- The shell clock (`date`) reads earlier than some older log times; use it anyway.
- Read-only job: write nothing in Studio or Blender (don't save the .blend). Don't pitch new powers.

## Studio/Blender state
- Place saved in Studio: not changed by this job
- Rojo in sync: not used
- .blend files: none made; existing ones in jobs/2026-12-01-web-shooter/assets/ (not opened yet)
- Only in Studio (not in this folder): all game scripts and models (read-only here)
- docs/power-standards.md section 6 updated (committed with this hand-off)

## Queue
None

## Chain so far
- Started by session 69cf8e4e-a64c-4b47-9a5c-2c676ecd95c0 at 2026-12-05 18:23 (continues jobs/2026-12-05-power-standards-5/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-05 18:24 by session 69cf8e4e-a64c-4b47-9a5c-2c676ecd95c0
- Resumed by session 96c7f4da-0cd5-46ed-9b50-83f9aad5463d at 2026-12-05 18:24
