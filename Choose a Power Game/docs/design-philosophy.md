# Design philosophy: "Choose a Power, GET NERFED!"

The baseline for every new power, model or effect. Read this before conceptualising, scripting or modelling a power.
Built from the owner's Style Bible in `reference/` (git-ignored copy) and the live place (`docs/power-standards.md`,
the detailed rulebook: this page says *what* and *why*, that one says *exactly how*). Job:
`jobs/2026-12-06-design-philosophy/`.

Priority when sources disagree: the owner's latest word > this game's notes > `reference/Action Battle/` >
`reference/` method notes. Past clashes and how the owner settled them are at the bottom; raise any new clash, never pick silently.

## The game in one line
A 1v1v1v1 sword arena where every fighter carries a superpower: every power must read in half a second from across
the arena, hit hard with a clear tell, and have counterplay, because three other people are watching and reacting.

## 1 Visual and aesthetic standards
Style: **Action Battle** (`reference/Action Battle/0 Overview.md`): intense, darker and more serious, no blood or gore.
- **Colours:** dark base `#2A2230`, steel `#C8D0DA` for blades, white impact cores; team glow red `#FF2A3A` vs blue
  `#2E9BFF`. Each power owns **one** saturated accent colour shared by its model and its VFX (Tesla cyan, Guardian red,
  HexBarrier pink). Detail: power-standards 6 "Palette".
- **Lighting:** cool, slightly dim, blue-grey ambient so glows and sparks do the highlighting; never washed-out bright.
  Nothing glows while idle; glow is earned by hits (`Action Battle - 7 Lighting.md`, `5 VFX.md`).
- **Models:** custom Blender meshes, Roblox-made, "a little blocky, not too blocky": bevelled blocks, wedges, 6-8-sided
  cylinders, flat colour per material zone, no textures. Detail comes from zone count: 10-25 for a prop, 50-75 for a
  body/NPC, 2-9 for an FX kit; dark base in 3-5 shades + one accent; Neon only for glow zones. Sleek, readable
  silhouettes (katana-like blades). Scale checked beside an R15 rig. Detail: power-standards 6;
  `reference/00 START HERE.md` "Model shapes"; `reference/Character and Model Design Method.md`.
- **UI:** big readable bars, team colours, dark panels, little text, no square tile pattern (`6 UI.md`).

## 2 Coding architecture
One power = **four pieces**, all `--!strict`, server-authoritative (power-standards 1-3):
1. **Registry entry** (`ReplicatedStorage.AbilityRegistry`): data only; `OnApply` just stamps a `<Name>Power`
   character attribute that the client watches.
2. **Numbers** (`ReplicatedStorage.CombatConfig.<NAME>`): every tunable with units and who changed it; shared formulas
   as functions; asserts for limits. No magic numbers in modules.
3. **Server module** (`ServerScriptService.<Name>`): validates every message (typeof, NaN, distance from the root,
   Reach/Slack), recasts rays itself, runs the use gate, spends stamina last, deals damage only through the `hit` rule
   AbilityService passes in (`Combat.deal`: blockers, crits, floor of 1).
4. **Client script** (`StarterPlayerScripts.<Name>Client`) + optional `<Name>Fx` module: input, aim, prediction and
   all looks; never decides outcomes.

Patterns that repeat everywhere:
- **One shared RemoteEvent** (`Remotes.Ability`, `FireServer(key, msg)`); a power's own remote only for fast streams,
  rate-limited. Looks go out as `FireAllClients("<Name>", owner, verb, ...)`.
- **State in attributes** (server-time ends, `State`/`StateAt`) so clients draw without remotes and late joiners catch up.
- **Hooks instead of coupling:** `Combat.onAttack`, `Combat.onDealt`, `Combat.blockers`, `Combat.threat` let powers
  react to each other (Guardian blocks, Mirage ends) without knowing each other.
- **Shared helpers reused, not copied:** `ComboBoxer.victims` (box hitbox + lag rewind), `Ballista.bodies`,
  `Shockwave.stun`, `Guardian.push`, `MoveFx` (clips, sounds, shake).
- **Cleanup and safety:** per-player tables cleared on PlayerRemoving, `X.clear` on unequip, weak-keyed per-body
  tables, a timeout on every phase, per-victim `pcall`/`task.spawn`, one Heartbeat per module, loops connected only
  while needed, `X.debug()` read-outs, self-checks at load.
- **Performance:** effects built client-side only; distance cull at 150 studs; reuse emitters with `:Emit(n)`;
  attributes set only on change.

## 3 Mechanics and game feel
- **Limits:** no Registry cooldowns. Stamina (100, refills ~8 s) + a per-power `Gap` matched to the animation; drain
  powers pay a small up-front kick. No target = no cost. 800 HP players, punch 20.
- **Hitboxes:** server-side only. Boxes in front of the root aimed by the flat camera look, radius around a landing,
  line radius for shots; wall rays stop hits; targets rewound by ping (max 0.25 s) so runners can be hit.
- **Power budget by rarity** (C utility to SS second fighter) and **visible counterplay** on every strong effect:
  charge time, ground tell, drain, cancel-on-hit, overheat (power-standards 5).
- **VFX language** (`reference/VFX Method.md`, `Action Battle - 5 VFX.md`): sharp slashes, shards, impact stars,
  shockwave rings; white-hot core + accent glow + **dark smoke behind** for contrast; layered (core, glow, body,
  detail, contrast, shape, ground, feel); timing **build-up 0.3-1 s, snap 0-0.1 s, fade 0.3-1.2 s**, every layer
  peaking on the animation's strike frame and the sound; quiet when idle; one VFX language for the whole game.
- **Hit feedback, client only:** camera shake that fades with distance (honours `NoShake`), hit-stop, a short flash,
  damage numbers (yellow crit at 50+), one sound per move with pitch jitter, FOV kicks that restore the lens.
- **Animations:** baked in Blender into `MoveAnims` (`<Power><Action>`), start and end at rest, no snap-back between
  clips, projectiles leave the hand in an upward arc.
- **Process:** before any model or VFX, interview the owner with numbered questions and lettered options plus a
  recommended pick (`reference/00 START HERE.md`, `Character and Model Design Method.md` 1). Review effects with a
  slowed frame strip against the five tests before the owner sees them (`VFX Method.md` 10).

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
