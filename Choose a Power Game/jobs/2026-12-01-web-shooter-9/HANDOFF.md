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
Closed at hand-off #3, continued in jobs/2026-12-01-web-shooter-10/
(Was:) Steps 1 (prop) and 2 (VFX) done (F15-F22). Steps 3/4 written in full (F28). Playtested OK: welds (F30), X pull with damage, slow and yank (F32), X zip (F34), C shot (F33), Z swing from the ground now lifts and swings (F35 fixed, v180). Open-air test found the pendulum dies at the bottom (F36): fix designed (D5), not written. Left: write and re-test D5, judge the release boost, see the pull web line, tune F29, check F23 sparks, bad-input test, final visual check. The system prompt is ~50% of context, so the 50% checkpoint fires at once; ignore it until a real stop.

## Route so far
1. Power pattern read (F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled, uploaded, set up and fitted (F11, F15-F17, D3).
3. VFX art built, uploaded and set up (D4, F18-F20); WebFx module written and tuned (F21-F25).
4. Hook-in points read (F26, F27); step 3/4 code written and compile-checked (F28).
5. Playtests: welds, pull damage + slow (F30); yank fixed (F31, F32); shot OK (F33); zip OK (F34).
6. Ground swing fixed: short fast hand-reeled rope, hop, Freefall held (F35, v180).
7. Open-air swing: Freefall air control kills the pendulum (F36); fix chosen: Physics state + AlignOrientation (D5).

## Next action
1. Write D5 in StarterPlayer.StarterPlayerScripts.WebClient (Edit mode, multi_edit): startSwing line ~255 ChangeState(Physics) instead of Freefall and make an AlignOrientation (Mode OneAttachment, Attachment0 = att, Responsiveness ~15, MaxTorque huge) stored in the Swing record; Heartbeat line ~356 force Physics instead of Freefall and set align.CFrame = CFrame.lookAt(Vector3.zero, camera flat look, (anchor.WorldPosition - root.Position).Unit); endSwing destroys it and, if hum is alive and not PlatformStand, ChangeState(Freefall). Compile check (loadstring), then methods "Swing test" step 4: expect speed rising to the bottom and the body passing beyond z -36, then a visible boost on release (ReleaseUp 28 / ReleaseForward 18). Tune CombatConfig.WEB (SwingHop, ReelTime, Steer, Release*) if weak.
2. Catch the pull web line in a capture; check F23 sparks on a real cast; check F29 poses in captures.
3. Bad-input test (methods "Playtest via MCP" step 4), get_console_output, stop play, save_place, final visual check against Done when.

## Read first
1. jobs/2026-12-01-web-shooter-9/findings.md (F21, F23, F24, F28, F29, F32-F36, D1, D5)
2. jobs/2026-12-01-web-shooter-9/methods.md ("Playtest via MCP" incl. 3/3a/3b, "Swing test" step 4, "WebFx visual check" step 4)
3. StarterPlayer.StarterPlayerScripts.WebClient lines 176-267 and 346-370 (swing code) before editing.

## Leads to re-check
- Swing release boost and open-air pendulum: broken (F36), re-test after D5.
- Pull web line (0.6 s) not yet seen in a capture.
- F23: spark orientation; check on the first real cast.
- F29: pose angles and swing feel; tuck pose looked right mid-swing (21:47 capture), arm aim not yet judged.

## Results to reuse
- F15/F16: prop asset 79194680136249; F19: texture IMAGE ids and WebFx model; never re-upload.
- F21: WebFx API. F25: line's `from` must be an Attachment.
- F28: what each new script does and where it is. F35: swingRope and the hand-reeled rope.

## Waiting on me
None

## Don't redo
Modelling, uploading or fitting the prop (F11, F15-F17); building or uploading VFX art (F18-F20); rewriting WebFx (F21: tune it); Play/Edit captures of particles (F24); reading AbilityService, Registry, CombatConfig, Beast, MirageClient, Combat (F26, F27); writing step 3/4 (F28: fix or tune it, don't rewrite); the F35 ground-swing fix (re-tested OK).

## Gotchas
- The stay-in-project hook blocks Bash commands holding sed/awk patterns with slashes, "../" or backslashes (it reads them as paths); edit notes with Edit/Write. Python is not installed.
- script_read with a range needs end_line_one_indexed_inclusive and should_read_entire_file false. script_grep takes a Luau pattern: no alternation bar; escape "(" and "." with %.
- Compile check without running: execute_luau in Edit, loadstring(script.Source) per script.
- Play/Edit captures do not show ParticleEmitters; Beams show (F24).
- Studio MCP can drop for a moment after start_stop_play or a long execute_luau wait; list_roblox_studios reconnects.
- execute_luau return tables mixing array and keyed entries lose the keyed ones; return one kind.
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.
- RopeConstraint's built-in winch did not reach its WinchSpeed in Play; set rope.Length by hand instead (F35).
- Dummy3 at (-3010,3.2,90) stands in the default swing path; it blocks ground runs.

## Studio/Blender state
- Place saved in Studio: yes, v180 (2026-12-01 21:48), with the F35 fix in CombatConfig and WebClient; no edits since. Not in Play. TestSwingAnchor and WebLogS were made in Play only (gone; remake per methods "Swing test" step 4).
- Rojo in sync: not used
- .blend files: WebShooter.blend and WebFx.blend saved; .fbx and PNGs exported and uploaded, in jobs/2026-12-01-web-shooter/assets. Blender unchanged.
- Only in Studio (not in this folder): all game scripts, including ReplicatedStorage.WebFx, ReplicatedStorage.CombatConfig, ServerScriptService.WebShooter, StarterPlayerScripts.WebClient, and the WebAssets models

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-8/ (closed at hand-off #3)
- Started by session b84ca006-08f3-4d08-9259-60ed74dc7c79 at 2026-12-01 21:48
- Hand-off #1 saved 2026-12-01 21:49 by session b84ca006-08f3-4d08-9259-60ed74dc7c79
- Resumed by session 06305f4d-996e-478a-9dd8-2502b046e031 at 2026-12-01 21:50
- Hand-off #2 saved 2026-12-01 21:53 by session 06305f4d-996e-478a-9dd8-2502b046e031
- Resumed by session a3f9375d-b807-4a9d-ae9d-371bc5ede5cb at 2026-12-01 22:01
- Closed, continued in jobs/2026-12-01-web-shooter-10/
