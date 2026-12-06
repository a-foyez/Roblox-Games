# Hand-off: design philosophy deep pass (continued)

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
Done 2026-12-06 16:40: deep pass 100% read and docs/design-philosophy.md rewritten (126 lines) with open clashes
C6-C12 and proposed picks. Owner said "Accept all" (~16:45); applied as settled 6-12 (old findings D4). Job closed.

## Route so far
1. Old job (jobs/2026-12-06-design-philosophy/): first pass wrote docs/design-philosophy.md; owner settled 5 clashes (D3).
2. Deep pass: 7 agents read text, screenshots, renders, build scripts, code, animations; 4 .blend opened (old F7);
   54 moves compared with the live place (47 same, 7 place-newer). Results in old folder notes-*.md.
3. Found 7 new clashes C6-C12 (old findings.md), biggest: every VFX recipe is Bright and Fun, none Action Battle (C6).
4. Last 10 renders viewed (notes-3b-renders.md): confirm C6/C8/C9/C11; mana-ballista + set-ablaze impacts match
   Action Battle dials; colosseum and moon-base round walled floors suit 1v1v1v1 (C10). Coverage now 100%.

## Next action
None until the owner answers C6-C12; then move each answered clash to "Settled clashes" in
docs/design-philosophy.md (C12 also: fix power-standards.md section 3 to say CombatConfig.bodyOf).

## Read first
1. jobs/2026-12-06-design-philosophy/findings.md (F1-F7, Coverage, C6-C12, D1-D3)
2. jobs/2026-12-06-design-philosophy/methods.md steps 8-9
3. docs/design-philosophy.md (current output)
4. The notes files, one at a time, while rewriting: notes-1-text, 1b-text, 2-screenshots, 3-models, 6-code,
   6b-compare, 7-animations, 3b-renders (all in jobs/2026-12-06-design-philosophy/)

## Leads to re-check
None

## Results to reuse
- jobs/2026-12-06-design-philosophy/notes-*.md (7 files, the deep-pass findings with sources)
- `reference/` (git-ignored Style Bible copy); docs/design-philosophy.md (first pass)

## Waiting on me
Owner's calls on clashes C6-C12, once they are listed in docs/design-philosophy.md.

## Don't redo
Everything in the old folder's Coverage table marked read/looked at/opened/compared; the 5 settled clashes (D3).

## Gotchas
- stay-in-project hook blocks paths outside the project (incl. `..` and the scratchpad): agents write notes in the job folder.
- Subagents hit their 50% checkpoint after ~10-20 images: one small group per agent, own notes file.
- Command-guard hook rejects shell patterns containing `\|`: use the Grep tool.
- PowerShell 5.1: pipe into `Set-Content -Encoding utf8` (positional args with -Encoding failed).
- Studio MCP id changes on restart: list_roblox_studios first.

## Studio/Blender state
- Place saved in Studio: not changed (only read-only execute_luau checksums)
- Rojo in sync: not used
- .blend files: 4 reference .blend opened read-only, not saved; Blender left on an empty unsaved scene
- Only in Studio (not in this folder): None

## Queue
None

## Chain so far
- Started by session 6847bd46-e68d-41d2-b8c4-e4edbef11b60 at 2026-12-06 16:24 (continues jobs/2026-12-06-design-philosophy/, closed at hand-off #3)
- Hand-off #1 saved 2026-12-06 16:26 by session 6847bd46-e68d-41d2-b8c4-e4edbef11b60
- Resumed by session 76d68feb-e2eb-4bd0-b875-8ba86535e49a at 2026-12-06 16:27
- Hand-off #2 saved 2026-12-06 16:33 by session 76d68feb-e2eb-4bd0-b875-8ba86535e49a
- Resumed by session 7ff2d989-9be2-494d-98c2-b90b07e059a7 at 2026-12-06 16:28
