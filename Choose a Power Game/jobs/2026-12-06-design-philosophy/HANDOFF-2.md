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

Reopened for a deep pass. Owner, 2026-12-06 ~16:22, after Claude admitted it had skipped screenshots, renders, Blender
files, code and VFX Recipes: "did you make use of all the resources, such as looking at the assets in blender and
code, and screenshots or other files important to design" then "yes. make it a very deep pass".
Done when (deep pass): every group in the findings.md Coverage table is read/looked at in full (or skipped with a
reason), and `docs/design-philosophy.md` is updated with what they teach, new clashes listed for the owner.
Source: those two owner messages, 2026-12-06 ~16:22-16:25.

## Status
First pass done 2026-12-06 16:15 (docs/design-philosophy.md, pointers in CLAUDE.md + lessons.md; owner settled 5
clashes: follow the reference, D3). Deep pass not started.

## Route so far
1. Reference folder was outside the project (hook blocks it); the user copied it to `reference/` (F1).
2. Inventoried it, read the index and Action Battle notes, VFX Method (F2-F6).
3. All reference powers exist in the live place (F4). Wrote docs/design-philosophy.md (D1, D2); owner chose the
   reference on all clashes (D3).

## Next action
Run the deep pass in methods.md, steps 1-9, in order. Start with step 1 (VFX Recipes.md).

## Read first
1. findings.md (this folder): F1-F6, Coverage table, D1-D3
2. methods.md (this folder): the deep-pass steps
3. docs/design-philosophy.md (the current output to extend)

## Leads to re-check
- None (F4 re-checked 2026-12-06 16:06). Step 6 re-compares code with the live place anyway.

## Results to reuse
- `reference/` (247 MB copy of the user's reference folder, git-ignored).
- docs/design-philosophy.md (first pass, owner-settled clashes at its bottom).

## Waiting on me
None

## Don't redo
- Inventory of `reference/` (F2); Action Battle notes (F6); VFX Method sections 1-10; the 5 settled clashes (D3).

## Gotchas
- stay-in-project hook blocks any path outside the project, including `..` from inside `reference/`: run Bash from the project root.
- Folder names have spaces: quote them ("reference/Action Battle/...").
- The index says: never browse Screenshots; pick from `reference/Screenshots/Catalogue.md`. Action Battle has only S05.
- No Python on this PC. Studio's execute_luau fails in Play mode; script_search/script_read still work. The Studio
  MCP id changes on restart: call list_roblox_studios first.
- Images are heavy on context: view renders at the smallest useful size and let subagents sweep the many folders.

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
- Hand-off #2 saved 2026-12-06 16:30 by session a488c88c-748b-4474-91a5-7d15ccdbba6f
- Resumed by session 6847bd46-e68d-41d2-b8c4-e4edbef11b60 at 2026-12-06 16:18
