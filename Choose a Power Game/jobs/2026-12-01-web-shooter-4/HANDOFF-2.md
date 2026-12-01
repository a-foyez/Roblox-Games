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
Prompt step 1 (prop) is done and fitted (F15-F17). Step 2 (VFX): art is uploaded and set up (F19, F20), and the ReplicatedStorage.WebFx module is written (F21). Only the web line has been seen on screen, in Edit mode. Muzzle, splat and the filament twist still need a Play-mode check. Not yet: abilities (step 3), server/client scripts (step 4). The system prompt is ~45-50% of context, so the 50% checkpoint fires on resume. Ignore it until a real stop, and expect about one step per chat.

## Route so far
1. Power pattern read (F3, F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled as 4 per-material parts (F11, D3), uploaded (F15), set up in WebAssets (F16), arm fit checked (F17).
3. VFX art plan (D4); meshes and textures built and viewed (F18), uploaded with Image ids found (F19), WebFx model set up (F20).
4. WebFx module written (F21).

## Next action
1. Check WebFx in Play mode (methods.md "WebFx visual check"): line (are the filaments twisting? is the white braid core visible? If it's thin, try core Width 0.35 / LightEmission 0.5), muzzle (rings + flare + sparks; if the streaks run sideways, flip Rotation to 90 or drop Squash), splat on the floor and on a dummy torso with stickTo. Tune in the module, then re-check.
2. Then step 3/4: CombatConfig.WEB numbers, Registry entry "WebShooter" (Key "Z", OnApply sets the attribute and welds the prop copies with the F17 offsets), ServerScriptService.WebShooter (use(...) with msg kinds swing/zip/shot, validation, SetNerfEnabled stub), StarterPlayerScripts.WebClient (Z/X/C input, swing physics, FOV, poses, calls WebFx).

## Read first
1. jobs/2026-12-01-web-shooter-4/findings.md (F9, F16, F17, F19-F21, D2)
2. jobs/2026-12-01-web-shooter-4/methods.md ("WebFx visual check", "Playtest via MCP")

## Leads to re-check
- F21: WebFx effects in Play mode (only the line was seen, in Edit mode).

## Results to reuse
- F9: power file pattern and where each piece lives.
- F15/F16: prop asset 79194680136249 in WebAssets.WebShooter; never re-upload.
- F17: arm offsets for the weld code (Right/Left differ).
- F19: the IMAGE ids for textures (not the decal ids); WebFx model 70914957391551. Never re-upload.
- F21: WebFx API (muzzle / line / splat).

## Waiting on me
None

## Don't redo
Reading laser-eyes-2 notes, AbilityRegistry, AbilityService, Mirage (F3, F9, F10); asking for keys (D1); modelling, uploading or fitting the prop (F11, F15-F17); building, viewing or uploading the VFX art (F18-F20); writing WebFx (F21: tune it, don't rewrite it).

## Gotchas
- The stay-in-project hook blocks any path outside the project folder, including the chat's temp image folder.
- The project hook blocks Bash commands containing backslashes; write files with Write/Edit. Python is not installed.
- Images cost a lot of context: view them once, then rely on findings.
- Blender renders must be saved inside the project (scene.render.filepath "//name.png" next to the .blend), never render_viewport_to_path.
- Open Cloud "Decal" uploads: the returned id is the decal; the Image id is in the child operation (methods.md).
- Studio MCP can drop for a moment after an 8 s execute_luau wait; list_roblox_studios reconnects.
- execute_luau return tables mixing array and keyed entries lose the keyed ones; return one kind.
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.

## Studio/Blender state
- Place saved in Studio: yes, v173 (2026-12-01 20:24). Test objects (FxTestNozzle, workspace.WebFxLocal) deleted before the save.
- Rojo in sync: not used
- .blend files: WebShooter.blend and WebFx.blend saved; their .fbx and PNGs exported and uploaded, all in jobs/2026-12-01-web-shooter/assets. Blender has WebFx.blend open, unchanged.
- Only in Studio (not in this folder): all game scripts, including the new ReplicatedStorage.WebFx module, and the WebAssets models (WebShooter, WebFx)

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-3/ (closed at hand-off #3)
- Started by session b4aced74-71e9-41b5-b11b-514b2b2a75b3 at 2026-12-01 20:15
- Hand-off #1 saved 2026-12-01 20:16 by session b4aced74-71e9-41b5-b11b-514b2b2a75b3
- Resumed by session dc3ec19b-0547-43f4-8f27-950e758a7bca at 2026-12-01 20:17
- Hand-off #2 saved 2026-12-01 20:26 by session dc3ec19b-0547-43f4-8f27-950e758a7bca
- Resumed by session 2a9fb8e2-ecd2-41cd-92e1-8163ba0eaf96 at 2026-12-01 20:30
