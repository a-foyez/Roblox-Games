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
Closed 2026-11-28 21:26: Done when met. Server (F8), LaserFx (F9) and DraftClient (F10) built and playtested end to end. Place saved v120.

## Route so far
1. Previous job jobs/2026-11-28-laser-eyes/: read the code (F1-F7), designed D1-D8, built and playtested the server side (F8).
2. Built ReplicatedStorage.LaserFx (D3 visuals, D5) and checked it on Dummy4 in edit mode (F9).

## Next action
None (job closed). Was: Edit StarterPlayer.StarterPlayerScripts.DraftClient (Powers section, lines 336-385): require LaserFx; E InputBegan -> FireServer("E","start"), start camera lock (D4: hum.AutoRotate=false + AlignOrientation OneAttachment on root, CFrame from camera flat look in RenderStepped) and a 10 Hz loop sending the screen-centre aim (raycast like the F handler, exclude characters, 160 studs, else ray end point); InputEnded E -> FireServer("E","stop"). OnClientEvent "Laser": (player, "start") -> LaserFx.Start(char); (player, Vector3, boolean) -> LaserFx.Update; (player, "stop") -> LaserFx.Stop and, if it is me, end the aim loop + camera lock. Also release on death/respawn. Then methods.md playtest (screen_capture during the beam), save, and give the user the instance list + script summary (Done when).

## Read first
1. jobs/2026-11-28-laser-eyes-2/findings.md (D4, D8, F9)
2. jobs/2026-11-28-laser-eyes-2/methods.md
3. In Studio: DraftClient lines 336-385 only

## Leads to re-check
None

## Results to reuse
- F8: server works; do not re-test it alone.
- F9: LaserFx API and edit-mode check.
- methods.md playtest steps 1-6.

## Waiting on me
None

## Don't redo
Reading AbilityService, MatchInstance, TestArena, AbilityRegistry, TeleportFx (F1-F7 cover them). Building LaserFx (F9).

## Gotchas
- The server sends no per-tick "Laser" messages during the 0.45 s charge; LaserFx.Start plays the startup on "start".
- The server auto-stops after 0.45 + 4 s; the client must handle a "stop" it did not ask for (release the camera lock, end the aim loop).
- Client aim is only a direction hint; the server casts from Head * EYE_OFFSET.
- The project hook blocks Bash commands containing backslashes; write files with Write/Edit instead.

## Studio/Blender state
- Place saved in Studio: yes, v120
- Rojo in sync: not used
- .blend files: None
- Only in Studio (not in this folder): AbilityRegistry, AuctionPowers, AbilityService, MatchInstance, TestArena (server side) and the new ReplicatedStorage.LaserFx

## Queue
None

## Chain so far
- Started by session f6d07ada-5494-44a6-b78b-aa35d9a31bfa at 2026-11-28 21:15 (continues jobs/2026-11-28-laser-eyes/, closed at hand-off #3)
- Hand-off #1 saved 2026-11-28 21:16 by session f6d07ada-5494-44a6-b78b-aa35d9a31bfa
- Resumed by session 4bc71c43-718a-44bf-9af1-6fdf8b7afc7c at 2026-11-28 21:17
