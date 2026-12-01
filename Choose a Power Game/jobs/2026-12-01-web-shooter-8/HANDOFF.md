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
Closed at hand-off #3, continued in jobs/2026-12-01-web-shooter-9/
(Was:) Steps 1 (prop) and 2 (VFX) done (F15-F22). Steps 3/4 written in full (F28). Playtested OK: welds (F30), X pull with damage, slow and a yank that now stops ~8 studs short (F32 fixed), X zip to a wall (F34), C shot (F33). BROKEN: Z swing from the ground does not lift the player (F35). Left: fix F35 and re-test the swing (boost, FOV, tuck), see the pull web line, tune F29, check F23 sparks, bad-input test, final visual check. The system prompt is ~50% of context, so the 50% checkpoint fires at once; ignore it until a real stop.

## Route so far
1. Power pattern read (F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled, uploaded, set up and fitted (F11, F15-F17, D3).
3. VFX art built, uploaded and set up (D4, F18-F20); WebFx module written and tuned (F21-F25).
4. Hook-in points read (F26, F27); step 3/4 code written and compile-checked (F28).
5. First playtest: welds OK, pull damage + slow OK, yank weak, line not seen (F30, F31).
6. Yank fixed with a LinearVelocity hold (F31), re-tested: moves but overshoots (F32); shot OK (F33).
7. Coast brake applied and re-tested (F32 fixed, v178); zip OK (F34); swing fails from the ground (F35).

## Next action
1. In Edit: read WebClient's swing code (script_grep "WinchTarget", ~line 200-320) and fix F35 so a ground start lifts the player into a real arc; compile check (loadstring).
2. Re-test the swing via methods.md "Swing test" (client log of z/y/v/fov): expect y to rise, speed > 40, FOV > 70, a boost on release. screen_capture mid-swing for the tuck pose and line.
3. Then: catch the pull web line in a capture, tune F29, check F23 sparks, bad-input test (methods step 4), get_console_output, save_place.

## Read first
1. jobs/2026-12-01-web-shooter-8/findings.md (F21, F23, F24, F28, F29, F32-F35, D1)
2. jobs/2026-12-01-web-shooter-8/methods.md ("Playtest via MCP" incl. 3/3a, "Swing test", "WebFx visual check" step 4)

## Leads to re-check
- F35: swing from the ground does not lift; fix and re-test.
- Pull web line (0.6 s) not yet seen in a capture.
- F23: spark orientation; check on the first real cast.
- F29: pose angles and swing feel; check in Play (zip feel checked, F34).

## Results to reuse
- F15/F16: prop asset 79194680136249; F19: texture IMAGE ids and WebFx model; never re-upload.
- F21: WebFx API. F25: line's `from` must be an Attachment.
- F28: what each new script does and where it is.

## Waiting on me
None

## Don't redo
Modelling, uploading or fitting the prop (F11, F15-F17); building or uploading VFX art (F18-F20); rewriting WebFx (F21: tune it); Play/Edit captures of particles (F24); reading AbilityService, Registry, CombatConfig, Beast, MirageClient, Combat (F26, F27); writing step 3/4 (F28: fix or tune it, don't rewrite).

## Gotchas
- The stay-in-project hook blocks Bash commands holding sed/awk patterns with slashes, "../" or backslashes (it reads them as paths); edit notes with Edit/Write. Python is not installed.
- script_read with a range needs end_line_one_indexed_inclusive and should_read_entire_file false. script_grep takes a Luau pattern: no alternation bar; escape "(" and "." with %.
- Compile check without running: execute_luau in Edit, loadstring(script.Source) per script.
- Play/Edit captures do not show ParticleEmitters; Beams show (F24).
- Studio MCP can drop for a moment after start_stop_play or a long execute_luau wait; list_roblox_studios reconnects.
- execute_luau return tables mixing array and keyed entries lose the keyed ones; return one kind.
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.

## Studio/Blender state
- Place saved in Studio: yes, v178 (2026-12-01 21:41), with the F32 coast fix in both scripts. Not in Play. Test-only attributes WebLog/WebLogC/WebLogS were set in Play only (gone).
- Rojo in sync: not used
- .blend files: WebShooter.blend and WebFx.blend saved; .fbx and PNGs exported and uploaded, in jobs/2026-12-01-web-shooter/assets. Blender unchanged.
- Only in Studio (not in this folder): all game scripts, including ReplicatedStorage.WebFx, ServerScriptService.WebShooter, StarterPlayerScripts.WebClient, and the WebAssets models

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-7/ (closed at hand-off #3)
- Started by session 8480d6a6-b0e5-4e02-9636-66fd4a76ed68 at 2026-12-01 21:23
- Hand-off #1 saved 2026-12-01 21:25 by session 8480d6a6-b0e5-4e02-9636-66fd4a76ed68
- Resumed by session 0c322d2b-8201-486b-aa9d-325dd8cd8365 at 2026-12-01 21:39
- Hand-off #2 saved 2026-12-01 21:43 by session 0c322d2b-8201-486b-aa9d-325dd8cd8365
- Resumed by session b84ca006-08f3-4d08-9259-60ed74dc7c79 at 2026-12-01 21:43
- Closed, continued in jobs/2026-12-01-web-shooter-9/

