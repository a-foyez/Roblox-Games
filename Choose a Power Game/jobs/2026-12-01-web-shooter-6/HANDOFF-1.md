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
Prompt step 1 (prop) done and fitted (F15-F17). Step 2 (VFX): art uploaded and set up (F19, F20); ReplicatedStorage.WebFx written (F21), line and splats checked in Play (F22); spark setting chosen by reasoning (F23), to confirm on real casts. Not yet: abilities (step 3), server/client scripts (step 4). The system prompt is ~45-50% of context, so the 50% checkpoint fires early; ignore it until a real stop.

## Route so far
1. Power pattern read (F3, F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled as 4 per-material parts (F11, D3), uploaded (F15), set up in WebAssets (F16), arm fit checked (F17).
3. VFX art plan (D4); built, uploaded and set up (F18-F20).
4. WebFx module written (F21), checked and tuned in Play (F22); sparks set by reasoning (F23); particle captures don't work (F24); line() Vector3 bug found (F25).

## Next action
1. Fix F25 in WebFx.line (Vector3 endpoints): small edit, check with one execute_luau call in Play.
2. Step 3/4: CombatConfig.WEB numbers, Registry entry "WebShooter" (Key "Z", OnApply sets the attribute and welds the prop copies with the F17 offsets), ServerScriptService.WebShooter (use(...) with msg kinds swing/zip/shot, validation, SetNerfEnabled stub), StarterPlayerScripts.WebClient (Z/X/C input, swing physics, FOV, poses, calls WebFx). Read AbilityService lines 174-189 and Mirage first for the exact pattern (F9).
3. On the first real cast, look at the muzzle sparks (F23).

## Read first
1. jobs/2026-12-01-web-shooter-6/findings.md (F9, F10, F16, F17, F21, F23, F25, D1, D2)
2. jobs/2026-12-01-web-shooter-6/methods.md ("Playtest via MCP")

## Leads to re-check
- F25: WebFx.line with Vector3 endpoints errors (fix it, then re-check).
- F23: spark orientation; check on the first real cast.

## Results to reuse
- F9: power file pattern and where each piece lives.
- F15/F16: prop asset 79194680136249 in WebAssets.WebShooter; never re-upload.
- F17: arm offsets for the weld code (Right/Left differ).
- F19: the IMAGE ids for textures; WebFx model 70914957391551. Never re-upload.
- F21/F22: WebFx API (muzzle / line / splat), working in Play.

## Waiting on me
None

## Don't redo
Reading laser-eyes-2 notes, AbilityRegistry, AbilityService, Mirage for the general pattern (F3, F9, F10); asking for keys (D1); modelling, uploading or fitting the prop (F11, F15-F17); building or uploading the VFX art (F18-F20); rewriting WebFx (F21: tune it); Play/Edit captures of particles (F24).

## Gotchas
- The stay-in-project hook blocks any path outside the project folder, and Bash commands with "../" paths or backslashes (incl. "\n" in node -e); write files with Write/Edit. Python is not installed.
- Images cost a lot of context: view them once, then rely on findings.
- Play/Edit captures do not show ParticleEmitters; Beams placed around the character do show (F24).
- Studio MCP can drop for a moment after start_stop_play or a long execute_luau wait; list_roblox_studios reconnects.
- Blender renders must be saved inside the project (scene.render.filepath "//name.png" next to the .blend), never render_viewport_to_path.
- Open Cloud "Decal" uploads: the returned id is the decal; the Image id is in the child operation (methods.md).
- execute_luau return tables mixing array and keyed entries lose the keyed ones; return one kind.
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.

## Studio/Blender state
- Place saved in Studio: yes, v175 (2026-12-01 20:40), after the spark Squash change. Play stopped; test objects removed (SparkTestPlay gone, WebFxLocal destroyed).
- Rojo in sync: not used
- .blend files: WebShooter.blend and WebFx.blend saved; their .fbx and PNGs exported and uploaded, all in jobs/2026-12-01-web-shooter/assets. Blender unchanged.
- Only in Studio (not in this folder): all game scripts, including ReplicatedStorage.WebFx, and the WebAssets models (WebShooter, WebFx)

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-5/ (closed at hand-off #3)
- Started by session f5acd49f-5491-4021-a201-c0ae66d8b948 at 2026-12-01 20:41
- Hand-off #1 saved 2026-12-01 20:43 by session f5acd49f-5491-4021-a201-c0ae66d8b948
- Resumed by session 2962977b-e174-40e6-b1e4-b098863d0f3d at 2026-12-01 20:43
