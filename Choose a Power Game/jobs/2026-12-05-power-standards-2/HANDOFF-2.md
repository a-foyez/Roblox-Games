# Hand-off: power-standards-2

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
Continues jobs/2026-12-05-power-standards/ (closed at its hand-off #3). docs/power-standards.md: sections 1-3, 5 done; section 7 has 11 of 16 powers (F10, F11). Sections 4, 6, 8 not written.

## Route so far
1. Old job: inventory (F2-F5), plan (D1-D3), group A into sections 1-3, 5 (F9).
2. This job: group B part 1 (Meditation, Shuttle, Ballista, ComboBoxer, WebShooter, Beast) into section 3 and section 7 (F10).
3. Group B part 2 (BearTrap, Shield, Shockwave, Missile, Tesla) into section 3 and section 7 (F11).

## Next action
Read the rest of group B with methods.md "Read a group": Turret 479, Mirage 492, then skim Guardian 1017 (read in 2-3 ranges). Add their rows to section 7 (replace its line listing Turret, Mirage, Guardian as still to do) and only NEW patterns to section 3 (it is already long: check before adding). Then find Laser Eyes and Teleport inside AbilityService (script_grep "Laser"/"Teleport") for their rows. Then group C. Hand off after ~2,500 lines; the next hand-off is #3 of this folder, so it closes this folder and starts a new one.

## Read first
1. docs/power-standards.md (do not re-read scripts already covered)
2. jobs/2026-12-05-power-standards-2/findings.md
3. jobs/2026-12-05-power-standards-2/methods.md

## Leads to re-check
F2-F5 (script list and models): re-run the line-count execute_luau only if a script path fails to read.

## Results to reuse
docs/power-standards.md sections 1-3, 5 and 7 (11 rows).

## Waiting on me
None

## Don't redo
Inventory (F2-F5). Group A (F9), group B part 1 (F10) and part 2 (F11) scripts: their content is in docs/power-standards.md.

## Gotchas
- Bash: run from the project root with project-relative or literal paths; temp files go in the job folder (the hook blocks $TEMP and ../..; rm of $VAR/* is blocked). No Python: use node.
- System prompt fills ~45% of context: read about 2,000-3,000 lines of Luau per chat, then hand off. Planned groups: A core (Next action); B server power modules (14, ~4,800 lines: read Guardian last, skim); C client scripts + LaserFx/WebFx/TeleportFx (~9,000 lines: read in 2 chats, grep for patterns rather than whole files where possible); D models (methods "Inspect a power model" for all 14 in F5) + WebShooter.blend; E write sections 6-8 and finish.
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
- Started by session e0f91018-b078-49f7-a551-84d7fc9fd52a at 2026-12-05 17:58 (continues jobs/2026-12-05-power-standards/)
- Hand-off #1 saved 2026-12-05 17:58 by session e0f91018-b078-49f7-a551-84d7fc9fd52a
- Resumed by session a285342c-129a-4e40-b2e7-9e35a17e1947 at 2026-12-05 17:58
- Hand-off #2 saved 2026-12-05 18:11 by session a285342c-129a-4e40-b2e7-9e35a17e1947
- Resumed by session 50a6ae52-8eae-436c-aa7f-4ac9408a41aa at 2026-12-05 18:12
