# Hand-off: design philosophy from the reference folder

## Goal
"this is a gemini prompt. its basically exactly what i want you to do but take the best approach." The pasted prompt:
"I have uploaded a reference folder containing models, scripts, screenshots, and design assets used to create high-tier superpowers and assets for a Roblox arena battle game.
Your first task is to deeply analyze all of these files and synthesize a core "Design Philosophy" for our game. Please output a comprehensive summary of this philosophy, breaking it down into:
1. Visual & Aesthetic Standards: What is the art style, lighting, and detail level based on the screenshots and models?
2. Coding Architecture: How are the Luau scripts structured? Note any specific design patterns, modularity, event handling, or performance optimizations used.
3. Mechanics & Game Feel: How do the powers handle hitboxes, VFX, cooldowns, and player feedback?
Once you have established this design philosophy, you will adopt it as your permanent baseline. For all future requests where I ask you to conceptualize, script, or model a new superpower (like our Spider-Man web-shooters or Teleportation):
* Implicitly refer back to these reference files to match their exact quality and style.
* Write all new Luau code using the same architectural patterns found in this folder.
* Ensure new powers fit seamlessly into a high-intensity 1v1v1v1 arena environment.
Acknowledge you understand these instructions by outputting your analysis of the Design Philosophy now."
Source: user messages, 2026-12-06 ~15:40 (pasted Gemini prompt) and 15:58 ("Copied, go ahead")

## Done when
"output a comprehensive summary of this philosophy, breaking it down into: 1. Visual & Aesthetic Standards ... 2. Coding Architecture ... 3. Mechanics & Game Feel" and "adopt it as your permanent baseline".
Source: same pasted prompt. Claude's agreed plan (turn 1, user said "go ahead"): write `docs/design-philosophy.md`,
point to it from CLAUDE.md and `docs/lessons.md` so every future chat reads it, and give the summary in chat.

## Don'ts
"Do not generate any new powers yet."
Source: same pasted prompt. Also CLAUDE.md: CLAUDE.md under 60 lines, lessons.md under 150 lines.

## Status
Done 2026-12-06 16:15: docs/design-philosophy.md written; pointers in CLAUDE.md and lessons.md. Open: owner to settle the 5 clashes at its bottom.

## Route so far
1. Reference folder was outside the project (hook blocks it); the user copied it to `reference/` (F1).
2. Inventoried it and read the index (F2-F5).

## Next action
None: job done. Next: owner settles the clashes listed in docs/design-philosophy.md.
already in the live place (F4), comparing everything against `docs/power-standards.md`. Then write
`docs/design-philosophy.md` per D1/D2.

## Read first
1. findings.md (this folder)
2. methods.md (this folder): the reading order
3. docs/power-standards.md (skim headings; it is the existing, more detailed rulebook)

## Leads to re-check
- F4: which reference moves are missing from the live place (check with Studio MCP script_search, or say "unchecked").

## Results to reuse
- `reference/` (247 MB copy of the user's reference folder, git-ignored).

## Waiting on me
None

## Don't redo
- Inventory of `reference/` (F2) and reading `00 START HERE.md` (F3).

## Gotchas
- stay-in-project hook blocks any path outside the project, including `..` from inside `reference/`: run Bash from the project root.
- Folder names have spaces: quote them ("reference/Action Battle/...").
- The index says: never browse Screenshots; pick from `reference/Screenshots/Catalogue.md`. Action Battle has only S05.

## Studio/Blender state
- Place saved in Studio: not touched this job
- Rojo in sync: not used
- .blend files: none made (reference has 29 .blend, read-only references)
- Only in Studio (not in this folder): None

## Queue
None

## Chain so far
- Started by session 22db3543-59fa-4f2e-8162-186790ecd757 at 2026-12-06 15:58
- Hand-off #1 saved 2026-12-06 16:05 by session 22db3543-59fa-4f2e-8162-186790ecd757
- Resumed by session a488c88c-748b-4474-91a5-7d15ccdbba6f at 2026-12-06 16:04
