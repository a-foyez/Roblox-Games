# Findings: power-standards

Current state only, under 8 KB. Each fact has a source and is SETTLED (verified, will not change) or
LEAD (may have changed, re-check before relying on it). Rewrite or drop facts that go stale.

## Facts
- F1 SETTLED: Studio open in Edit, id 58a49cec-8dad-4b33-a5d9-d733b878f92e, placeId 132554684595689. Source: list_roblox_studios 2026-12-05 17:45
- F2 LEAD: Power server modules in ServerScriptService (lines): Ballista 190, Beast 240, Mirage 492, WebShooter 236, Turret 479, Guardian 1017, Tesla 424, ComboBoxer 228, BearTrap 250, Meditation 124, Shield 262, Shuttle 144, Shockwave 268, Missile 351. LaserEyes and Teleport have no module of their own (likely inside AbilityService). Shared: AbilityService 416, Combat 260, MatchInstance 343, Draft 286, TestDummies 406, MoveFxRelay 68. Source: execute_luau line count 2026-12-05 17:46
- F3 LEAD: ReplicatedStorage shared: AbilityRegistry 319, CombatConfig 540, CanFight 7, Ragdoll 100, MoveFx 951, MoveAnims 1857, GuardianAnims 647, SuperUI 488, AuctionPowers 18, BidRules 276; FX modules TeleportFx 151, LaserFx 208, WebFx 208. Source: same
- F4 LEAD: Clients in StarterPlayerScripts: BallistaClient 745, BeastClient 551, MirageClient 87, WebClient 1132, TurretClient 841, GuardianClient 748, TeslaClient 596, ComboBoxerClient 663, BearTrapClient 194, MeditationClient 113, ShieldClient 600, ShuttleClient 511, ShockwaveClient 677, MissileClient 841, EnragedClient 143, RageMeter 62, PowerBar 201, DraftClient 461, CombatClient 438, MeleeController 244. Source: same
- F5 LEAD: Power models in ReplicatedStorage (descendant count): EnragedShockwave 9, ManaBallista 20, Werewolf 54, WebAssets folder 19, DeployableUnit 24, Guardian 72, Tesla 33, BoxingGloves 20, BearTrap 10, PhantomFist folder 2, Meditation 2, HexBarrier 56, ShuttleRacket 12, HumanMissile 9. Remotes folder 9. Source: same
- F6 SETTLED: Only Blender files on disk: jobs/2026-12-01-web-shooter/assets/ (WebShooter.blend/.fbx = 4 objects WS_Cuff/Plates/Metal/Core, 2,104 tris, asset 79194680136249; WebFx.blend/.fbx = FX_Ring, FX_Splat; PNGs WebBraid, WebStreak, WebFlare). Other powers' models were made in Blender too (user) but their .blend files are not in this repo: learn them from the Studio MeshParts. Source: ls + web-shooter findings F11/F15/F18
- F7 SETTLED: docs/lessons.md already has an architecture cheat sheet (Registry fields, AbilityService Actions, CombatConfig asserts, Combat.spend, e.hit, hotbar 1-9 + LMB + E mode swap). Source: read 2026-12-05 17:44
- F8 SETTLED: The web-shooter Blender pipeline was driven by a "Quality-First Directive" prompt: custom FBX MeshParts, not stacked primitives, UV-unwrapped, transforms applied, PBR/material zones, SurfaceAppearance/Neon accents, render-check in Blender and in Studio on an R15 rig. Source: jobs/2026-12-01-web-shooter/HANDOFF.md Goal

## Decisions
- D1: Deliverable is one file `docs/power-standards.md` (code structure, remotes, mechanics/variables, VFX/audio, balance/nerfs, model-making standards), linked from docs/lessons.md with one line. Why: user wants rules to follow later; docs/ is where long material goes (CLAUDE.md). Rejected: CLAUDE.md (60-line cap), a published artifact (internal reference for Claude).
- D2: Read the code in groups, one group per chat (system prompt is ~45% of context). Write each group's findings straight into the doc's section so nothing is lost at a hand-off. Rejected: reading all ~25k lines in one chat (does not fit).
- D3: Add a model section the Gemini prompt lacked, because the user's main goal is matching model quality: inspect each power Model (MeshPart vs Part counts, materials, colours, SurfaceAppearance, Neon, size vs R15) and open WebShooter.blend in Blender to learn the build method.
