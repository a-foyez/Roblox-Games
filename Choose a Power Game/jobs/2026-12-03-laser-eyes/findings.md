# Findings: laser eyes adjustments

Current state only, under 8 KB.

## Facts
- F1 SETTLED: AbilityService LaserEyes dropped aim updates with msg.Magnitude >= 1e5. Test maps sit at pivot + (0, 10000, -index*50000), index = alphabetical order; MoonBase is #7 (~350k studs), so the beam kept its start-of-press direction. Only Beach (#1) worked. Fixed: (msg - root.Position).Magnitude < 1000. Source: script_read AbilityService + TestArena source, 2026-12-03.
- F2 SETTLED: Impact sparks replaced with 4 emitters using rbxasset fire_main / fire_sparks_main / smoke_main textures (flames, core, embers, smoke). Source: execute_luau test in Edit, 4 emitters enabled.
- F3 SETTLED: Beams were on Head attachments, hidden in first person. Now on an anchored workspace part "LaserEyes" moved in RenderStepped to head.CFrame, or cam.CFrame * (0,0.9,0.2) for the local player in first person (Width0 x0.25, eye glow off). Was -0.9 (bottom of screen); the user asked for top-to-middle 2026-12-03 22:20. Source: user playtest confirmed beams show; v250 top start not yet rechecked.
- F4 SETTLED: Damage is LASER_HIT = 15 per 0.1 s tick (150/s). Source: user choice 2026-12-03 22:00.

## Decisions
- D1: 15 per hit at 10 hits/s. Why: user picked it. Rejected: 15/s total, 2 hits/s, single tap.
