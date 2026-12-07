# Findings: Samurai flame mode

Current state only, under 8 KB. Each fact has a source and is SETTLED (verified, will not change) or
LEAD (may have changed, re-check before relying on it). Rewrite or drop facts that go stale.

## Facts
- F1 SETTLED: Samurai server/client structure and messages are in jobs/2026-12-06-samurai-8/findings.md F17, F18; hotbar rule: E swaps a power's mode (lessons cheat sheet). Source: samurai-8 findings, docs/lessons.md

## Decisions
- D1: E toggles flame mode (E = mode swap on every power, lessons cheat sheet). Drain ~20 s per full bar (5 stamina/s), swing costs still apply; turns itself off at 0 stamina. Why: owner pick 2026-12-07 15:14. Rejected: 12 s, 30 s.
- D2: Flame hits (slashes + lunge) deal +30% damage. Why: owner pick 2026-12-07 15:14. Rejected: +50%, +15%.
- D3: Burn on flame hit: 3 s, 5 dmg every 0.5 s (30 total), a new hit refreshes, never stacks; burning target shows flames + smoke. Reuse SetAblaze burn code if it fits. Why: owner pick 2026-12-07 15:14. Rejected: 4 s x8, 2 s x5.
- D4: Trail = layered fire arc: yellow-white core ribbon on the edge, orange/red outer ribbon that fades fast, plus flame tongues shed along the arc that billow outward, rise and curl into dark smoke. Blade flame per reference image (orange/red tongues, yellow-white cores, licking toward the guard, embers). Research real flung-fire look before building. Why: owner pick 2026-12-07 15:14. Rejected: ribbon only, big rolling fire.
