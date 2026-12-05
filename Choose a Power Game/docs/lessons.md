# Lessons Learned & Anti-Patterns

Read before writing or changing any Luau, model or map. One rule per line: the rule, then why and where it came from.
Add a rule when you fix a bug, hit a Roblox/Studio quirk, refactor a system, or the user asks you to change or
correct something you made. Update a rule instead of adding a near-copy. Keep this file under 150 lines.

## Architecture cheat sheet (from job notes; check with script_read before relying on a detail)

- Powers: Registry entry (Id, Name, Description "[Key] ...", Cooldown, Key?, NerfPool, OnApply?, NerfsPending?, Hold?); OnApply sets a character attribute; server module `ServerScriptService.<Power>.use(...)` called from an AbilityService Actions entry; numbers in `CombatConfig.<POWER>` with asserts; client `StarterPlayerScripts.<Power>Client` fires `Remotes.Ability`. Stamina via `Combat.spend`, damage via `e.hit`. (web-shooter F9, F10)
- Registry Key is one string; a power with several keys routes them itself through msg kinds (TheBeast, WebShooter). (web-shooter F10)
- Hotbar (4 Dec 2026): powers are picked with 1-9 (PowerBar); every power fires on left click and E swaps a power's mode (WebClient: wrap/swing). Older list, check before relying on it — Keys taken: Q dash, E LaserEyes (hold), F Teleport, R Ballista, T Beast, G Mirage, C/X WebShooter (C swing, replaced Z for Shift+Z ghosting; + gamepad L1/R1), LeftShift sprint, A/D dodge, LMB sword. Keys must be unique: the test arena stacks powers. (web-shooter F5)
- Draft offers every Registry power; AbilityService.Equip/Describe index `Registry.Powers[id]` with no nil check, so only pass real ids. Unfinished powers set NerfsPending = true. (power-draft F5, F9)
- Arenas: TableManager clones a template to `pivot + (0, 10000, slot * 50000)` in `workspace.Arenas` and destroys it after the match. (custom-arenas F9)
- Test maps (terminal MAPS list): TestArena clones one shared copy per map at `pivot + (0, 10000, -index * 50000)` (negative Z, never clashing with match slots), named `Test_<map>`, destroyed when the last player leaves it; any return to the pad (death, Reset) frees it. A map click only selects; Apply goes there (TestLoadout's 3rd arg, or TestTeleport with a string when no power is picked). (user 2026-12-03)
- Lethal hits set Health = 1 and end the round; MatchInstance polls fighters every 0.2 s. A KillZone only needs Health = 0. (melee-combat D4, F4)
- Client UI reads table attributes; no server-to-client state remote. (table-lobby D1)
- `workspace.StreamingEnabled = true`. (test-arena-terminal F7)

## Roblox / Studio quirks

- `Model:ScaleTo` also scales Humanoid WalkSpeed/JumpPower/JumpHeight: save them before and restore after. (Juggernaut bug, v18)
- Setting `AssemblyLinearVelocity` on a grounded Humanoid barely moves it (friction eats it): use a short-lived LinearVelocity with high MaxForce for knockback/yank. (web-shooter F31)
- Humanoid Freefall air control brakes horizontal speed: swings/launches must keep driving velocity, not set it once. (web-shooter F36)
- Signals are deferred: `LoadCharacter` fires CharacterAdded later, so record the expected new character and ignore stale handlers instead of setting state right after. (test-arena D5)
- StreamingEnabled is on: the client must not assume far parts exist; use events (e.g. ProximityPromptService.PromptTriggered) or WaitForChild with a timeout. (test-arena-terminal F7)
- Other creators' animation ids don't load in this place and AI animation failed; rig joints are AnimationConstraints, not Motor6D C0. Use procedural poses. (melee-combat D2)
- ParticleEmitters never show in MCP screen captures (Beams do), and Play captures ignore camera args: judge particles in a real playtest. (web-shooter F24)
- After a server-side fix, stop and restart the playtest before re-testing; an old server makes a working fix look broken. (ffa-table F10)
- If a pose/CFrame write doesn't stick even though the math is right, look for another script writing the same joint later in the frame before re-tuning numbers. (web-shooter F42)
- Pose arms by writing the joint's `Transform` in `RunService.PreSimulation` (after the Animator), like MeleeController. Measured in play on the client rig (AnimationConstraint joints): a 90° Transform in PreSimulation moved the hand 2.05 studs; the same in RenderStepped 0.02 (the Animator overwrites it); a 90° `Attachment0.CFrame` ("C0") turn only 0.16, though it moved 2.42 in Edit. Test joint tricks in play, not Edit. Code that only accepts Motor6D silently does nothing here. (web-shooter F42; polish F4/F5, 2026-12-02)
- A web cocoon made from body-shaped Neon shells with a tiled web image reads as "bright white clothing with random black webs". Wraps need strand-like geometry (or a non-body shape), not a recoloured copy of the body. One bounding-box ellipse floats at the head and legs: place each ring point by raycasting in at the body (exclude HumanoidRootPart, it sticks out of slim torsos) plus a small gap, and only smooth outward. Web colour = grey-white SmoothPlastic, not Neon. (user reports 2026-12-02, polish F4, F11; polish-6 F13)
- Wrist props: square band on boxy arms, round (Cylinder turned up the arm) on round arms; a Cylinder on a square arm reads as a drum, a square band on a round arm as a box. Flat 0.05 plates, nozzle on the front face. Cap plate width ~0.55x a round band or they jut out as fins. (user 2026-12-02, polish-4 F10, polish-6 F14)
- R15 limb MeshParts have CollisionFidelity = Box, so raycasts/GetPartsInPart see only the box. To measure a limb's real shape read its mesh with AssetService:CreateEditableMeshAsync (bounds stretch to Size), cache it. It works in Edit but is refused in a live game for avatar meshes: fall back to round, and call it square only when GetAppliedDescription() arm id is 0 (classic blocky). (polish-6 F14; user retest 2026-12-02, polish-7 F15)
- Weld worn props with a Weld whose C0 is computed in the limb's own space, not a WeldConstraint after setting world CFrames: a prop showed up "near the elbow" in play. (user 2026-12-02, polish-7 F15b; retest confirmed the fixed-C0 Weld keeps it at the wrist)
- Check an asset id's type before using it as an image (GetProductInfo / game:GetObjects): a spec's "web texture" 634287515 was a 3D model, and a Decal id needs its inner image id. (user spec 2026-12-02, cocoon)

## Building and placement

- Read a function's type signature before calling it (e.g. `WebFx.line` wants the nozzle Attachment, not a Vector3). (web-shooter F25)
- Before changing a config number, grep the config's self-check asserts for it: CombatConfig asserted WEB.Gap > 0, so Gap = 0 broke every require. (web power, 2026-12-02)
- When raising a range, check everything tied to distance still works at the new range (the pull's 0.3 s yank cap moved a 300-stud target ~21 studs). (web power, 2026-12-02)
- Every VFX instance (Beam, Attachment, anchor part) also goes to Debris with a max life, so a missed cleanup or a dropped "release" message can never leave it in the world; send "release"-type messages before other early returns. (user report 2026-12-02: permanent webs)
- Never sanity-check a position against the world origin (`pos.Magnitude < 1e5`): arenas and test maps sit 50,000-350,000 studs out, so the laser silently dropped every aim update on all maps but Beach ("locks onto a random spot" on MoonBase). Check distance from the player's root instead. (user 2026-12-03, laser eyes)
- Place props on uneven terrain by raycasting down to the real surface, not at a planned height; check big models' scale against the area. (custom-arenas F13: floating trees)
- Clamp geometry that depends on the map (e.g. rope length vs anchor height) so edge cases don't put arcs underground. (web-shooter F35)
- Camera-relative movement for dodges/aim, not character facing: default camera turns the character. (melee-combat D2)
- One uploaded asset per thing: record ids in findings and never re-upload; ask before any upload. (web-shooter F15, F19)

- Roblox can't tell a trackpad from a mouse (both report MouseEnabled): right-click-only actions need a player choice. SettingsClient (button under TEST ARENA opens a centered SETTINGS menu, "Camera Lock" row: ON/OFF buttons under a one-paragraph description; the player-facing name is Camera Lock, not trackpad/mouse) sets the local `Trackpad` attribute (ON = true; name kept in code). It is camera lock only: powers use left click and E swaps modes for everyone, so no power reads `Trackpad` (user 2026-12-04). Keep the menu text general, add new settings as rows there. Trackpad turns on TrackpadClient: cursor LockCenter + hidden + centre dot, written in a RenderStep after Camera (the camera scripts reset MouseBehavior every frame); it starts unlocked and only LeftAlt toggles it (respawn keeps the choice); it stands down when CameraType isn't Custom (turret owns the mouse). New menus that need clicks: free the cursor by name in TrackpadClient.canLock, as the Settings "Panel" does. (user 2026-12-04, three times)
- "N dps" from the user may mean the damage number shown per hit, not per second: for tick-based powers ask, naming the tick rate and the resulting per-second total. (user 2026-12-03: laser "15dps" meant 15 per tick)
- First-person eye beams start just above the camera (`cam.CFrame * CFrame.new(0, 0.9, 0.2)`) so they run from the top of the screen to the aim; starting below read wrong to the user. (user 2026-12-03, laser eyes)
- MCP save_place can fail with "Server Save Failure ... HTTP 500 Unknown Error" (Roblox-side, see get_console_output): don't loop retries; ask the user to Ctrl+S a bit later. (2026-12-03, laser eyes)

## Testing

- Check the test setup before calling something a bug (spawn facing, floor bounds, target in range). (teleport L1, F8)
- After each change, re-check the exact case that failed and write down what was observed. Check it with execute_luau in Edit where possible; for feel or visual checks, ask the user to playtest (steps + what to report) instead of running an MCP playtest. (user request 2026-12-02: MCP playtests are slow and Studio looks frozen)

- In an MCP playtest, powers do nothing in the lobby until the player has `InTestArena = true` (CanFight); set it on the server with the power's OnApply, or a "no effect" result means nothing. (polish-9 F20, 2026-12-02)

## User preferences and corrections

- Only remove map parts the user named; invisible perimeter Barriers are not decoration. (custom-arenas F18: removed by mistake)
- Punch/swing animations: keep arcs readable and grounded; a big vertical arm arc with the other arm raised read as "a weird slap/dab combo". Show a capture before tuning further. (melee-combat F5)
- When an outside spec says "strict", follow it but skip the one part that breaks a mechanic and say why (auto-aim on the Z swing would snap to players, and a swing refuses bodies). (user, web power 2026-12-02)
- A wind-up delay before a hold ability must re-check the key is still held after the wait, or a quick tap starts a swing that never ends. (web power 2026-12-02)
- When the user gives a guide ("use it as a guide but do what you think is best"), decide and record the choice as a D-entry; don't stall asking.
- Fit worn props and body VFX to each body's real part shapes and sizes (round vs boxy limbs, slim/wide body types, head and legs), not to a blocky R15 template; test on more than one rig. (user, web-shooter polish F11)
- Two-wristed powers: every key that fires a web alternates wrists, and the side travels in the remote payload; the server passes on only "L"/"R". Resetting a pose must clear both arms' timers, in every reset path (release, end, death): endSwing cleared only rUntil and a left swing's arm stayed stuck. (user "make Z alternate like X", polish-5 F12; user retest polish-7 F17)
- First person: the camera sets LocalTransparencyModifier on every character part, and only when its own value changes. Parent Beams/VFX outside the character so they never hide with it (works). Writing LTM = 0 on arm parts at Camera+1 sticks and renders (measured in play); if arms still hide, the trigger in our own code is wrong, not the camera. Measure LTM per frame in play before blaming the engine, with a temporary print inside the script that owns the state (a separate logger missed the fire and misled a whole chat). A posed arm pointing straight at the target runs along the first-person view line and shows only as the band's round end: in first person aim from the shoulder ~33 deg down and out to its own side (fixed angle, so any target distance looks the same); keep third person aimed straight. (polish-9 F20) Layered clothing (an Accessory Handle with a WrapLayer) culls the body skin under it: un-hiding an arm in first person must un-hide those garments too, or only the hands and gadget show; both arms share the garment, so set it once per frame (shown if either arm is posed), not per arm. (polish-10 F23, D4) (user request and retest 2026-12-02, polish-7 F16, polish-8 F18-F19)
- "Key X does nothing while sprinting": log every InputBegan for that key with `UserInputService:IsKeyDown(LeftShift)` before touching game logic. If the key never logs with Shift down but other keys do, the key never reaches Roblox (keyboard ghosting / Studio shortcut): give a second key, don't change code paths. (polish-11 F25)
- Studio MCP multi_edit `replace_all: true` can report success and change nothing: after any bulk rename, count the old and new strings with execute_luau (`src:gsub`) and redo misses as explicit single edits. (polish-12, FireServer("Z") rename)
- Renaming a power's key means renaming its Registry `Key` too: AbilityService routes by `power.Key == key` from the client's FireServer first argument, and the HUD/test arena show it. Change Key, Description and every FireServer tag together. (polish-12 D6)
- Studio MCP script_read with a line range: set should_read_entire_file=false AND end_line_one_indexed_inclusive (the name ends in _inclusive), or it errors. (polish-13)
- Studio MCP execute_luau caches `require` across calls: after editing a ModuleScript, require a `:Clone()` (parented beside it) to check the new code, or you read the old values. (2026-12-03, SwingShotSpeed read nil)
- Web effects that start something (C swing) should show the web flying out first and start the effect when it lands, re-checking the key is still held. A tweened line end at 600 studs/s still read as "appears instantly, just delays the pull": copy X's bolt (a Neon tip moved in RenderStepped, line to its attachment), clamp travel to 0.1-0.25 s so it is always seen but never slow. (user 2026-12-03, two rounds)
- Aim previews (the swing X marker) must reuse the action's own pick (aim → body refuse → reach → edgeAim), never a copy, or the mark lies; run the cheap direct ray each frame and the ray-heavy edgeAim at ~10 Hz with position smoothing. (user 2026-12-04, WebClient swing marker)
- Aim-assist for surfaces (C swing into the sky): widen rings of rays round the aim, take the smallest-angle hit that passes the same body/`reach` checks the cast uses, then halve the angle to find the edge. Filter with the real checks inside the search, or it picks an edge the server refuses. (user 2026-12-03, WebClient edgeAim)
- Studio MCP execute_luau shows only the first returned value: return one string.format(...) with every result you need, or later values are silently lost. (polish-13)
- Luau: a line starting with `(` (e.g. `(x :: T).Prop = v`) after another statement fails as "ambiguous syntax": put the cast in a local first. Always loadstring-check edited scripts. (test-map-select, 2026-12-03)
- Every power's OnApply runs inside pcall in AbilityService.Equip: an OnApply that throws (the web-shooter arm-mesh fit on some avatars) skipped `equipped[player] = e`, so the server refused every action for that account while its client-side bits (C swing) still worked. Cosmetic fitting must never block equipping. (user 2026-12-03: X only worked on the original account; F27)
- Tooling on this PC: no Python, and the stay-in-project hook blocks the scratchpad, $TEMP and ../.. paths. For file edits use Edit/Write or node on a file inside the project, run Bash from the project root with project-relative paths, and give rm literal paths (`rm $VAR/*` is blocked); for Git Bash heredocs with backslashes, use the Edit tool instead. (power-standards 2026-12-05)
- Building a new power: follow docs/power-standards.md (structure, remotes, CombatConfig numbers, balance). (power-standards 2026-12-05)
