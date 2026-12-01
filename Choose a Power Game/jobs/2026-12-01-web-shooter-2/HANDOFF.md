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
Started 2026-12-01 19:57 as the continuation of jobs/2026-12-01-web-shooter/ (closed at hand-off #3). Step 1 of the prompt (Blender prop) is done: WebShooter.fbx exported (F11, D3). Import route checked: Open Cloud asset scopes are granted (F13). Stopped before uploading, because it creates a permanent asset (waits on W3). Nothing edited in Studio yet. The system prompt alone is ~45% of context, so each chat has room for one big step.

## Route so far
1. Read laser-eyes-2 notes for how powers are built (F3, F4); Studio in Edit mode (F7), keys in use (F5).
2. Newer powers use a server module + client script + CombatConfig pattern (F9, F10), chosen here (D2). User chose Z swing / X zip / C shot (D1).
3. refs/ images never arrived (F12); modelled from F2 in Blender: 4 per-material parts, 2,104 tris, exported .fbx + .blend + renders (F11, D3).
4. Import: the Open Cloud upload route works for this user-owned game (F13); importer pitfalls noted (F14); steps in methods.md "Import the .fbx into Studio".

## Next action
1. Get the user's answer to W3. If they don't want an upload, ask them to do File > Import 3D with jobs/2026-12-01-web-shooter/assets/WebShooter.fbx and say where it landed.
2. Follow methods.md "Import the .fbx into Studio" (upload, poll, insert_asset, fix scale per F14), into ReplicatedStorage.WebAssets as Model "WebShooter" (4 MeshParts). Set Materials: WS_Cuff SmoothPlastic charcoal, WS_Plates Metal crimson, WS_Metal Metal silver, WS_Core Neon #00E5FF; CanCollide/CanQuery/CanTouch false, Massless true. Add NozzleAttachment at the nozzle tip (F11 coords, convert Blender -> Roblox axes by checking the imported part positions).
3. Weld a copy to an R15 dummy's RightLowerArm/LeftLowerArm in Edit mode and screen_capture to check fit and scale; then go on to the VFX (prompt step 2).

## Read first
1. jobs/2026-12-01-web-shooter-2/findings.md
2. jobs/2026-12-01-web-shooter-2/methods.md

## Leads to re-check
None (all facts SETTLED; F13 scopes checked 2026-12-01 19:59).

## Results to reuse
- F9: the power file pattern and where each piece lives (no need to re-read Mirage/AbilityService).
- F11: model files, axes, sizes and nozzle tip; renders in jobs/2026-12-01-web-shooter/assets/.

## Waiting on me
- W3: consent to upload WebShooter.fbx as a permanent Model asset on the user's account (userId 46848670), and which folder is approved in Studio Assistant Settings > MCP Permissions. If the job assets folder isn't approved, the user approves it or moves the file there (don't copy it yourself). Asked 2026-12-01 20:00.
- W2 closed by F12 (refs images never saved; the user can still drop them in refs/).

## Don't redo
Reading laser-eyes-2 notes (F3, F4); reading AbilityRegistry, AbilityService, Mirage (F9, F10); asking for keys (D1); modelling the prop (F11); loading rbx-import-asset and probing scopes/creator (F13, F14).

## Gotchas
- The stay-in-project hook blocks any path outside the project folder, including the chat's temp image folder.
- The project hook blocks Bash commands containing backslashes; write files with Write/Edit.
- Images cost a lot of context: view them once, then rely on findings F1/F2.
- Blender exports: .fbx must be saved inside the project (e.g. jobs/2026-12-01-web-shooter/assets/) to stay within the hook.
- Roblox 3D Importer is a UI step (File > Import 3D); the MCP may not drive it. Check for an MCP or Open Cloud asset upload route (Studio skill rbx-import-asset) before asking the user to click.

## Studio/Blender state
- Place saved in Studio: yes, nothing changed this job (last saved v122 by laser-eyes-2)
- Rojo in sync: not used
- .blend files: jobs/2026-12-01-web-shooter/assets/WebShooter.blend saved; WebShooter.fbx exported from it (same folder). Blender still has the file open.
- Only in Studio (not in this folder): all game scripts (unchanged this job)
- Gotcha: render_viewport_to_path saves to the user temp folder (blocked); render with bpy into the project instead (methods.md).

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter/ (closed at hand-off #3)
- Started by session 2676a557-f4f4-4fe8-a074-be22cf276b63 at 2026-12-01 19:57
- Hand-off #1 saved 2026-12-01 19:58 by session 2676a557-f4f4-4fe8-a074-be22cf276b63
- Resumed by session 28e94e71-fcef-4238-a9d1-c2890883901a at 2026-12-01 19:58
- Hand-off #2 saved 2026-12-01 20:00 by session 28e94e71-fcef-4238-a9d1-c2890883901a
