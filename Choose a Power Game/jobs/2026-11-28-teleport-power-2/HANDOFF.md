# Hand-off: Teleportation power (part 2)

## Goal
this is a gemini prompt. take it as a guide but do what you think is best

The power is "Teleportation". Please implement the Luau module for this power using our Rojo/Luau architecture.

Here are the specific requirements:

1. Targeting & Raycasting:
- The teleport destination should be based on a raycast originating from the center of the player's screen (Camera).
- Normal Surface Teleport: Teleport the player's character to the surface the raycast hits within the arena.
- Barrier Edge-Case: If the raycast hits the arena boundary/barrier (e.g., tagged or named "Barrier" or "ArenaWall"), the player must NOT teleport outside or inside the wall. Instead, calculate a safe drop-down offset so they teleport onto the ground immediately next to the barrier.

2. Visuals & Animation (The Spatial Fold):
- I want a highly polished "spatial fold" effect. When initiating the teleport, the space (and character) should visually fold and warp into a tiny dot.
- Upon arrival, space should fold/warp back out, accompanied by an arrival animation for the character.
- VFX Asset Instruction: I want the highest quality result. Please write the necessary Luau code for the VFX playback (Tweens, ParticleEmitters, etc.), and explicitly tell me the best way to get the visual assets. Tell me whether I should use a specific Roblox VFX Studio plugin or Blender to create this "spatial warp" mesh/particle, and give me the exact steps or prompts to generate those assets if they need to be imported.

3. Nerf Architecture (Strictly PREP ONLY):
- Build the power modularly so it is ready to receive nerfs, but DO NOT implement the nerfs yet.
- Create an empty hook, state, or function (e.g., `applyNerfs(nerfType)`) inside the module.
- Leave a comment in the hook for a future "Random Reattachment" nerf (where the player's body parts are attached randomly, making them look mangled). Keep the logic completely empty for now.

Please provide the Luau code for the client-side targeting/input, the server-side validation/teleportation execution, and the VFX handling, along with the asset creation instructions.
Source: user message, 2026-11-28 20:09

## Done when
Please provide the Luau code for the client-side targeting/input, the server-side validation/teleportation execution, and the VFX handling, along with the asset creation instructions.
Source: user message, 2026-11-28 20:09

## Don'ts
DO NOT implement the nerfs yet. Keep the logic completely empty for now.
Source: user message, 2026-11-28 20:09

## Status
All code is built in Studio (B1-B4), place saved (v112), and server/teleport logic passes the playtest (F8-F10). Left: the final reply to the user (code summary + asset instructions). VFX look itself was not checked by eye (MCP tests are headless reads).

## Route so far
1. Previous job jobs/2026-11-28-teleport-power/ read the power system and designed D1-D5 (see findings: F1-F7, D1-D5).
2. Built Registry entry + Draft skip (B1), server Actions.Teleport + applyNerfs hook (B2), TeleportFx module (B3), DraftClient F key + handler (B4).
3. Playtest: L1 was a bad aim off the floor (F8); floor teleport, barrier step-back, SafeZone reject and bad input all pass (F8-F10).

## Next action
Write the final reply to the user (Done when): plain-English summary of the code per part (client F-key targeting in DraftClient, server validation in AbilityService Actions.Teleport/teleportTarget/applyNerfs, VFX in ReplicatedStorage.TeleportFx, Registry/Draft NerfsPending), where each lives in Studio, and asset instructions: Blender for the FoldMesh (warped glass shell, import as MeshPart into ReplicatedStorage.TeleportAssets.FoldMesh), a particle texture for FoldParticles (ParticleEmitter in TeleportAssets), and Animation Editor / Moon Animator for ArriveAnim (Animation in TeleportAssets). Read TeleportFx with script_read first to quote exact asset names. Ask the user to press F in the test arena to judge the look. Then close the job.

## Read first
1. jobs/2026-11-28-teleport-power-2/findings.md

## Leads to re-check
None

## Results to reuse
- Studio: ReplicatedStorage.TeleportFx (new), edits in AbilityRegistry, Draft, AbilityService, DraftClient (B1-B4).

## Waiting on me
None

## Don't redo
Reading the power system (F1-F7); writing B1-B4 (already in Studio, saved v112); the playtest (F8-F10 all pass).

## Gotchas
- Arena "Barrier_*" parts are invisible (Transparency 1) but still hit by raycasts; do not filter out transparent parts.
- Client owns its physics: the owner's client moves its own root in the "Teleport" handler (F3).
- Never set Health to 0 in AbilityService (MatchInstance handles knock-outs).
- script_read with a line range errors in this MCP; read whole scripts.
- Bash hook blocks some multi-line commands as "outside the project"; use Write/Edit/PowerShell for job files.
- A rejected server teleport still spends the 8 s cooldown (lastUsed set before the action); the client only sends in-range hits.

## Studio/Blender state
- Place saved in Studio: yes, 2026-11-28 20:24 (version 112); no edits since (save_place said NotNeeded 20:31), playtest stopped
- Rojo in sync: not used
- .blend files: None
- Only in Studio (not in this folder): all game scripts, including the new ReplicatedStorage.TeleportFx

## Queue
None

## Chain so far
- Started by session 2d64ca2f-7d46-4356-895e-91304cb5dd66 at 2026-11-28 20:25 (continues jobs/2026-11-28-teleport-power/)
- Hand-off #1 saved 2026-11-28 20:27 by session 2d64ca2f-7d46-4356-895e-91304cb5dd66
- Resumed by session b1603b67-5871-4ecb-8d0e-2d264d73c7d1 at 2026-11-28 20:28
- Hand-off #2 saved 2026-11-28 20:32 by session b1603b67-5871-4ecb-8d0e-2d264d73c7d1
