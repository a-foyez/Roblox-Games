# Power standards: how every power in "Choose a Power, GET NERFED!" is built

Rules to follow when building a new power. Learned from the live place (job jobs/2026-12-05-power-standards/).
Sections marked TODO are filled as later script groups are read.

## 1 Code structure (one power = 4 pieces)

| Piece | Where | Job |
|---|---|---|
| Registry entry | `ReplicatedStorage.AbilityRegistry` `Powers.<Id>` | Data only: Id, Name, Description, Rarity, Cooldown, Key, NerfPool, NerfsPending, Hold, OnApply |
| Numbers | `ReplicatedStorage.CombatConfig` `C.<POWER_NAME>` table | Every tunable number, with a comment block naming the server module and client script |
| Server module | `ServerScriptService.<Name>` ModuleScript | Validates and does the work; required by AbilityService |
| Client script | `StarterPlayerScripts.<Name>Client` | Input, aim, prediction, all the look; never decides outcomes |

Rules:
- Registry entry comment: one line saying what the power does, then "The rules are in ServerScriptService.X and
  CombatConfig.Y; StarterPlayerScripts.XClient ... reads the XPower attribute", plus `(Mahfuz, <date>)`.
- `OnApply` only stamps a character attribute (`<Name>Power = true`; e.g. `TeslaPower`, `ShieldPower`). The client
  script watches for that attribute to know its owner has the power. Props worn on the body (WebShooter) are cloned
  and welded in OnApply; wrap nothing in OnApply that can fail without the pcall AbilityService gives it.
- No OnRemove: each round loads a fresh character, which resets stats. Unequip cleanup goes in `AbilityService.Unequip`
  (call `<Module>.clear(player)` and clear the `<Name>Power` attribute) for anything that outlives the character
  (placed structures, flights, drains).
- Registry self-check asserts: `p.Id == key`, `#NerfPool == 3` or `NerfsPending = true`, Rarity in C/B/A/S/SS.
- Description: player-facing, plain, says the input ("Click to ...", "Hold click ...", "Passive. ..."), the stamina
  cost in brackets, and the key numbers (damage, range, duration). Keep it in step with CombatConfig.
- Passive powers: no `Key`, no hotbar slot; OnApply stamps an attribute (`RageAt`, `MeditationPower`, `LongDash`) that
  server/client systems read.
- `--!strict` at the top of every script; requires of power modules are cast `:: any`.

## 2 Client-server communication

- One RemoteEvent for all powers: `ReplicatedStorage.Remotes.Ability`. Client: `FireServer(key, msg)`.
  Server → clients: `FireAllClients("<Event>", player, ...)` for looks (e.g. "Teleport", "Laser").
- `key` is the power's Registry `Key` string; since the hotbar (4 Dec 2026) it is only a message id, not a real key:
  any unused short string works ("F","E","R","T","G","C","Y","U","Z","V","B","N","J","K","Click"). Pick an unused one.
- Hotbar: keys 1-9 send `FireServer("Equip", id | nil)`; server checks `id` is in the loadout's slots and sets the
  character attribute `Equipped`. A power's client acts only while `Equipped == <Id>`; left/right click use it.
  Two-mode powers set local player attribute `PowerMode` (E swaps) and PowerBar shows it.
- AbilityService.OnServerEvent order (copy into nothing; just register): key is a string → player has a loadout →
  `standing()` (alive, Fighting or TestMode) → not `Stunned` (unless an "ending" message) → power is the Equipped one
  → Registry Cooldown check (held powers only on "start") → `Mirage.clear`, `Meditation.act` → `Actions[id]`.
- To add a power to AbilityService: one `require` line, one `Actions.<Id>` entry calling
  `<Module>.use(player, hum, root, msg, inSafeZone, hitFn)` (or `.deploy/.summon/.fire` with an `alive()` closure:
  `function() return equipped[player] == e and standing(player, e) ~= nil end`), and for placed things a
  `<Module>.init(getHit, inSafeZone)` call so they deal damage with the owner's hit rule.
- msg shapes in use: a string verb ("toggle", "cast", "smash", "discharge", "leap", "launch", "stop"), a Vector3 aim,
  or a table `{kind = "...", point/at = Vector3}`. Held powers send "start", aim points ~10/s, "stop".
- Validate every msg in the server module: `typeof` checks, NaN (`v ~= v`), distance from the player's root (never from
  world origin: arenas sit 50,000+ studs out), and client-reported positions only within a `Reach`/`Slack` of the
  server's view. The server recasts rays itself; client aim is only a direction hint.
- The client owns its own character physics: movement the server approves is sent back for the owner's client to apply
  (Teleport, throws, knockback). Shortcut accepted in this codebase; damage is always server-side.
- PowerBar shows a cost under each slot: add the power's id to `PowerBar.COST` (`tostring(Cost)` or `Drain .. "/s"`).

## 3 Mechanics and variables

- All numbers in `CombatConfig.<NAME>` with a comment block in plain English explaining every field, with units
  (seconds, studs, studs/s, stamina) and who decided changes (`-- Mahfuz, 4 Dec 2026 (was 80)`). Add self-check asserts
  at the bottom of CombatConfig for any formula or limit (costs <= STAMINA_MAX, DPS caps, curve end points).
- Formulas live in CombatConfig as functions (`C.missileDamage(h)`, `C.shockwaveLeap(g)`) so server and client share them.
- Cooldowns: Registry `Cooldown` is 0 for every power. Limits come from stamina plus a power-local `Gap` (seconds
  between uses) checked in its server module, often matched to an animation clip's length.
- Stamina (`Combat`): max 100, refills on a curve in ~8 s after a 1 s delay. `Combat.spend(player, Cost)` returns false
  if short (then do nothing). Continuous powers use `Combat.drainBy(player, "<Source>", rate)` and set it to 0 when
  they end; check `Config.stamina(player) <= 0` to stop them. Stamina is attributes on the Player
  (StaminaBase/At/Drain) so clients draw it without remotes.
- Damage: never call `TakeDamage` directly. Call the `hit(model, damage)` function AbilityService passes in (the
  round/test-arena rule: who may be hurt, floor of 1 health) which goes through `Combat.deal`. Deal handles
  ForceField, blockers (Turret shield, Guardian blade, Hex Shield), Beast's half damage, Enraged reset, `onDealt`
  hooks and the damage number (>= 50 shows yellow critical).
- Set `Combat.from = origin` around a ranged hit (and back to nil) so blockers judge the real line. Post ranged aims to
  `Combat.threat(key, from, to, untilT, ongoing)` so the Guardian can step in; take it down (`threat(key)`) on stop.
- Check `inSafeZone(pos)` before hurting or placing; skip teammates with `C.mates(a, b)`.
- Hitboxes seen so far: server raycasts (laser, teleport), boxes in front of the root aimed by the camera's flat
  look (`C.punchBox`-style; Beast 10x12x16, Combo Boxer 10x8x12, Shield zone 8x8x20), radius around a landing
  (Shockwave 15, Missile 12-30), line radius (Ballista 3). TODO: confirm patterns in group B.
- Stun: character attribute `Stunned` blocks punches and powers. Ragdoll: `Ragdoll` attribute / `Combat.throw`.
- Player health 800 (`C.PLAYER_HEALTH`); plain punch 20, every 3rd hit 40.

## 4 VFX and audio
TODO (group C: clients, LaserFx, WebFx, TeleportFx, MoveFx).

## 5 Balance and nerfs

- Baseline: 800 HP players, 100 stamina, punch 20 (40 on every 3rd). A "big" hit is 80-500 and gated by stamina
  or setup time; sustained damage is capped (Guardian assert: <= 70 DPS per attack).
- Rarity sets the bidding price and matches power level:
  | Rarity | Powers | Shape |
  |---|---|---|
  | C | Teleport 60 st, Meditation, Long Dash, Bear Trap 30 st/10 dmg, Shuttle 3 st/10 dmg | utility or small reliable chip |
  | B | Laser Eyes 150/s, Web-Shooters, Combo Boxer 30 x1.3^combo, Hex Shield | strong but skill- or drain-limited |
  | A | Enraged, Mirage 80 st, Tesla 60 st, Shockwave 80+2 s stun 45 st, Human Missile 20-500 | big swing with a clear tell/counter |
  | S | Sword Sniper 400 dmg/70 st/3 s charge, The Beast 7 st/s, Deployable Unit 80/bullet | match-changing, telegraphed |
  | SS | Guardian 100 st (full bar), 2000 HP | a second fighter |
- Every strong effect has a visible counterplay built in: charge time (Ballista 3 s), a tell (circle on the ground for
  Shockwave, rising coil for Tesla), a stamina drain that ends it at 0, a cancel (Missile hover cancelled when hit),
  copies that die in one hit, overheat (Turret).
- Nerfs: every power will have `NerfPool` of exactly 3 Nerf ids (Registry `Nerfs` table: Id, Name, Description,
  OnApply). None are built yet: all powers have `NerfsPending = true` and Draft skips them. Stat nerfs are deltas in
  OnApply so they stack; behaviour nerfs are checked in the power's code via `e.nerfs.<Id>` (examples left empty on
  purpose in AbilityService: Teleport "RandomReattachment", Laser "CrossEyed"/"NearSighted"/"Overheating"; Web has
  `WebShooter.SetNerfEnabled`). User rule: "DO NOT implement the nerfs yet" unless asked.
- Numbers are the user's (Mahfuz's) call: record each change with the old value in a comment.

## 6 Models and Blender
TODO (group D).

## 7 Per-power table
TODO (filled from groups B-D).

## 8 New-power checklist
TODO (group E).
