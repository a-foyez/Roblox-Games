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
CLOSED 2026-12-02 14:50 at the user's request ("prioritize completion, so leave out skippable steps and leave the playtesting for now. the power needs some major improvements so ill do that after the job is completed", 2026-12-02 14:47). Skipped, left for the user's improvement pass: F41/F42 arm aim pose fix, F23 spark check, final visual check. Scripts compile-checked, place saved v184.
Earlier status: Steps 1 (prop) and 2 (VFX) done (F15-F22). Steps 3/4 written in full (F28). Playtested OK: welds (F30), X pull (F32) with its web line now following the yanked body (F40), X zip (F34), C shot (F33), Z swing from the ground (F35), open-air pendulum (F36, D5), release boost (F37), bad input (F38). Place v183. Open: arm aim pose barely moves the shoulder (F41), F23 sparks unchecked, final visual check. The system prompt is ~50% of context, so the 50% checkpoint fires at once; ignore it until a real stop.

## Route so far
1. Power pattern read (F4, F9, F10); keys Z swing / X zip / C shot (D1); file layout chosen (D2).
2. Prop modelled, uploaded, set up and fitted (F11, F15-F17, D3).
3. VFX art built, uploaded and set up (D4, F18-F20); WebFx module written and tuned (F21-F25).
4. Step 3/4 code written and compile-checked (F26-F28).
5. Playtests: welds, pull, yank, shot, zip (F30-F34); swing fixes (F35, D5/F36, F37); bad input (F38).
6. Pull line now ends on a torso attachment and follows the yank (F40, v183).
7. Arm aim measured on C shots: shoulder Transform peaks at 27 deg, not ~90 (F41).

## Next action
None: job closed. If resumed, the open items were:
1. Ask the user to keep Studio as the front window (F39).
2. Diagnose F41 (methods "Arm aim test"): read RightShoulder C0/C1 in Edit; check whether the Animator overwrites Transform after PreSimulation (log Transform right after our lerp vs at Heartbeat). Fix in WebClient pointAt (line 123) / PreSimulation loop (line 141); compile-check; re-run the arm aim test and a capture during a Z swing (arm held toward the anchor).
3. F23 sparks on a real cast (C shot capture straight after the keyPress).
4. Final visual check against Done when (prop on R15 arms, VFX timing), stop play, save_place, report to the user.

## Read first
1. jobs/2026-12-01-web-shooter-11/findings.md (F21, F23, F24, F29, F39, F41)
2. jobs/2026-12-01-web-shooter-11/methods.md ("Playtest via MCP" steps 1-3 and 5, "Arm aim test")

## Leads to re-check
- F41: arm aim pose too weak (shoulder 27 deg peak). Re-checked 23:10 as F42: the pose loop runs, but its shoulder write is lost. Next step is in F42.
- F23: spark orientation; check on the first real cast.

## Results to reuse
- F15/F16: prop asset 79194680136249; F19: texture IMAGE ids and WebFx model; never re-upload.
- F21: WebFx API. F25: line's `from` must be an Attachment.
- F28: what each new script does and where it is. F35: swingRope and the hand-reeled rope. F37: flight / endFlight / handBack in WebClient.
- methods "Arm aim test" and "Pull line test": loggers that work without captures.

## Waiting on me
None

## Don't redo
Modelling, uploading or fitting the prop (F11, F15-F17); building or uploading VFX art (F18-F20); rewriting WebFx (F21: tune it); Play/Edit captures of particles (F24); reading AbilityService, Registry, CombatConfig, Beast, MirageClient, Combat (F26, F27); writing step 3/4 (F28: fix or tune it, don't rewrite); the swing fixes F35, D5/F36 and F37; the bad-input test (F38); the F40 pull-line fix (re-tested OK).

## Gotchas
- The stay-in-project hook blocks Bash commands holding sed/awk patterns with slashes, "../" or backslashes (it reads them as paths); edit notes with Edit/Write, cd by absolute path. Python is not installed.
- multi_edit `edits` must be passed as a real JSON array with \t / \n escapes; raw tabs break the call.
- script_read with a range needs end_line_one_indexed_inclusive and should_read_entire_file false. script_grep takes a Luau pattern: no alternation bar; escape "(" and "." with %.
- Compile check without running: execute_luau in Edit, loadstring(script.Source) per script.
- multi_edit only works in Edit mode: stop play first.
- Play/Edit captures do not show ParticleEmitters; Beams show (F24).
- Studio MCP can drop for a moment after start_stop_play or a long execute_luau wait; list_roblox_studios reconnects.
- execute_luau return tables mixing array and keyed entries lose the keyed ones; return one kind.
- To wait in Studio without a sleep, run execute_luau `task.wait(8)`.
- Key input can land seconds after a logger is armed: trigger logging on the effect (methods "Swing test" step 5).
- RopeConstraint's built-in winch did not reach its WinchSpeed in Play; set rope.Length by hand instead (F35).
- Dummy3 at (-3010,3.2,90) stands in the default swing path; it blocks ground runs. Dummies snap back and heal after a hit.
- Play captures are blank (UI only) unless Studio is the front window (F39).
- Setting CurrentCamera.CFrame to a side view gets re-orbited by the Custom camera before a keyPress lands; an offset camera also makes X miss Dummy3: use the step 3 camera exactly.

## Studio/Blender state
- Place saved in Studio: yes, v184 (2026-12-02 14:49), F42 debug line confirmed removed; WebClient, WebShooter, WebFx compile. Not in Play. Test loggers were Play-only (gone).
- Rojo in sync: not used
- .blend files: WebShooter.blend and WebFx.blend saved; .fbx and PNGs exported and uploaded, in jobs/2026-12-01-web-shooter/assets. Blender unchanged.
- Only in Studio (not in this folder): all game scripts, including ReplicatedStorage.WebFx, ReplicatedStorage.CombatConfig, ServerScriptService.WebShooter, StarterPlayerScripts.WebClient, and the WebAssets models

## Queue
None

## Chain so far
- Continues jobs/2026-12-01-web-shooter-10/ (closed at hand-off #3)
- Started by session 0442197e-2be6-423e-81e6-b0b94480cc56 at 2026-12-01 22:53
- Hand-off #1 saved 2026-12-01 22:54 by session 0442197e-2be6-423e-81e6-b0b94480cc56
- Resumed by session 1cb88461-3f10-4f6b-8a89-9a2260f9939c at 2026-12-01 22:55
- Resumed by session 3ef22ccb-de03-424e-bec1-ce028d924fb2 at 2026-12-02 14:47
- Closed 2026-12-02 14:50 by session 3ef22ccb-de03-424e-bec1-ce028d924fb2 (user asked to finish without playtesting)
