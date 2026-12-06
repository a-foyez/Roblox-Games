# Findings: Samurai power

Current state only, under 8 KB. SETTLED = verified; LEAD = re-check before relying on it.

## Facts
- F1 SETTLED: A power = Registry entry + CombatConfig.SAMURAI + ServerScriptService.Samurai + StarterPlayerScripts.SamuraiClient (+ optional ReplicatedStorage.SamuraiFx). LMB bound at priority 3000 returning Sink while Equipped == Id. Source: docs/power-standards.md 1, 2, 4.
- F2 SETTLED: Melee hitbox to reuse: box in front of the root by the flat camera look, `ComboBoxer.victims(...)` (lag rewind, mates, walls). Gap pattern for no-stamina attacks (Combo Boxer). Source: power-standards 3.
- F3 SETTLED: Body animation = clips baked in Blender (reference/animations/build_moves.py + pack_moves.js) into ReplicatedStorage.MoveAnims named Samurai + action, played with MoveFx.clip/loop/letGo; joint masks let legs keep walking. Other creators' animation ids don't load. Source: power-standards 4, design-philosophy 3, lessons.
- F4 LEAD: Base melee is punching (MeleeController, punch 20, every 3rd 40); the old sword was removed from MatchInstance. Source: jobs/2026-11-21-melee-combat findings F1; power-standards 5.
- F5 LEAD: Registry Key strings already used: F,E,R,T,G,C,Y,U,Z,V,B,N,J,K,Click. Source: power-standards 2 (check live).
- F6 SETTLED: New models: flat-shaded, bevelled blocky (0.02-0.06 chamfer), 8-sided cylinders, 3-5 flat colours, one mesh per part+colour named Group_Zone_HEX, 10-25 zones for a prop, built from a script (build-katana.py), renders 3/4 front/side/close-up, every Blender step written to methods.md. Source: design-philosophy 1 + settled clash 5; power-standards 6; lessons.
- F7 SETTLED: New-power hit feel: shake 0.6-1.2 studs, hit-stop 0.06-0.08 s, flash 0.25 s; at least 6 VFX layers per hit; impacts use stars/shards, not rings. Source: design-philosophy settled clashes 1, 3, 7, 11.

## Decisions
- None yet: waiting on the owner interview (HANDOFF Waiting on me).
