# Findings: web-shooter polish 7

Current state only, under 8 KB. Older detail: jobs/2026-12-02-web-shooter-polish-6/findings.md (F1-F14).

## Facts
- F11 SETTLED: User retest of polish-5 asked for a closer grey-white cocoon, Z alternating arms, a round band on round arms and square on boxy ones, fitted to all body styles. Source: user message 2026-12-02 ~17:58 (words in HANDOFF Goal).
- F12 SETTLED: Z alternates wrists like X; user confirmed in play. Source: user message 2026-12-02 ~18:20.
- F13 SETTLED: The raycast cocoon (WebClient cocoon(), grey-white SmoothPlastic strands) is "fine for now" per the user. Rays hit limb Box collisions, so it hugs boxes, not round limb surfaces. Source: polish-6 F13; user message 2026-12-02 ~18:20.
- F14 SETTLED: AbilityRegistry armShape(arm, y, blocky) reads the forearm's mesh with AssetService:CreateEditableMeshAsync and calls it round or square; OnApply builds a Cylinder band (round) or Block band (square). Worked in Edit (blocky -> Block, Woman 239 -> Cylinder). In the user's live playtest a round avatar got square bands, so the mesh read was refused live (the old fallback was square). Source: polish-6 F14; user message 2026-12-02 ~18:20.
- F15 SETTLED: Fixes made 2026-12-02 18:22, place saved v202. (a) When the mesh can't be read, round is the default; square only when the Humanoid's GetAppliedDescription() has RightArm/LeftArm == 0 (the classic blocky arm) or the part isn't a MeshPart. A successful mesh read still decides. (b) Gadget parts are joined by a Weld with a fixed C0 in the arm's own space (was a WeldConstraint that copied world CFrames at apply time). Edit check: bundle 0 -> Block both sides, 239 -> Cylinder both sides, cuff at relY -0.26 / -0.18 (near the wrist end), Weld present. The live fallback path can't be run in Edit (the mesh read works there). Source: multi_edit + execute_luau 2026-12-02 18:23 (session d6e779a9).
- LEAD (F15b): The user saw one gadget "randomly sticking out near the elbow" on one player. Cause not proven. Best guess: the WeldConstraint took a stale/mid-move world arm CFrame at Equip, or the arm was resized after Equip (avatar scaling finishing later). The fixed-C0 Weld removes the first cause; a later arm resize would still leave the prop at old-size offsets. Ask the user which avatar and which arm, and whether it still happens.

## Decisions
- D1: Round is the default band; only detected square arms get square. Why: user asked ("make round the default and select square when a square character is detected"). Rejected: square fallback (wrong on most modern avatars).
- D2: Detect "square" from HumanoidDescription arm id 0 when the mesh can't be read. Why: reliable, no asset access needed. Rejected: arm Size ratio (round and blocky arms have similar boxes); raycasts (Box collision).
