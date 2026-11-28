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
Investigated and designed (D1-D6). Nothing edited in Studio yet.

## Route so far
1. Read AbilityRegistry and AbilityService, grepped Teleport across scripts (see findings: F1-F6).
2. Wrote design D1-D6 in findings.md. Open lead F7 (how damage is dealt).

## Next action
Re-check F7: script_grep "TakeDamage" and read how melee hurts players/dummies. Then build in order: AbilityRegistry LaserEyes entry (D1) + AuctionPowers entry; AbilityService beam state + Heartbeat damage loop + nerf hooks (D2, D6), extending the remote handler for "start"/"stop"/aim; ReplicatedStorage.LaserFx (D3, D5); DraftClient E input + camera lock + "Laser" OnClientEvent (D2, D4). Then playtest (methods.md).

## Read first
1. jobs/2026-11-28-laser-eyes/findings.md
2. jobs/2026-11-28-laser-eyes/methods.md
3. In Studio: ServerScriptService.AbilityService, StarterPlayer.StarterPlayerScripts.DraftClient lines 330-400, ReplicatedStorage.TeleportFx (for VFX style)

## Leads to re-check
- F7: damage path for players and TestArena dummies.

## Results to reuse
None

## Waiting on me
None

## Don't redo
Reading AbilityRegistry and AbilityService in full (F1, F2 cover them).

## Gotchas
- The remote handler spends the cooldown on every accepted press (AbilityService line 139-140); a held beam's "aim"/"stop" messages must bypass the cooldown check or the beam breaks (F3).
- User wording "blender or the vfx studio plugin": beams + particles need no meshes; Blender only if a mesh is wanted later.

## Studio/Blender state
- Place saved in Studio: yes, nothing changed this job (last v117)
- Rojo in sync: not used
- .blend files: None
- Only in Studio (not in this folder): None for this job

## Queue
None

## Chain so far
- Started by session 59d95c07-d321-489f-873b-0145fedaba88 at 2026-11-28 21:07
- Hand-off #1 saved 2026-11-28 21:12 by session 59d95c07-d321-489f-873b-0145fedaba88
- Resumed by session 44b8897d-6ede-4699-954a-3268a02c1bed at 2026-11-28 21:09
