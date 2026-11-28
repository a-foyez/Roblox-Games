# Hand-off: Laser Eyes power

## Goal
"this is a gemini prompt. use it as a guide but do what you think is best. use blender or the vfx studio plugin"
The pasted prompt (guide, not strict): Build a "Laser Eyes" superpower for my Roblox arena game using our Luau/Rojo architecture. Implement this with strict client-server separation for security and smooth VFX replication. 1. Core Targeting & Movement Mechanics: Camera-Center Aiming: The laser must fire exactly where the center of the player's camera is pointing. Cast a ray from the camera through the center of the screen to find the `HitPosition` in the world. Character Camera Lock: While the power is active, the character must lock to face the camera's look direction. Disable standard `AutoRotate` and use an `AlignOrientation` (or continuously update the HumanoidRootPart CFrame locally) so the character perfectly tracks the camera movement in real-time. Beam Origin: The lasers must physically originate from the character model's eyes (Head/Face attachments), drawing a continuous beam or stretching parts from the eyes to the raycast `HitPosition`. 2. Animation & VFX Requirements: Startup Sequence: Create a highly polished, dramatic startup animation before the beam fires (e.g., the character tilts their head back, hovers slightly, or charges up glowing particles around their eyes). Impact Effects: Spawn a noticeable flame or mini-explosion VFX at the raycast `HitPosition`. Use a `ParticleEmitter` that continuously emits fire/sparks as long as the laser is hitting a surface. Beam Visuals: Use high-quality glowing `Beam` instances or neon cylindrical parts that look intense and heat-based. 3. Client/Server Architecture: Client: Handles the camera raycasting, forcing the character rotation, playing the startup animation locally for instant feedback, and sending the `HitPosition` to the server via RemoteEvent. Server: Validates the raycast (checking distance/line-of-sight from the player's head), applies damage to hit targets, and broadcasts a VFX event to all other clients so they see the lasers and impact explosion smoothly. 4. Nerf Hooks: Leave empty hooks in the logic for future counter-nerfs. Examples to keep in mind for structure: "Cross-eyed" (lasers fire at diverging outward angles), "Overheating" (taking tick damage if held too long), or "Near-sighted" (lasers fizzle out after 15 studs). Please provide the modular Luau scripts (Client Controller, Server Handler, and VFX Module) and list exactly which physical instances (Attachments, ParticleEmitters, Beams) need to be created in the rig or replicated storage. Since you'll be locking the character's rotation to the camera, using an `AlignOrientation` constraint updated on `RunService.RenderStepped` on the client is usually the smoothest way to keep the body perfectly synced with the mouse/thumbstick without stuttering. Claude should handle that in the client script.
Source: user message, 2026-11-28 21:05

## Done when
Not stated word for word. From the prompt: "Please provide the modular Luau scripts (Client Controller, Server Handler, and VFX Module) and list exactly which physical instances (Attachments, ParticleEmitters, Beams) need to be created in the rig or replicated storage."
Source: user message, 2026-11-28 21:05

## Don'ts
"use it as a guide but do what you think is best" (no other don'ts given). Project rules: no Rojo yet (edit the live place via Studio MCP), server-authoritative, --!strict.
Source: user message, 2026-11-28 21:05; CLAUDE.md

## Status
Closed at hand-off #3, continued in jobs/2026-11-28-laser-eyes-2/

## Route so far
1. Read AbilityRegistry, AbilityService, Teleport client path (F1-F6); design D1-D6.
2. Resumed: settled F7 (damage paths); added Hit callback D7 and Hold/cooldown D8.
3. Built the server side and playtested it (F8).

## Next action
Build the client: (a) ReplicatedStorage.LaserFx ModuleScript (D3 startup + D5 beams/impact) with Start(char), Update(char, endPos, hitSurface), Stop(char); (b) DraftClient: E InputBegan -> FireServer("E","start"); while held send the screen-centre aim ~10x/s (raycast like the F handler, exclude characters, max 160 studs); InputEnded -> "stop"; camera lock D4 (AutoRotate off + AlignOrientation in RenderStepped, restore on stop/death); OnClientEvent "Laser" branch calls LaserFx. Then the methods.md playtest with screen_capture, save, and write the instance list for the user (Done when).

## Read first
1. jobs/2026-11-28-laser-eyes/findings.md (D3-D5 and D8 are the client spec)
2. jobs/2026-11-28-laser-eyes/methods.md
3. In Studio: StarterPlayer.StarterPlayerScripts.DraftClient lines 336-385 (input + OnClientEvent), ReplicatedStorage.TeleportFx (VFX style)

## Leads to re-check
None

## Results to reuse
- F8 playtest numbers: the server works; do not re-test it alone.
- methods.md playtest steps 1-6.

## Waiting on me
None

## Don't redo
Reading AbilityService, MatchInstance, TestArena, AbilityRegistry (F1, F2, F7, D7, D8 cover them). The server-side build (done, v118).

## Gotchas
- The server sends no per-tick "Laser" messages during the 0.45 s charge; the client plays the startup on "start".
- The server auto-stops the beam after 0.45 + 4 s; the client must handle a "stop" it did not ask for (release the camera lock).
- Client aim is only a direction hint; the server casts from Head * EYE_OFFSET, so the client beam origin should use the same offset.
- User wording "blender or the vfx studio plugin": beams + particles need no meshes.

## Studio/Blender state
- Place saved in Studio: yes, v118 (server-side laser edits)
- Rojo in sync: not used
- .blend files: None
- Only in Studio (not in this folder): edited AbilityRegistry, AuctionPowers, AbilityService, MatchInstance (Equip hit callback), TestArena (Equip hit callback)

## Queue
None

## Chain so far
- Started by session 59d95c07-d321-489f-873b-0145fedaba88 at 2026-11-28 21:07
- Hand-off #1 saved 2026-11-28 21:12 by session 59d95c07-d321-489f-873b-0145fedaba88
- Resumed by session 44b8897d-6ede-4699-954a-3268a02c1bed at 2026-11-28 21:09
- Hand-off #2 saved 2026-11-28 21:13 by session 44b8897d-6ede-4699-954a-3268a02c1bed
- Resumed by session f6d07ada-5494-44a6-b78b-aa35d9a31bfa at 2026-11-28 21:13
- Closed, continued in jobs/2026-11-28-laser-eyes-2/
