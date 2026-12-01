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
Started 2026-12-01 20:15 as the continuation of jobs/2026-12-01-web-shooter-3/ (closed at hand-off #3). Prompt step 1 (prop) is done and its arm fit is checked on screen (F15-F17). Step 2 (VFX) started: meshes and textures are built in Blender as files (F18, D4) but not yet viewed, uploaded or scripted. Not yet: abilities (step 3), scripts (step 4). The system prompt alone is ~45% of context, so each chat has room for about one big step.

## Route so far
1. Power pattern read (F3, F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled as 4 per-material parts (F11, D3), uploaded (F15), set up in ReplicatedStorage.WebAssets (F16).
3. Arm fit: cuffs rolled 40 deg so the nozzle clears the torso; checked on screen (F17).
4. VFX art plan (D4); ring + splat meshes and braid/streak/flare PNGs built (F18).

## Next action
1. Reconnect Studio and Blender. Optional: view WebBraid.png and a quick render of FX_Splat once (images cost context) and fix anything off in WebFx.blend.
2. Ask the user for consent to upload 4 assets (WebFx.fbx as Model; WebBraid/WebStreak/WebFlare.png as images); uploads are permanent. Then upload (methods.md), insert WebFx into ReplicatedStorage.WebAssets (ring + splat MeshParts, Neon, Anchored, no collide/query/touch) and record the ids in findings.
3. Write ReplicatedStorage.WebFx (--!strict, client-side): muzzle(nozzleAttachment) = 2 expanding FX_Ring shockwaves + WebFlare core + WebStreak spark ParticleEmitter; line(fromAtt, toPos) = braided core Beam + 2-3 cyan filament Beams with animated CurveSize; splat(pos, normal) = FX_Splat oriented +Y to the normal with a small cyan FX_Ring, fade out over 1.5 s. Check each with screen_capture on Dummy1.

## Read first
1. jobs/2026-12-01-web-shooter-4/findings.md (F1, F9, F16-F18, D2, D4)
2. jobs/2026-12-01-web-shooter-4/methods.md

## Leads to re-check
- WebFx files exist in jobs/2026-12-01-web-shooter/assets and look right (F18 says built but not viewed).

## Results to reuse
- F9: the power file pattern and where each piece lives.
- F15/F16: prop asset 79194680136249 set up in WebAssets; never re-upload.
- F17: exact arm offsets for the weld code (Right/Left differ), checked on screen.
- F18: VFX mesh axes and sizes, texture layouts.

## Waiting on me
- Consent to upload WebFx.fbx + 3 PNGs (permanent uploads to the user's account). Not asked yet; ask in next action 2.

## Don't redo
Reading laser-eyes-2 notes, AbilityRegistry, AbilityService, Mirage (F3, F9, F10); asking for keys (D1); modelling or uploading the prop (F11, F15, F16); the arm fit and its screen check (F17); building the VFX files (F18).

## Gotchas
- The stay-in-project hook blocks any path outside the project folder, including the chat's temp image folder.
- The project hook blocks Bash commands containing backslashes; write files with Write/Edit. Python is not installed.
- Images cost a lot of context: view them once, then rely on findings.
- Blender renders/exports must be saved inside the project; render_viewport_to_path writes to the blocked temp folder.
- Blender: after read_homefile the FBX export fails without a temp_override (methods.md, VFX step 2).
- Open Cloud uploads need the file's folder approved in Studio Assistant Settings > MCP Permissions (only jobs/2026-12-01-web-shooter/assets is approved, which is where the VFX files are).
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.

## Studio/Blender state
- Place saved in Studio: yes, v169 (2026-12-01 20:05). The two FitTest test copies were deleted at 20:14, so the place matches v169 again (no real unsaved changes).
- Rojo in sync: not used
- .blend files: WebShooter.blend saved (prop, exported and uploaded). WebFx.blend saved and WebFx.fbx + 3 PNGs exported, all in jobs/2026-12-01-web-shooter/assets; Blender has WebFx.blend open.
- Only in Studio (not in this folder): all game scripts (unchanged this job) and the set-up WebShooter model

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-3/ (closed at hand-off #3)
- Started by session b4aced74-71e9-41b5-b11b-514b2b2a75b3 at 2026-12-01 20:15
- Hand-off #1 saved 2026-12-01 20:16 by session b4aced74-71e9-41b5-b11b-514b2b2a75b3
- Resumed by session dc3ec19b-0547-43f4-8f27-950e758a7bca at 2026-12-01 20:17
