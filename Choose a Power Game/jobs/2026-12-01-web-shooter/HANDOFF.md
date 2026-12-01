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
Closed at hand-off #3, continued in jobs/2026-12-01-web-shooter-2/
Started 2026-12-01 19:48. Nothing edited in Studio or Blender yet. Design direction set (D1 keys, D2 file layout). Hand-off #2 at the 50% checkpoint (the system prompt alone is ~45%, so each chat has little room: do one big step per chat).

## Route so far
1. Read laser-eyes-2 notes for how powers are built (F3-F6).
2. Studio open in Edit mode (F7); Blender MCP works (F8); keys in use listed (F5).
3. Read Registry, AbilityService and Mirage: newer powers use a server module + client script + CombatConfig pattern (F9, F10), chosen for this power (D2).
4. User chose Z swing / X zip / C shot (D1) and will save the reference images into refs/.

## Next action
1. Check jobs/2026-12-01-web-shooter/refs/ for the two images; view each once (they cost a lot of context) and add anything F1/F2 missed. If absent, work from F1/F2.
2. Build the wrist web-shooter in Blender (step 1 of the prompt): model to F2, under 5,000 tris, scale 1, save .blend + export .fbx into jobs/2026-12-01-web-shooter/assets/, render a viewport image to check. Write the exact steps into methods.md.
3. Before importing to Studio, load the Studio skill rbx-import-asset (list_roblox_skills) to find an MCP/Open Cloud import route.

## Read first
1. jobs/2026-12-01-web-shooter/findings.md
2. jobs/2026-12-01-web-shooter/methods.md

## Leads to re-check
None (re-checked 2026-12-01 19:51: Blender works F8, keys F5).

## Results to reuse
- F9: the power file pattern and where each piece lives (no need to re-read Mirage/AbilityService).

## Waiting on me
- W2: The user said they will save the two reference images into jobs/2026-12-01-web-shooter/refs/ (answer 2026-12-01 19:54). Not checked yet.

## Don't redo
Reading laser-eyes-2 notes (F3-F6); reading AbilityRegistry, AbilityService, Mirage (F9, F10); asking for keys (D1).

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
- Resumed by session 0d04b8aa-c0e3-4a8d-8bdc-b05077a8e181 at 2026-12-01 19:50
- Hand-off #2 saved 2026-12-01 19:56 by session 0d04b8aa-c0e3-4a8d-8bdc-b05077a8e181
- Resumed by session 2676a557-f4f4-4fe8-a074-be22cf276b63 at 2026-12-01 19:53
- Closed, continued in jobs/2026-12-01-web-shooter-2/
