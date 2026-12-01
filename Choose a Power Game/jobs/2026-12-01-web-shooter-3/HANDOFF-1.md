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
Started 2026-12-01 20:05 as the continuation of jobs/2026-12-01-web-shooter-2/ (closed at hand-off #3). Prompt step 1 (prop) is done: modelled in Blender (F11), uploaded as asset 79194680136249 (F15), set up in ReplicatedStorage.WebAssets.WebShooter with materials, pivot and NozzleAttachment (F16). Place saved v169. Not yet: fit on the arm (F17), VFX (step 2), abilities (step 3), scripts (step 4). The system prompt alone is ~45% of context, so each chat has room for one big step.

## Route so far
1. Power pattern read (F3, F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled in Blender as 4 per-material parts, 2,104 tris (F11, D3).
3. Uploaded via Open Cloud with user consent (F13, F15); inserted, scale was right, axes mapped and the model set up (F14, F16).

## Next action
1. Fit check (F17): put an R15 dummy (workspace.TestArena.Dummies or a fresh one) in Edit mode, clone WebAssets.WebShooter onto its RightLowerArm and LeftLowerArm with the F17 offsets, screen_capture close up from the side and the front, and adjust the offset/rotation until the cuff sits on the wrist with plates on the back of the hand and the nozzle on the palm. Record the final offsets in findings (turn F17 SETTLED). Remove the test copies after.
2. Then prompt step 2, the VFX: ReplicatedStorage.WebFx module (muzzle flash rings + spark ParticleEmitter at NozzleAttachment, layered Beams for the web line, a web splat). The splat and the braided beam need textures: render them in Blender as PNGs with alpha inside the project and upload them as Decal/Image assets (ask the user first: uploads are permanent).

## Read first
1. jobs/2026-12-01-web-shooter-3/findings.md
2. jobs/2026-12-01-web-shooter-3/methods.md

## Leads to re-check
- F17: the planned arm offset is untested (it is next action 1, so re-check it by doing it).

## Results to reuse
- F9: the power file pattern and where each piece lives.
- F16: the model's axes, pivot and nozzle; don't re-measure.
- F15: asset id 79194680136249; never re-upload.

## Waiting on me
None (W3 answered 2026-12-01 20:02: upload via Open Cloud; folder approved).

## Don't redo
Reading laser-eyes-2 notes, AbilityRegistry, AbilityService, Mirage (F3, F9, F10); asking for keys (D1); modelling (F11); uploading/inserting/setting up the model (F15, F16).

## Gotchas
- The stay-in-project hook blocks any path outside the project folder, including the chat's temp image folder.
- The project hook blocks Bash commands containing backslashes; write files with Write/Edit. Python is not installed.
- Images cost a lot of context: view them once, then rely on findings.
- Blender renders/exports must be saved inside the project; render_viewport_to_path writes to the blocked temp folder.
- Open Cloud uploads need the file's folder approved in Studio Assistant Settings > MCP Permissions (only jobs/2026-12-01-web-shooter/assets is approved so far).
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.

## Studio/Blender state
- Place saved in Studio: yes, v169 (2026-12-01 20:05), includes ReplicatedStorage.WebAssets.WebShooter
- Rojo in sync: not used
- .blend files: jobs/2026-12-01-web-shooter/assets/WebShooter.blend saved; WebShooter.fbx exported and uploaded. Blender still has it open.
- Only in Studio (not in this folder): all game scripts (unchanged this job) and the set-up WebShooter model

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-2/ (closed at hand-off #3)
- Started by session c3ba3c86-c653-4158-93c9-150167690a13 at 2026-12-01 20:05
- Hand-off #1 saved 2026-12-01 20:06 by session c3ba3c86-c653-4158-93c9-150167690a13
- Resumed by session e8b1a724-b324-4ee6-8583-542b0cd76fbb at 2026-12-01 20:07
