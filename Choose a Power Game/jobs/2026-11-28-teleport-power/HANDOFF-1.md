# Hand-off: Teleportation power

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
Design done (D1-D5), nothing edited in Studio. Note: the place has no Rojo (CLAUDE.md); code goes into the live place via the Studio MCP.

## Route so far
1. Read the power system: registry, server actions, client input/Blink (see findings: F1, F2, F3, F4, F7).
2. Chose key, remote shape, server validation, VFX module and nerf hook (see findings: D1-D5).

## Next action
Re-check F5 and F6, then edit in Studio: add Teleport to ReplicatedStorage.AbilityRegistry (D1, D5), add Actions.Teleport + aim arg + applyNerfs hook to ServerScriptService.AbilityService (D2, D3, D5), create ReplicatedStorage.TeleportFx (D4), add F key + "Teleport"/"TeleportFx" handlers to StarterPlayer.StarterPlayerScripts.DraftClient. Then playtest with methods.md, then write the asset instructions (Blender vs Roblox plugin) in the reply.

## Read first
1. jobs/2026-11-28-teleport-power/findings.md
2. jobs/2026-11-28-teleport-power/methods.md
3. Studio: ReplicatedStorage.AbilityRegistry, ServerScriptService.AbilityService, DraftClient lines 341-383

## Leads to re-check
- F5: does the draft read AuctionPowers only, or Registry.Powers too?
- F6: real names/tags of arena wall parts.

## Results to reuse
None (design only, in findings.md).

## Waiting on me
None

## Don't redo
Reading AbilityRegistry, AbilityService, DraftClient (summarised in F1-F4, F7).

## Gotchas
- AbilityRegistry self-check asserts 3 nerfs per power: a power with no nerfs breaks the require unless the check is changed (D5).
- Client owns its physics: move the character on the client after the server approves (F3).
- Never set Health to 0 in AbilityService (MatchInstance handles knock-outs).

## Studio/Blender state
- Place saved in Studio: no changes made this job
- Rojo in sync: not used
- .blend files: None
- Only in Studio (not in this folder): all game scripts

## Queue
None

## Chain so far
- Started by session 2612cb3d-bce2-4019-95f7-37007b92ad90 at 2026-11-28 20:09
- Hand-off #1 saved 2026-11-28 20:15 by session 2612cb3d-bce2-4019-95f7-37007b92ad90
- Resumed by session 4301e62b-3b89-43be-94ad-813bce33cc0c at 2026-11-28 20:14
