# Design philosophy: "Choose a Power, GET NERFED!"

The baseline for every new power, model or effect. Read this before conceptualising, scripting or modelling a power.
Built from the owner's Style Bible in `reference/` (git-ignored copy) and the live place (`docs/power-standards.md`,
the detailed rulebook: this page says *what* and *why*, that one says *exactly how*). Jobs:
`jobs/2026-12-06-design-philosophy/` (first pass + deep-pass notes `notes-*.md`) and `-2/`.

Priority when sources disagree: the owner's latest word > this game's notes > `reference/Action Battle/` >
`reference/` method notes. Settled and open clashes are at the bottom; raise any new clash, never pick silently.

## The game in one line
A 1v1v1v1 sword arena where every fighter carries a superpower: every power must read in half a second from across
the arena, hit hard with a clear tell, and have counterplay, because three other people are watching and reacting.

## 1 Visual and aesthetic standards
Style: **Action Battle** (`reference/Action Battle/0 Overview.md`): intense, darker and more serious, no blood or gore.
- **Colours:** dark base `#2A2230`, steel `#C8D0DA` for blades, white = "hot" (impact cores, rims); team glow red
  `#FF2A3A` vs blue `#2E9BFF`, worn on rims, outlines, spikes and cracks, never as the body or VFX core (S05, S67).
  Each power owns **one** accent colour shared by its model and its VFX (Tesla cyan, Guardian red, HexBarrier pink),
  as thin lines, gems or edges. Detail: power-standards 6 "Palette".
- **Lighting:** cool, slightly dim, blue-grey ambient so glows and sparks do the highlighting; never washed-out bright,
  no heavy bloom (S16 lost its shape in bloom). Nothing glows while idle; glow is earned by hits.
- **Models** (`reference/00 START HERE.md`, `Character and Model Design Method.md`, 27 renders, 4 .blend files):
  - Roblox-made, "a little blocky, not too blocky": bevelled boxes (ONE-segment chamfer, 0.02-0.06 studs, 0.04
    default; trims 0.01-0.015), 8-sided cylinders (6 for bolts, 4 for rods) turned so a flat face points forward,
    wedges, spikes. Round = polygon, never smooth. Every face flat-shaded (0 smooth faces); no live modifiers.
  - Characters are 8/6/4-sided lofted tubes with spikes; silhouette carried by horns, claws, ears, capes.
    Effects are flat cards, stars, shards, jittered low icospheres ("never a smooth ball").
  - 3-5 flat colours: dark base in a few shades + 1-2 identity colours + ONE glow. Neon only for glow zones (eyes,
    claws, gems, runes set in dark recesses, edge lines). Detail comes cheap from rivets, bolts, trims.
  - 2.6k-6.2k tris per model, max 20k per mesh. One mesh per part+colour named `<Part>_<What>_<HEX>`, material
    `M_<HEX>`; Studio reads colour from the name. Scale checked beside a 5-stud blocky avatar.
  - Charge or state shown in the object itself where possible (Backfire shield fills up), not only on a HUD.
  - Power tiers: one shape recoloured (white -> yellow -> orange -> red), or more layers added, not more particles.
- **Arenas:** a walled or edged play floor, centre clear, 3-6 big point-symmetric covers, one landmark, decor outside
  the bounds; every standable top reachable without powers or covered by a `SlipZone`; `Barrier_*` walls on edges only;
  kill Y or walls; spawns on the fight floor facing the action. Round walled floors (colosseum, moon base) suit 1v1v1v1.
- **UI:** big readable bars, team colours, dark panels, little text; thin in-match HUD (timer top centre); one bright
  call-to-action, everything else muted; world markers clamp to screen edges with distance; no square tile pattern.

## 2 Coding architecture
One power = **four pieces**, all `--!strict`, server-authoritative (power-standards 1-3):
1. **Registry entry** (`ReplicatedStorage.AbilityRegistry`): data only; `OnApply` just stamps a `<Name>Power`
   character attribute that the client watches.
2. **Numbers** (`ReplicatedStorage.CombatConfig.<NAME>`): every tunable with units and who changed it and when
   (`-- Mahfuz, 6 Dec 2026 (was 100)`); shared formulas and hitbox maths as **pure functions** (raycast passed in as a
   parameter) with load-time self-checks whose assert messages state the design intent in words. No magic numbers.
3. **Server module** (`ServerScriptService.<Name>`): validates every message (typeof, NaN, distance from the root,
   Reach/Slack), recasts rays itself, runs the use gate, spends stamina last, deals damage only through `Combat.deal`
   (blockers, crits, floor of 1; returns `(lethal, "blocked"?)`, so skip knockback when blocked).
4. **Client script** (`StarterPlayerScripts.<Name>Client`) + optional `<Name>Fx` module: input, aim, prediction and
   all looks; never decides outcomes. Missing FX pack = nothing drawn, the power still works.

Patterns that repeat everywhere:
- **One shared RemoteEvent** (`Remotes.Ability`, `FireServer(key, msg)`); a power's own remote only for fast streams,
  rate-limited. Looks go out as `FireAllClients("<Name>", owner, verb, ...)`.
- **Plan once, draw everywhere:** the server plans a whole flight/beam at release (`C.barrelPath`, Inferno slices)
  and broadcasts one message; every client redraws the same path. Delayed casts carry a server time (`fireAt`) so
  clients sync from `GetServerTimeNow` without extra messages.
- **State in attributes** (server-time ends, `State`/`StateAt`, stamina as Base/At/Drain + a pure curve both sides
  evaluate): clients draw without remotes, late joiners catch up, zero per-tick traffic.
- **Hooks instead of coupling:** `Combat.onAttack`, `onDealt`, `blockers`, `threat` let powers react to each other
  without circular requires.
- **Shared helpers reused, not copied:** `ComboBoxer.victims` (box hitbox + lag rewind), `C.bodyOf`/`C.solidRay`/
  `C.segDist`, `Combat.launch` (ragdoll throws, Heavy halves), `Combat.numberFor` (one counting-up number for ticks),
  `Shockwave.stun`/`release`, `Guardian.push`, `MoveFx` (clips, holds, hit-stop, shake, `face`).
- **Cleanup and safety:** per-player tables cleared on PlayerRemoving, `X.clear` on unequip, weak-keyed per-body
  tables, a timeout on every phase (held clips let go after `HOLD_MAX`), re-check the cast is still live after every
  hit, tick catch-up capped, per-victim `pcall`/`task.spawn`, one Heartbeat per module, `X.debug()` read-outs.
- **Performance:** effects built client-side only; distance cull (150 studs: core and glow only past it; big beams
  400); reuse emitters with `:Emit(n)`; Blender FX meshes cloned and tweened, then Debris; attributes set on change only.

## 3 Mechanics and game feel
- **Limits:** no Registry cooldowns. Stamina (100, refills ~8 s) + a per-power `Gap` matched to the animation; drain
  powers pay a small up-front kick. No target = no cost. 800 HP players, punch 20.
- **Hitboxes:** server-side only. Boxes in front of the root aimed by the flat camera look, radius around a landing,
  line radius for shots, segmented beams (each slice clipped by its own ray so a wall stops only its part); wall rays
  stop hits; targets rewound by ping (max 0.25 s) or a small `Margin` in studs so runners can be hit.
- **Seen = hit:** effects are sized from the real hitbox and end at its far edge; a blast drawn past the hit "made
  runners look hittable" (V24). Your own blast is drawn at your click, not when the server answers.
- **Power budget by rarity** (C utility to SS second fighter) and **visible counterplay** on every strong effect:
  charge time, ground tell, drain, cancel-on-hit, overheat (power-standards 5).
- **VFX language** (`VFX Method.md`, `Action Battle - 5 VFX.md`, mana-ballista and set-ablaze sheets): telegraph
  (charge rings, wind-up glow) -> fast travel -> white-hot star impact -> short linger. Sharp slashes, shards, impact
  stars; white core + accent glow + **dark smoke behind**; layered (core, glow, body, detail, contrast, shape, ground,
  feel); "nothing arrives and holds": steady speed, solid ~0.15-0.17 s, gone by 0.5 s. Status effects escalate and
  decay in readable stages. Dust takes the floor's colour. Quiet when idle; one VFX language for the whole game.
- **Hit feedback, client only:** camera shake that fades with distance (honours `NoShake`), hit-stop (clips freeze
  0.06-0.08 s), a white flash (0.25 s: 0.12 s can't be seen in a match), damage numbers (yellow crit at 50+), one
  sound per move with pitch jitter, FOV kicks that restore the lens.
- **Sounds:** positional, on bones; all ids in one SFX table at the top of the FX module; cover movement, wind-up,
  release, idle; never silent when moving; Roblox-licensed audio first, check `IsLoaded`; the owner's ears decide.
- **Animations** (`reference/animations/`): baked from Blender into `MoveAnims` (`<Power><Action>`, 60 fps, built
  file, never hand-edited). Clips own a joint mask (upper-body attacks keep the legs walking); rest -> wind-up ->
  strike (slight overshoot) -> hold -> recover -> rest; quick punch 18 frames, heavy 24-33, big powers 30-96. Snap
  comes from spacing, not easing. Strike/release/hold frames are written as comments and mirrored as game constants:
  keep them in sync. No snap-back between clips (seam <= 1-2 degrees); projectiles leave the hand in an upward arc;
  game physics is applied by code, never baked in a clip.
- **Process:** before any model or VFX, interview the owner with numbered questions and lettered options plus a
  recommended pick; build from a script (`build-<name>.py`, rebuild never hand-edit); renders 3/4 front, side, close-up;
  one change per round in the owner's words; review effects with a slowed frame strip against the five tests first
  (`VFX Method.md` 10); feedback words map to settings (`VFX Method.md` 11: change 1-2 settings per round).

## Settled clashes (reference vs the live place)
**Owner, 2026-12-06: "Follow the reference"** for all five below. New powers use the reference rule; these override
power-standards 4 and 6 where they differ. Existing powers keep their current look until the owner asks to update them.
1. **Hit feel strength:** reference dials say every hit = shake 0.6-1.2 studs, hit-stop 0.06-0.08 s, flash 0.1-0.15 s;
   the place uses shake 0.2 studs for 0.12-0.14 s and no hit-stop.
2. **Textures:** reference says VFX Studio library flipbooks, Roblox `smoke_main`/`sparkles_main` as filler only; the
   place uses built-in `fire_main`/`smoke_main` first, uploads only for special shapes.
3. **Layer count:** reference minimum 6 layers per hit, 7 per special; place impacts use about 4-5.
4. **Highlight:** reference allows a Highlight rim only on the biggest effects (31-on-screen limit); the place uses a
   Highlight for character fades.
5. **Model shading:** reference wants flat shading and bevelled blocky shapes; place models export smoothing and follow
   the "Quality-First Directive" (custom meshes, never stacked primitives).

## Open clashes from the deep pass (owner to decide; until then this page's rule above stands)
- **C6 Style family:** all 24 VFX Recipes (incl. V22-V24, this game's ancestors) and arenas M07-M13 are filed
  **Bright and Fun**; none is Action Battle, and START HERE says one style per game, never mix. Pick: (A) Action
  Battle, reuse recipe *timing and structure* only, recolour (recommended); (B) switch the game to Bright and Fun.
- **C7 Shake and hit-stop:** recipes use little or no shake (V24: only on your own landed hits); VFX Method 11 says
  hit-stop 0.05-0.08 s vs the dial's 0.06-0.08. (A) keep settled clash 1 for everyone (recommended for hits on you);
  (B) recipe style: big shake only on your own landed hits.
- **C8 Screenshot style:** S05 (only Action Battle shot) is bright daylight and shows blood; UI shots use Bright and
  Fun colours; approved weapons carry pink/gold/cyan toy-like accents that compete with team red/blue. Proposed rule:
  no blood; reuse UI layouts not palettes; power accents must not be pure red or blue (cyan kept off team-blue hue).
- **C9 Shapes:** effects use 12-sided tubes and icosphere orbs; Inferno layers see-through glow shells; Guardian
  armour metallic 0.35; characters are bevel-less lofts. Proposed: allowed for effects and characters, still flat-shaded.
- **C10 Arena size:** recipes are 3v3 squad maps; a 180x180 or r102 floor may be too big for four players. Proposed:
  colosseum/moon-base shape, floor size set by a playtest.
- **C11 Rings on impact:** Bright and Fun Changelog (5 Dec) bans circles, rings, ground lines and spheres on impacts;
  Action Battle VFX note lists shockwave rings. Reference renders use rings on travel/charge only, stars on impact.
  Proposed: rings for telegraph and travel, stars and shards on impact.
- **C12 `bodyOf` home:** reference and live CombatConfig hold `C.bodyOf`/`solidRay`/`segDist`; power-standards 3 says
  reach `bodyOf` via Ballista. Proposed: fix power-standards to say CombatConfig.
