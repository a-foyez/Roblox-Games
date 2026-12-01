# Hand-off: Web-shooter (Spider) power

## Goal
"this is a gemini prompt. take it as a guide but if anything can be done better, do it your way, but still focus on quality."
The pasted prompt (guide, not strict):
Quality-First Directive: Prioritize visual fidelity, mechanical polish, and custom 3D craftsmanship over speed or shortcut approximations. Do not build the web-shooters out of basic stacked Roblox primitive parts, and do not take shortcuts with generic placeholders. Use Blender (via Blender MCP / Python `bpy` script) to model, UV-unwrap, and export custom `.fbx` meshes (`MeshPart`) with proper scale, transforms applied, and baked PBR/material zones, then import them into Roblox Studio (`File -> Import 3D`) and configure `SurfaceAppearance` / `Neon` accents.
Build a Spider-Man superpower module for my Roblox arena game using the two attached reference images (`web-shooter prop sheet` and `web VFX sheet`).
1. Custom 3D Wrist Web-Shooter Prop (Built in Blender -> Exported as `.fbx`):
* Model the wrist web-shooter in Blender to faithfully match the attached prop sheet: a contoured, segmented matte charcoal-black wrist cuff, 3 beveled/layered crimson-red metallic armor plates on the back/outer wrist, two detailed cylindrical silver fluid cartridges with retaining clamps along the sides, and an angled silver hexagonal emitter nozzle with a recessed glowing cyan core on the inner/palm side of the wrist.
* Keep clean low-to-mid poly game-ready topology (under 5,000 triangles), apply all transforms (`Scale 1, 1, 1`), set proper origin alignment, and export as `.fbx` for Roblox Studio's 3D Importer (`MeshPart` + `SurfaceAppearance` PBR maps, with the cyan emitter core separated or accented so it renders as bright glowing `Neon` `#00E5FF`).
* Weld (`WeldConstraint`) fitted copies to both `RightLowerArm` and `LeftLowerArm` when the power is equipped, with a precisely positioned `NozzleAttachment` at the tip of each cyan core.
2. Custom VFX Meshes & Layered Effects (Blender + Studio VFX):
* Muzzle Flash: At `NozzleAttachment` on every cast, combine crisp concentric cyan/white shockwave ring meshes/billboards with high-velocity radial spark streaks (`ParticleEmitter`) matching the left panel of the VFX sheet.
* Web Line (`Beam`): Connect `NozzleAttachment` to the hit point using multi-layered `Beam` instances—a thick braided white core strand paired with thinner bright cyan glowing energy filaments spiraling around it (matching the center panel).
* Web Impact Splat: Build a custom radial geometric spider-web splat mesh/decal in Blender (or multi-layered custom texture `MeshPart`) with crisp white web strands and a glowing cyan shockwave ring at the center (matching the right panel) that conforms to the hit surface and fades out smoothly after 1.5 seconds.
3. Abilities, Physics & Feel (Client-Server Split via RemoteEvents):
* Web Swing (`Hold Q` or `Hold LMB`): Raycast from camera center up to 160 studs. On hit, fire a web line from the dominant wrist nozzle and create a responsive pendulum swing (`RopeConstraint` + `VectorForce` air-steering) with smooth camera FOV scaling and a momentum-preserving upward/forward release boost when letting go.
* Web Zip / Pull (`E`): Raycast from camera center up to 120 studs.
   * Arena Obstacle/Surface Hit: Rapidly launch/zip the player toward the impact point (`LinearVelocity` / `AlignPosition`), smoothly damping momentum right before arrival so the player doesn't clip or bounce awkwardly.
   * Opponent/Dummy Hit: Deal light impact damage, yank them toward the player (or root/slow them briefly), and trigger the radial web-splat impact effect on their torso.
* Web Shot (`R` or `Tap LMB`): Fire a fast-moving webbed projectile bolt from alternating wrists toward camera-center aim. On hit, deal damage and apply a brief slow + radial web-splat visual on the target.
* Procedural Pose & Animation: Include smooth CFrame/Motor6D arm-aiming poses (extending the firing wrist forward during swings, zips, and shots) and a dynamic airborne tuck/swing pose while swinging.
4. Architecture, Verification & Nerf Hook:
* Follow my existing Rojo project structure (`ReplicatedStorage` shared config/remotes, `ServerScriptService` authoritative hit/damage/physics validation, `StarterPlayerScripts` client input/camera/VFX).
* Visually inspect the Blender render/viewport and the imported Roblox Studio asset to verify alignment, scale on an R15 rig, and VFX timing before finishing.
* Include a clean modular toggle function `SetNerfEnabled(enabled: boolean)` (left stubbed for now) so I can wire up the Gwen falling nerf later.
Source: user message, 2026-12-01 19:45 (with two attached images, described in findings.md F1/F2)

## Done when
Not stated word for word. From the prompt: "Visually inspect the Blender render/viewport and the imported Roblox Studio asset to verify alignment, scale on an R15 rig, and VFX timing before finishing."
Source: user message, 2026-12-01 19:45

## Don'ts
"Do not build the web-shooters out of basic stacked Roblox primitive parts, and do not take shortcuts with generic placeholders." Also: "take it as a guide but if anything can be done better, do it your way, but still focus on quality." Project rules: no Rojo yet (edit the live place via Studio MCP), server-authoritative, --!strict.
Source: user message, 2026-12-01 19:45; CLAUDE.md

## Status
Started 2026-12-01 19:48. Nothing edited in Studio or Blender. Handed off at the 50% checkpoint right after reading past job notes (the two reference images filled most of the context).

## Route so far
1. Read jobs/2026-11-28-laser-eyes-2 notes for how powers are built (findings F3-F6).
2. Confirmed Studio is open in Edit mode (F7). Blender MCP tools are listed but not yet tested (L1).

## Next action
Ask the user to re-attach the two reference images (or save them into jobs/2026-12-01-web-shooter/refs/), and to pick keys (Waiting on me W1). While waiting: read in Studio ReplicatedStorage.AbilityRegistry, ServerScriptService.AbilityService (Actions, OnServerEvent handler, Hold support D8 from laser-eyes-2), and DraftClient's Powers section (script_grep "Laser" to find it), then write the design D1-D8 into findings.md.

## Read first
1. jobs/2026-12-01-web-shooter/findings.md
2. jobs/2026-11-28-laser-eyes-2/findings.md (F1-F10, D7, D8: how a held power is wired)
3. jobs/2026-11-28-laser-eyes-2/methods.md (playtest steps)

## Leads to re-check
- L1: Blender MCP works (get_objects_summary). Needs Blender open with the MCP bridge (docs/mcp-setup.md).
- L2: Keys in use (Q dash, E LaserEyes, F Teleport, LMB sword) still true: script_grep "KeyCode" in Studio.

## Results to reuse
None yet.

## Waiting on me
- W1: Key choice. The prompt's Q (swing) and E (zip) are taken: Q is dash, E is Laser Eyes (F5). LMB is the sword. Suggest: swing = hold Space while airborne or hold a free key (e.g. G), zip = Z or X, shot = R (free). Ask the user.
- W2: Re-attach the two images (they could not be copied into the project; the hook blocks reading the temp folder).

## Don't redo
Reading laser-eyes-2 notes (summarised in findings F3-F6).

## Gotchas
- The stay-in-project hook blocks any path outside the project folder, including the chat's temp image folder.
- The project hook blocks Bash commands containing backslashes; write files with Write/Edit.
- Images cost a lot of context: view them once, then rely on findings F1/F2.
- Blender exports: .fbx must be saved inside the project (e.g. jobs/2026-12-01-web-shooter/assets/) to stay within the hook.
- Roblox 3D Importer is a UI step (File > Import 3D); the MCP may not drive it. Check for an MCP or Open Cloud asset upload route (Studio skill rbx-import-asset) before asking the user to click.

## Studio/Blender state
- Place saved in Studio: yes, nothing changed this job (last saved v122 by laser-eyes-2)
- Rojo in sync: not used
- .blend files: None
- Only in Studio (not in this folder): all game scripts (unchanged this job)

## Queue
None

## Chain so far
- Started by session 41b1a461-ded3-471c-b68d-117dae1685d6 at 2026-12-01 19:48
- Hand-off #1 saved 2026-12-01 19:52 by session 41b1a461-ded3-471c-b68d-117dae1685d6
