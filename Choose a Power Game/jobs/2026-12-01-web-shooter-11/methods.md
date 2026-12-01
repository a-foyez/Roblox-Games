# Methods: Web-shooter (Spider) power

## Playtest via MCP (from laser-eyes-2)
1. start_stop_play(true). On Client: Remotes.TestTeleport:FireServer(true) to enter the test arena.
2. Client: Remotes.TestLoadout:FireServer({"WebShooter"}, {}) (the new power's Id) and check the Loadout attribute.
3. Aim: on Client set root.CFrame = CFrame.lookAt((-3010,3,60), (-3010,3,90)), then workspace.CurrentCamera.CFrame = CFrame.lookAt(root+(0,2.5,-9), Dummy3 pos (-3010,3.2,90)); the Custom camera keeps it. Drive keys with user_keyboard_input (Client).
3a. Dummies heal back to full, so on Server first arm a logger: HealthChanged + root position samples every 0.1 s for 8 s into a table (the key press lands ~3 s after arming because of tool-call delay), press the key, then read it. On Server, use game.Players:GetPlayers()[1] (no LocalPlayer). In Play, script_read/script_grep see only the Client; read server sources with execute_luau on Server (script.Source).
3b. Logger without _G: task.spawn a loop that samples every 0.1 s for 8 s, then writes table.concat(log, "; ") to an attribute (Server: game.ServerStorage:SetAttribute("WebLog", ...); Client: workspace:SetAttribute("WebLogC", ...)). Read it with execute_luau `task.wait(5) return <attr>`.
3c. Zip test: root at (-3060,3,60) facing -X, camera = lookAt(root+(9,2.5,0), (-3120,10,60)), press X, log client root x/y/speed (F34).
4. Bad input: wrong types, NaN vectors, points out of range: no effect, no error.
5. screen_capture during each ability for the VFX. Studio must be the front window, or the 3D view captures blank (F39). Short effects (0.6 s) end before the capture lands: to judge one, call require(ReplicatedStorage.WebFx).line(nozzle, target) on the Client and capture straight after (WebFx visual check), or temporarily lengthen the delay in Edit and restore it.
6. get_console_output; start_stop_play(false); save_place.

## Swing test (F35)
1. In Play, Client: root.CFrame = lookAt((-3010,3,40), (-3010,3,120)); camera = lookAt(root+(0,2.5,-9), (-3010,27,120)) (top of WallS).
2. Arm a client logger (3b) of z, y, speed and CurrentCamera.FieldOfView every 0.15 s for 9 s into workspace attribute WebLogS.
3. user_keyboard_input: keyDown Z, wait 1000 ms; screen_capture; then keyUp Z. Read WebLogS with execute_luau `task.wait(6) return ...` (format z/y/speed/fov).
4. Open-air pendulum (the arena has nothing above y 30): on Server in Play make an anchored Part "TestSwingAnchor", Size (14,2,40), Position (-3105,42,-45) (lane x -3105 is clear from z -100 to +120). Client: root = lookAt((-3105,3,-90), (-3105,3,0)); camera = lookAt(root+(0,2.5,-9), (-3105,42,-45)); before pressing Z, confirm the screen-centre ray hits TestSwingAnchor (the Custom camera re-orbits, so a small anchor gets missed). Log z/y/speed/fov plus "R" while root has a RopeConstraint; keyDown Z, wait 2200, keyUp Z. Expect speed rising toward the bottom and the body passing under and beyond z -36.
5. Key input can land several seconds after arming, so start logging only once root has a RopeConstraint (loop up to 400 x 0.1 s, keep 40 samples); log z/y/vz/vy/state + "R" (rope) + "A" (AlignOrientation). Release test: keyDown Z, wait 1300, keyUp Z (releases on the forward upswing). Expect state Phy with A after release, then Run with no A on landing (F37).

## Arm aim test (F41)
1. In Play, Client: aim as "Playtest via MCP" step 3 (root + camera at Dummy3).
2. Same execute_luau: task.spawn a loop of 160 x 0.05 s that keeps the max of math.deg(select(2, RightShoulder.Transform:ToAxisAngle())) and the Left one, and counts Ball Parts added to workspace (bolts); write the result to workspace attribute WebLogT.
3. user_keyboard_input: keyPress C, wait 1200, keyPress C. Read WebLogT with execute_luau `task.wait(9) return ...`. A working aim should peak near 80-100 deg on the firing side.

## Pull line test (F40)
1. Aim as "Playtest via MCP" step 3. Client: connect Dummy3.DescendantAdded; for each new Attachment, log every 0.1 s for 2 s its Parent name, WorldPosition.Z and how many Beams use it; write to workspace attribute WebLogC.
2. keyPress X; read WebLogC with `task.wait(8)`. Expect an UpperTorso attachment with b1 moving z 90 -> ~67, gone at ~0.6 s.

## Blender build + export (done once, repeat only to change the model)
1. Open jobs/2026-12-01-web-shooter/assets/WebShooter.blend (or check get_objects_summary shows WS_Cuff/WS_Plates/WS_Metal/WS_Core).
2. Build was one execute_blender_code script: cuff = bmesh.ops.spin of a ridged (radius, y) profile around Y, 28 steps; plates = chevron polygon bisected 12x along X, vertices projected onto radius R_OUT+lift, Solidify 0.035 + Bevel 0.008; cartridges/clamps/caps = bmesh create_cone cylinders rotated 90 deg on X at x=+-0.68; emitter = 6-sided cone, top face inset 0.035 and pushed in 0.035, rotated (180-35) deg on X; then convert, transform_apply, join per material, remove_doubles, smart_project, shade_smooth_by_angle 35.
3. Export: select the 4 WS_ objects, bpy.ops.export_scene.fbx(use_selection=True, object_types={'MESH'}, apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', bake_space_transform=True, mesh_smooth_type='FACE').
4. Render checks with bpy.ops.render.render(write_still=True) and scene.render.filepath inside the project. render_viewport_to_path writes to the user temp folder, which the hook blocks from reading.
5. Every execute_blender_code must set `result` to a dict, or it reports an error (the code still ran).

## VFX assets build (done 2026-12-01 20:15, F18; repeat only to change them)
1. One execute_blender_code: read_homefile(use_empty=True); FX_Ring and FX_Splat built with bmesh (splat strands = bmesh.ops.create_cube boxes placed by a seg(p1, p2, width) helper); PNGs drawn with numpy into bpy.data.images.new(alpha=True), pixels.foreach_set, save(); save_as_mainfile WebFx.blend.
2. Right after read_homefile the FBX export fails ("Context has no selected_objects"). Export in a separate call inside bpy.context.temp_override(window=wm.windows[0], selected_objects=obs, active_object=obs[0]) with the same FBX options as the prop.
3. Upload: like the prop (below) for WebFx.fbx (assetType Model). Images: check rbx-import-asset / rbx-open-cloud-usage skill for the image asset type (Decal vs Image) and whether Beam/ParticleEmitter need the image id rather than the decal id.

## Image uploads (done 2026-12-01 20:22, F19)
1. POST /assets/v1/assets with assetType "Decal" and the PNG as fileContent; poll the operation.
2. The result's assetId is the DECAL. The Image id is in metadata.childOperations[0]: GET that operation, and its error metadata lists the id (ModerationPending at the time). Confirm with GET /assets/v1/assets/IMAGE_ID (assetType Image). Use the Image id in Beam/ParticleEmitter Texture.

## WebFx visual check (in Play)
1. start_stop_play(true); on Client: make an anchored part with a NozzleAttachment ~4 studs in front of Dummy1, then call require(ReplicatedStorage.WebFx).line / muzzle / splat (Edit-mode RenderStepped may not run).
2. To catch short effects, screen_capture right after the call in the same turn, or temporarily slow them down (longer Lifetime / delay) for the check and restore afterwards.
3. Delete the test part and workspace.WebFxLocal; stop play.
4. In Play, screen_capture's camera_position is NOT honoured, a Scriptable camera did not help, and CurrentCamera / root LookVector read from execute_luau do not match the captured view (F24). Place test effects around the character itself (it is always at screen centre): e.g. emitters 3-8 studs above the head, one set flying +X and one +Z so one of them crosses the view. Slow them (Speed 2.5, Lifetime 1.5, Rate 3, Size 1.2) so single streaks show, and capture with no camera args. Keep to 1-2 captures.
5. Edit-mode captures do not show particles (F24); use them only for meshes/beams.

## Import the .fbx into Studio (rbx-import-asset)
DONE 2026-12-01 20:05 (F15, F16). Repeat only for a new model; otherwise reuse asset 79194680136249. The first upload try fails until the user approves the folder.
1. Only after user consent (W3) and with the .fbx in an approved MCP folder.
2. open_cloud_invoke POST /assets/v1/assets, body {"request":{"assetType":"Model","displayName":"WebShooter","description":"Wrist web-shooter prop","creationContext":{"creator":{"userId":"46848670"}}}}, files [{name:"fileContent", path:"C:/Users/Abdul/OneDrive/Documents/RobloxProjects/Choose a Power Game/jobs/2026-12-01-web-shooter/assets/WebShooter.fbx"}], scopes ["asset:read","asset:write"].
3. Poll GET /assets/v1/operations/OPERATION_ID until done; read response.assetId and moderationResult.moderationState. Never re-upload to get past a pending state.
4. insert_asset(assetId, "Model", "WebShooter", "game.Workspace"); note the tag/fullPath and isPackage.
5. Check 4 MeshParts; set Color/Material per HANDOFF; measure world-space size and ScaleTo so the cuff is ~1.565 studs long (F11, F14); anchor; check orientation with the red plates (+Z Blender = back of wrist) and the nozzle (-Z, hand end -Y).
6. Move to ReplicatedStorage.WebAssets; screen_capture to verify.
