# Power standards: how every power in "Choose a Power, GET NERFED!" is built

Rules to follow when building a new power. Learned from the live place (job jobs/2026-12-05-power-standards/).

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
  (Shockwave 15, Missile 12-30), line radius (Ballista 3).
- Box hitbox recipe (Beast, ComboBoxer): client sends a Vector3 look; server keeps only its flat part and refuses
  `flat.Magnitude` outside 0.01-2 (also kills NaN); `box = CFrame.lookAlong(root.Position, dir) * CFrame.new(0,0,-Size.Z/2)`;
  `GetPartBoundsInBox` with the owner filtered out; skip parts inside an `Accessory`; one entry per body; then a wall
  ray from the root to each body's root (all bodies filtered, `RespectCanCollide = true`): walls stop it, bodies
  don't shield each other. Reuse `ComboBoxer.victims(player, char, root, box, size, safe, origin?)`: it also skips
  mates and rewinds targets by the attacker's ping (+0.1 s, max 0.25 s, at most 32 studs/s) so runners can be hit.
- Target list: reuse `Ballista.bodies()` (players' characters, TestArena.Dummies, workspace Mirages, Guardians,
  Teslas). Skip own summons by `Owner == userId` / `MirageOwner == userId`, a `State == "Hidden"` Tesla, and players
  whose `Fighting`/`TestMode` is not true. `CombatConfig.bodyOf(part)` walks up Models to the one with a Humanoid
  (shared by client and server, with `C.solidRay` and `C.segDist`; owner 2026-12-06, C12).
- Line shots (Ballista): pierce bodies, stop at the first CanCollide surface, then everyone whose root is within
  Radius of the line is a victim; no stuck-in prop on a surface with Transparency 1. Auto-aim (Shuttle): the server
  picks the nearest living valid body in Range with a clear line; the client only clicks.
- Per-victim damage: `task.spawn(hit, body, dmg)` or `pcall(hit, ...)` with a warn: one body's error must not spare
  the rest. Shots and pulls check `Combat.blocked(from, body, 0)` (Guardian blade). Delayed damage (`task.delay`
  for flight time) re-checks: target still parented, alive, not in the safe zone.
- Use gate in every server module: the `<Name>Power` attribute is on the character; refuse if `Ragdoll`, Health <= 0,
  `WalkSpeed <= 0` (knocked out/trapped), or the owner stands in the safe zone. Spend stamina only after every
  check passes (no target = no cost). Then run `for _, fn in Combat.onAttack do fn(player) end` (enemy Guardian
  queues the attacker, Mirage copies end, Meditation stops).
- Gap pattern: `GAP_SLACK = 0.9`, refuse `now - last < Gap * GAP_SLACK`, then `last = math.max(now, last + Gap)`
  (jitter absorbed once, never a faster stream). Spam guard for refused clicks: `TRY_GAP = 0.1`. Toggles: 0.5 s.
  Use `os.clock()` for server-only timers; `workspace:GetServerTimeNow()` for anything stored in an attribute.
- Per-player state: `{ [Player]: State }` with `character` inside; a different character means a fresh state.
  Clear it in `Players.PlayerRemoving`. Per-body tables use weak keys (`__mode = "k"`).
- Status effects are character attributes holding a server-time end (`WebSlowUntil`, `WebWrapUntil`, `Beast` = claws
  ready time, `BoxCombo`/`BoxComboAt`, `Meditating`). Players' own clients enforce slows/roots; dummies (no client)
  get Humanoid values set on the server and restored only if unchanged.
- Moving a dummy: hold a `LinearVelocity` (MaxForce huge) for the travel time, then destroy it and brake
  (`*= Vector3.new(0.15, 0.5, 0.15)`); a one-off velocity is eaten by ground friction. Players: send a message and
  let their client move them.
- Transformations (Beast): save the original scale/speed/jump, `ScaleTo` once (only on a real change: each call
  writes the server's late position into the body), re-set speed/jump after it; restore only values still equal to
  what we set (a knock-out's 0 stays). Run the watch loop inside `pcall` so the form always ends (drain set to 0).
- Self-checks: pure maths may `assert` at module load (ComboBoxer combo maths); checks on CombatConfig values in a
  module AbilityService requires should `warn`, not error, or every power stops (Shuttle).
- Broadcast shape: `remote:FireAllClients("<Name>", ownerUserId, <verb or side>, ...)`; side "L"/"R" alternates per use.
- Module header comment: what it is, `(Mahfuz, <date>)`, "AbilityService hands it ... once its own gate has passed",
  exactly what the client may send, every broadcast message and attribute, and `Numbers: CombatConfig.<NAME>`.
- Stun: character attribute `Stunned` blocks punches and powers. Ragdoll: `Ragdoll` attribute / `Combat.throw`.
- Player health 800 (`C.PLAYER_HEALTH`); plain punch 20, every 3rd hit 40.
- `init` for things that act later (traps, structures, passive loops): `X.init(hitFor, inSafe)` where `hitFor(player)`
  returns that player's hit rule or nil (may not fight now). Placed things keep the hit rule from placing time and call
  `hit(body, dmg, true)` (true = a structure: still lands while its owner is knocked out). Clear them in `X.clear`.
- Placing at the feet (BearTrap, Tesla): raycast down `HipHeight + root.Size.Y/2 + 2`, bodies filtered,
  `RespectCanCollide = true` (zone boxes are not ground), refuse if no hit or `Normal.Y < 0.7`; refuse within
  `SPACING = 6` studs of another one with `FireClient(player, "<Name>", "tooClose")` before taking stamina. Face the
  root's flat look. No count limit; they last until destroyed or the round ends.
- Hidden from enemies: an armed trap is only a row in a server table (no instance), and "place" goes to the owner only
  (`FireClient`). Never broadcast what enemies must not know (Missile's dive aim).
- Structures with health (Tesla, like Guardian): a Model in its own workspace folder, attributes `Owner` (UserId),
  `Origin`, `State`, `StateAt` (server time), `Heavy`; mesh parts cloned from the ReplicatedStorage template (their
  `Rig`/`Offset` attributes); an invisible `HumanoidRootPart` hitbox and a `Head` for the health tag; a Humanoid
  (`DisplayDistanceType None`, FallingDown and Ragdoll states disabled, WalkSpeed 0); a hidden `ForceField` while it
  must not be hurt (Combat.deal refuses). Moving parts are drawn only by the client from `MoveAnims.Props.<Name>` clips;
  the server times its states with the clips' `Length`. On `Died`: state "Destroyed", destroy after 1 s. Offer
  `X.foes(attacker, isFoe)`, `X.strike(...)` and `X.push(...)` so other powers can target and hit it.
- Holds and stuns: anchor the root, save `wasAnchored`, pin its CFrame and re-pin every 0.1 s (a `shortcut:` comment:
  an exploiter could unanchor locally). Never touch a body with `PlatformStand` (knocked out) or one another hold owns
  (`Trapped`). Attributes: `Trapped = true`, `Stunned = <server end time>` plus CollectionService tag "Stunned".
  Reuse `Shockwave.stun(body, seconds)`; only players and test dummies are stunned, never summons.
- Blocking: `table.insert(Combat.blockers, function(from, victim, amount): boolean ... end)`; judge by `from` (front arc:
  Side/Up degrees). Side effects (stun, push) only when damage really landed: compare Health before and after the hit.
- Pushing a body: `Guardian.push(body, vec)` first; a player gets `FireClient(p, "Knockback", vec)`; anything else gets
  `AssemblyLinearVelocity += vec` if not anchored.
- Client-owned flights (Shockwave leap, Missile): stamina is taken at the start message; the server keeps the timeline
  (os.clock) and works out heights/times itself, never from the client. A client "land" spot is believed only within
  `Reach` of the server's view and within what the physics could cover (Config formula x elapsed + Reach); else the
  server's spot. Too-early landings wait (MIN_AIR, or half the flight time). Every phase has a `task.delay` timeout
  that ends it ("fizzle": no damage, stamina stays spent) so a lost message never hangs it. A refused start sends
  "fizzle" to the owner so their client stops flying. Drain powers pay a short `KICK` up front so a tap is never free.
- Round area hits: query a box `2R x height x 2R` with `ComboBoxer.victims`, then skip roots whose flat distance is
  more than `R + 1`.
- Loops: one `RunService.Heartbeat` per module that adds dt and acts every `POLL`/`TICK` (0.05-0.1 s); build the
  per-owner victim list once per tick. `Combat.plainNumber = true` around a hit that must never show a yellow critical.
- Testing hooks: `X.debug()` returns a server-only read-out (counts, states) for play-test checks.
- A power's own RemoteEvent (Turret, Guardian) only for a fast stream of input or server-to-client looks: made at
  module load if missing (`Remotes:FindFirstChild(name)` or `Instance.new`). Rate-limit it per player
  (`MSG_PER_SEC = 30`, count reset each second) but always let a release ("fire", false) through. Only the seat's
  occupant may send; check `hum.SeatPart` maps to that unit.
- Aim streams (Turret): finite-number check (`x == x and |x| < 1e6`); turning is paid from a bank that fills at
  TurnSpeed and holds at most 0.25 s, so more messages never turn faster. Steady fire rate with no catch-up burst:
  `nextShot = max(nextShot, now - 0.5/Rate) + 1/Rate`. Overheat: Heat += per shot, at 1 lock for Lock s.
- Gun rays: one wall ray (bodies and own model filtered, RespectCanCollide) from the gun pivot (inside the shield),
  then an Include ray over the bodies only, cut at the wall distance. Broadcast ("shot", model, muzzle, hitPos).
- Rigged deployables (Turret): template MeshParts carry `Rig` (Base/Yaw/Pitch) and `Offset` (CFrame in that rig's
  frame); server poses them at rest + the aim; clients animate from `MoveAnims.Props.<Name>`. Clip times as server-time
  attributes (`Deployed`, `Packing`) so late joiners skip clips already over; use is blocked until the Deploy clip's
  Length; on removal disable it at once, destroy after the PackAway Length. A new deploy replaces the old one.
- Model attributes clients draw from (Heat, Locked, Yaw, Pitch, State, Act + ActAt): set only on change (Heat only when
  it moves >= 0.02) to save traffic.
- ProximityPrompt use (Turret seat, key H): `HoldDuration 0`, starts disabled; the server re-checks distance
  (+2 slack), a wall ray, alive, not Stunned, may fight (`hitFor(p)`). Seats get `CanTouch = false` (no grabbing mid-fight).
- Summoned NPCs (Mirage copies, Guardian): server-made and `SetNetworkOwner(nil)`; own CollisionGroups (copies pass
  through players and each other); the server plays their animations (copies run no scripts); a
  `CreateHumanoidModelFromDescriptionAsync` avatar is built once per character, early when the `<Name>Power` attribute
  appears, and freed on CharacterRemoving. Heartbeat loop connected only while something is alive, disconnected when
  empty; each unit's tick inside `pcall`. Lifetime cap (`Last`) so nothing hides forever. `hum.Died` removes at once.
- Particles from the server are not seen: broadcast (`FireAllClients("<Name>", "poof", pos)`) and let clients emit.
- Hiding a body: save only what you changed (Transparency < 1), restore only parts still at 1.
- Guardian-style AI: decide every 0.1 s; straight MoveTo when a run is clear (chest and knee rays + ground every 4
  studs), else PathfindingService (KillZone tag gets a PathfindingModifier with cost math.huge; recompute at most every
  0.5 s, never warp); AlignOrientation caps turn speed; clients pose armour from `GuardianAnims` by `Act`/`ActAt`.
- Summon placement (Guardian): refuse if seated, knocked out, Beast or Ragdoll; spot = root + flat look x Distance;
  not in the safe zone; ground ray finds Normal.Y >= 0.7; no wall ray from the root to the spot; head room ray up the
  model's height; nobody (`Ballista.bodies()` Include box) where it lands. Spend stamina last; a recast clears the old one.
- Building an NPC body in code: invisible Parts in its own CollisionGroup welded (WeldConstraint) to the root; one heavy
  Hull (`CustomPhysicalProperties` density 20, so players can't shove it) and Massless rest; Humanoid R15 with
  HipHeight, `RequiresNeck = false`, `BreakJointsOnDeath = false`, `AutoRotate = false`, jump copied from the owner;
  disable FallingDown/Ragdoll (a Humanoid made while anchored starts FallingDown). Anchored + hidden ForceField during the
  Summon clip, then unanchor and `SetNetworkOwner(nil)`. Attribute `Heavy` = half pushes, never ragdolled.
- An NPC's own swing: hits run at clip times (`task.delay(t, strike)` per entry in `Attack.Hits`), each checking reach
  (+1), height (6), front arc (`Arc` degrees) and the safe zone; wrap with `Combat.from, Combat.proxy = pos, true`
  (proxy: not counted as the owner's own attack/rage). Attack tables in CombatConfig: Reach, Arc, Damage, Lock, Hits,
  Push, Lift.
- Aggro: an NPC keeps a queue of enemies, fed by `Combat.onAttack` (attacks near the owner) and `Combat.onDealt`
  (hits on the owner); dropped when gone or outside `Exit` for `ExitTime`. It dies with its owner (`standing()`
  false) or when it leaves workspace. On death: state "Dead", stop colliding, anchor, destroy after DeathTime.
- Blocking with a prop (Guardian blade): ray-vs-rectangle test in the NPC's frame; a big hit (>= BigHit) staggers it;
  throws (amount nil) always pass; impact looks rate-limited (IMPACT_GAP), broadcast ("block", at, big).

- Powers live only while Equipped (Backfire shield) check `Equipped == "<Id>"` themselves; a hotbar swap keeps state,
  `X.clear` (Unequip) drops it.

## 4 VFX and audio
> Owner, 2026-12-06: for new powers, hit feel (shake, hit-stop, flash), textures, layer count and Highlight use follow
> docs/design-philosophy.md "Settled clashes", not the numbers below. This section describes existing powers.

From the FX modules LaserFx, TeleportFx, WebFx, MoveFx (sounds, shake, rules) and the clients' sound helpers
(TeslaClient read as the sample), plus greps for input and animation across all clients.

- Where: a `ReplicatedStorage.<Name>Fx` ModuleScript (`--!strict`) with a short API (`Start/Update/Stop`,
  `Play(char, from, to, move?)`, `muzzle/line/splat`), called from the power's client on server broadcasts. It runs
  on every client for every character; only the owner passes the extra bit (`move` callback, camera effects).
- Everything is local-only and built at runtime: `Instance.new` Parts/Attachments/Beams/ParticleEmitters/Lights,
  nothing required in the rig. FX parts: `Anchored, CanCollide, CanQuery, CanTouch = true, false, false, false`
  (plus `CastShadow = false`), Transparency 1 when only a holder. Put them in `workspace` or a local folder
  (`workspace.WebFxLocal`), never in the character: first person hides the character's parts and what they hold.
- Cleanup twice: one-shots go to `Debris:AddItem(x, life)`; long effects keep a state table per character
  (`{ [Model]: State }` with a `parts` list) and a `Stop` that disconnects and destroys, also hooked to
  `char.Destroying`. A `line()` returns its own cleanup function and is also on Debris as a safety cap.
- Optional art with fallback: look for `ReplicatedStorage.<Name>Assets.<Item>` (MeshPart, ParticleEmitter,
  Animation); if missing, build the same look from Parts. Art made in Blender is a flat MeshPart (face normal +Y;
  WebFx `FX_Ring`, `FX_Splat`) cloned, coloured and tweened in size.
- Textures: Roblox's built-in `rbxasset://textures/particles/fire_main.dds`, `fire_sparks_main.dds`, `smoke_main.dds`
  (always load, no upload) first; uploaded images (`rbxassetid://`) only for special shapes (web streak, starburst).
- Colours: one signature colour per power as a module constant (Laser HOT 255,60,30 + CORE 255,235,200; Teleport
  150,110,255; Web cyan 00E5FF + white). Glow = `LightEmission 1, LightInfluence 0`; a white-hot core inside a wider
  faint coloured layer (two Beams per line: 0.2 core / 0.7 glow; web 0.1 / 0.05). Neon parts for cores and rings,
  Glass for the refracting Teleport shell.
- Motion: `TweenService` with Quad Out by default; Back In/Out for snappy pops (fold, splat); Linear to glide a
  server-fed point between ticks (tween time = server tick, 0.1 s). Short times: 0.12-0.45 s per beat.
- Layers for an impact: core flash + flames/sparks + smoke + a PointLight (Range 8-12, Brightness 4-6, tween to 0)
  + an expanding ring that fades (`Size` up and `Transparency = 1` in one tween). Bursts use `Rate = 0` and `:Emit(n)`.
- Character effects: tween `LocalTransparencyModifier` on BaseParts/Decals to fade a body; a `Highlight` in the
  signature colour faded over the beat; tilt the head by tweening the Neck Motor6D `C0` (R15 Head / R6 Torso) and
  restore the saved C0.
- Owner-only extras: camera FieldOfView kick (+15 then Back Out back), first-person fixes (Laser moves its eye
  holder to `cam.CFrame * (0, 0.9, 0.2)` and thins the beams when the camera is within 1 stud of the head),
  animations (played only by the owner: animations on your own character replicate).
- Match server timings with a comment (`CHARGE = 0.45 -- same as AbilityService LASER_CHARGE`).
- Audio lives in the client, never the server: each `<Name>Client` has a `SOUND = { name = { id, volume } }` table
  at the top (MoveFx adds `speed`) and a `sound(name, parent, looped?)` / `soundAt` helper: `Instance.new("Sound")`,
  pitch jitter `PlaybackSpeed = 0.95-1.05` (MoveFx 0.94-1.06 x speed: "never the same pitch twice"),
  `RollOffMaxDistance` 150-200 (MoveFx InverseTapered, min 12), destroy on `Ended` plus a 5 s safety
  (or parent to an Attachment on `Debris` 3 s). Loops (`hum`) use `Looped` and are destroyed with the prop.
- Sound ids: Roblox's own ProSoundEffects library (`rbxassetid://91xxxxxxxx`) or ids the place already plays,
  so they load for everyone. Keep volumes low (0.2-0.4 for moves, up to 0.7-0.8 for big impacts); reuse one id
  at a lower speed for a heavier variant (Uppercut = hit sound at speed 0.55). One sound per move.
  The user picks sounds by ear: comment where an id came from, the date, and why an earlier one was replaced.
- Distance cull: MoveFx shows and plays nothing past `FAR = 150` studs from the camera; TeslaClient poses
  props only within 250.
- Camera shake: `hum.CameraOffset` jitter shrinking to 0 over the time (0.2 studs, 0.12-0.14 s), local
  character only, skipped when the player's `NoShake` attribute (Settings) is true; shake around and restore
  any offset another script set. FOV kicks also save the lens another script set and tween back to it
  (MoveFx dash +3 deg, 0.07 s out, 0.3 s back; Teleport +15; Web eases FOV toward a goal each frame).
- Basic moves stay quiet (MoveFx rules): at most 2 layers and 1 sound per move, nothing wider than ~1.5 studs,
  pale dust `239,232,216` half see-through with no glow, one warm accent `244,184,96` only on a landed hit, gone
  within 0.25 s. Powers may be louder and brighter, but in their own signature colour.
- Reuse emitters: make one ParticleEmitter per layer once, move its Attachment to each use and `:Emit(n)`
  (MoveFx `layer()`); flipbook smoke `rbxassetid://12131540394` (ToonSmoke 8x8, OneShot) is shared by MoveFx and Tesla.
- Neon line helpers: a beam or bolt is a thin Neon core Part plus a 2.5x wider glow Part at Transparency 0.6
  (Tesla `jagged()` builds lightning from such segments with sideways jitter); `task.delay(life, p.Destroy, p)`.
- Other players' moves arrive by the server relay (`Remotes.MoveFx`, MoveFxRelay) and go through `MoveFx.remote(char, kind)`.
- Input: keys go through one `UserInputService.InputBegan` handler per client that returns on `gameProcessed`.
  The left click is taken only while the power is equipped: on `CharacterAdded` and on the character's `Equipped`
  attribute change, `ContextActionService:BindActionAtPriority("<Name><Verb>", fn, false, 3000,
  Enum.UserInputType.MouseButton1)` returning `Sink` (so MeleeController's punch does not fire), else `UnbindAction`
  (ShuttleClient 485-507; same in Ballista, Beast, Turret, ComboBoxer, Shield, Shockwave, Missile). Blocking keys while
  airborne or stunned uses the same call on Space/Q (MissileAir, ShockwaveStunned).
- Body animation: no Animation assets for powers. Clips are baked in Blender (`build_moves.py bake()` +
  `pack_moves.js`, not in this repo) into `ReplicatedStorage.MoveAnims` (BUILT FILE, never edit by hand: 60 fps,
  per-joint quaternion x,y,z, optional RootPos, `Loop`). Clients play them with `MoveFx.clip(char, name)`,
  `MoveFx.loop(char, name|nil, speed?)` and `MoveFx.letGo(char, name)`; names are `<Power><Action>` (WolfClawL,
  ShieldThrust, MissileHover). MoveFx self-check: every clip starts and ends at rest (or its power's stance), loops end
  where they start, every clip has a PRIORITY. Prop clips (Turret Deploy/Fire/Overheat/PackAway, Tesla) are in
  `MoveAnims.Props.<Power>` and posed locally from the model's `State`/`StateAt` attributes (server time).
  `LoadAnimation` is used only by Animate, MeleeController, TeleportFx, TestDummies and Mirage's clone NPCs.
- Highlights: none made with `Instance.new("Highlight")` in power code except as described above for character fades.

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
> Owner, 2026-12-06: new models use flat shading and bevelled, slightly blocky shapes (docs/design-philosophy.md
> "Settled clashes" 5); the rest of this section still applies.

Source: execute_luau inspection of all 14 ReplicatedStorage power models, 2026-12-05; build method from
jobs/2026-12-01-web-shooter (HANDOFF Goal, WebShooter.fbx header). The .blend itself was not opened (Blender closed):
modifier stacks and modelling steps are unknown.

Blender build method (as far as the files show):
- Blender 5.x, binary FBX via the stock exporter ("Blender (stable FBX IO)"), one `.blend` + `.fbx` per power, plus
  renders (`render_v1.png`, `top.png`, `bottom.png`) for a look check before import. Keep them in the job's `assets/`.
- **One object per material zone**, each with one material named by its colour/role (web-shooter: objects
  `WS_Cuff/Plates/Metal/Core`, materials `WS_Charcoal/Crimson/Silver/CyanCore`); in Studio each object becomes one
  MeshPart, renamed `<Group>_<Zone>_<HEX>`.
- Every object UV-unwrapped (`UVMap`) with smoothing exported, transforms applied; ~2,000 tris for a wearable
  (web-shooter 2,104 tris, 4 objects).
- "Quality-First Directive" (the prompt the user drove it with): custom meshes, never stacked primitives; PBR-ready
  material zones; Neon/SurfaceAppearance only for accents; render-check in Blender, then in Studio on an R15 rig.
- Studio import: upload the FBX (asset id recorded in the job), keep it anchored in ReplicatedStorage (rules below).

What every existing model has in common:
- **All custom MeshParts from Blender, no Roblox primitives.** The only Parts are the old primitive web-shooter
  (`WebAssets` nested Models) that the FBX version replaced. No SurfaceAppearance, no TextureID, no UV textures:
  the look comes from **many material zones, each its own MeshPart with one flat colour**.
- **Name = `<Group>_<Zone>_<HEX>`**, the hex being the part's colour (e.g. `Pitch_Barrel_2A2F36`,
  `Head_Visor_ff1f1f`). Group is what the piece moves or attaches with:
  - body/wearable models use the **R15 limb name** (`LeftUpperArm_Pauldron_2b2f36`, `UpperTorso_Mane_54453d`) so code
    welds each piece to that limb (Werewolf 54 parts, Guardian 72);
  - machines use the **moving group** (`Base_`, `Yaw_`, `Pitch_` turret; `Base_`, `DoorL_`, `DoorR_`, `Lift_`,
    `Ring1-3_` Tesla; `Base_`, `JawL_`, `JawR_` bear trap; `Left_`/`Right_` gloves; `Racket_`/`Shuttle_`);
  - repeated rows get an index (`Cell_R01`..`R13` HexBarrier); FX kits have no group (`ShockRing_FFFFFF`).
- **Zone count is the detail budget**: 10-25 zones for a prop (Turret 24, Tesla 33, Gloves 20, Trap 10, Racket 12),
  50-75 for a full-body transform/NPC (Werewolf 54, Guardian 72), 2-9 for an FX kit. Typical zones: main body, a
  darker under/back layer, trim/edges, rivets/bolts, a glow seam, small detail (laces, eyelets, teeth, cushions).
- **Materials**: SmoothPlastic (most models) or Plastic for the body; **Neon only for glow zones** (eyes, claws,
  visor, coil band, seams, cores, FX); Metal only on the web-shooter; Glass (t 0.5) for the turret window. Some
  models store glow zones as Plastic (HexBarrier, HumanMissile, Gloves `Glow_Ring`) on purpose: the client switches
  them to Neon at run time (ShieldClient 185 by hex `FF4FD8`, MissileClient 155 `GLOW[name]`, ComboBoxerClient 222
  only while the combo is `hot`). Store glow as Neon unless the glow must turn on and off; BallistaClient 63-67 dims
  Neon by darkening its colour.
- **Palette**: 3-5 shades of one dark base (e.g. Guardian 16171b/1e2126/2b2f36/3a3f48/555c67) + one saturated
  accent used sparingly for glow (Guardian red ff1f1f, Tesla cyan 3FF0FF, Werewolf amber ffb81f, HexBarrier pink
  FF4FD8, Turret orange FF7A1A). Each power owns one accent colour, matched by its VFX.
- **Scale vs R15** (avatar ~5.5 studs tall): wearables fit the limb (gloves 1.7x2.3x1.9, racket 2.1x3.1, shooter
  cuff 1.6); transformations/NPCs ~7.5-7.8 tall (Werewolf, Guardian); deployables ~1.3-1.8x the avatar (Turret
  5.6x7.1x9.3, Tesla 9.7 tall extended); traps flat (BearTrap 8.7x0.7x3.3); shields torso-sized (HexBarrier 2.9x4.1).
- **Storage state**: every part Anchored, no PrimaryPart, no welds/attachments/emitters/lights stored: code
  clones, welds or animates the groups and adds effects at run time (sections 3-4). Collision is on only for big
  solid zones (turret shield/barrel/frame), off for small detail.
- **FX kits are models too**: EnragedShockwave, ManaBallista (it also holds the greatsword/limb pieces), PhantomFist,
  HumanMissile, Meditation, WebAssets `FX_*` hold mesh pieces (rings, shards, stars, ribbons, dust, flame shells)
  that the client clones, scales and tweens instead of using only particles. White Neon core + coloured Neon edge
  pairs (`ShockRing` + `ShockRingEdge`, `HitStar` + `HitStarEdge`) are the standard hit/ring look.

## 7 Per-power table
| Power (rarity) | Client sends | Server does | Numbers (CombatConfig) |
|---|---|---|---|
| Meditation (C, passive) | nothing | still for Delay s (server drift check, not MoveDirection) -> `Meditating`, heals Heal/s; any action ends it; hits don't | MEDITATION |
| Shuttle (C) | "smash" | auto-targets nearest valid body in Range, homing; damage after Contact + flight | SHUTTLE: Damage 10, Cost 3, Gap |
| Mana Ballista (S) | target Model | 70 st, 3 s charge above the head (Guardian threat), piercing line radius 3, 400 dmg; "charge"/"shot"/"cancel" | BALLISTA |
| Combo Boxer (B) | Vector3 look | box 10x8x12, 30 x 1.3^combo, combo +1 if hit within Window of last hit; no stamina, Gap only | COMBO_BOXER |
| Web-Shooters (B) | `{kind, point, side}` swing/zip/wrap/release | swing anchors to a surface; zip pulls a body (PullDamage, slow, yank); WrapHits shots in WrapWindow = cocoon | WEB |
| The Beast (S) | "toggle", Vector3 claw | grows (ScaleTo), half damage taken, drain 7 st/s, Min stamina to start, claws after Time, box 10x12x16 | BEAST |

| Bear Trap (C) | nothing ("V") | trap at feet, Cost 30, seen by owner only; enemy/dummy on it: Damage 10 + held Hold s; lasts till round end | BEAR_TRAP |
| Backfire / Hex Shield (B; id Shield) | "discharge" | while equipped blocks the front arc and stores the damage (Cap); discharge = Rolling Wall box Zone dealing the whole store for Cost; sprinting > ChargeSpeed bashes (Bash, push, Rebash) | SHIELD |
| Shockwave (A) | "leap", `{kind="land", at}` | Cost 45 at leap; landing hits Radius 15 for Damage 80 and stuns 2 s whoever took damage | SHOCKWAVE + `C.shockwaveLeap(g)` |
| Human Missile (A) | "launch", "stop", `{kind="dive"/"land", at}` | rise drains stamina (MaxHold); height h sets damage 20-500, radius and tier; hit while hovering cancels | MISSILE + `C.missileDamage/Radius/Reach/Tier(h)` |
| Tesla (A) | nothing ("Z") | Cost 60; hidden coil (ForceField) rises when an enemy is in Range with a clear line, zaps the nearest Rate/s, sinks after SinkAfter; has Health | TESLA |

| Deployable Unit (S; id Turret) | "Y" deploy; then Remotes.Turret ("aim", yaw, pitch), ("fire", bool) | Cost; turret Distance ahead on flat ground; anyone sits (H); Damage per bullet at Rate, never critical; Heat/Lock overheat; front-arc shield (ShieldSide/Up) for the gunner | TURRET |
| Mirage (A) | "cast", then Vector3 where the body is | Cost 80; owner hidden Blink s, then Copies 1-HP avatar copies run/dash/jump at random for Last s; any attack ends them | MIRAGE + MovementConfig |
| Guardian (SS) | "U" summon only | Cost 100; 7-stud knight NPC (2000 HP) escorts, blocks threats with its blade, attacks queued enemies (Slash/Sweep/Shove) | GUARDIAN: Cost 100, Health 2000, Slash (one foe, < 2 near), Sweep (planted, many), Shove (foe at the owner, pushed away), BigHit stagger |

| Teleportation (C; id Teleport, no module) | camera-centre aim Vector3 (client pre-checks 250) | in `AbilityService.Actions`: aim finite and within TELEPORT_RANGE 250 (+5); server re-casts from the root past the aim; wall/barrier face or Normal.Y < 0.5 = step back WALL_STEP 3 then drop to ground; never on a barrier or in a safe zone; spend Cost; FireAllClients("Teleport", who, from, destCFrame) and the owner's client moves itself (client owns physics); `applyNerfs` stub | TELEPORT: Cost 60 |
| Laser Eyes (B; id LaserEyes, no module, Hold) | "start", aim Vector3 ~10/s (camera centre, 160), "stop" | `e.beam`; `Combat.drainBy` Drain/s; Heartbeat loop: after LASER_CHARGE 0.45 s, every LASER_TICK 0.1 s ray from head*EYE_OFFSET, range 120, LASER_HIT 15 (150/s); `Combat.threat` so a Guardian blocks; `Combat.from` = eyes; FireAllClients("Laser", who, endPos, hitSurface) feeds LaserFx; ends at 0 stamina; `laserNerf` stub (CrossEyed, NearSighted, Overheating) | LASER: Drain 1; tick numbers are locals in AbilityService (exception to "all numbers in CombatConfig") |

## 8 New-power checklist
Tick every line before calling a power done. Section numbers point at the rule.

Registry and numbers (1, 3, 5)
- [ ] `AbilityRegistry.Powers.<Id>`: Id = key, Name, plain Description with input + cost + key numbers, Rarity
      C-SS matched to the table in 5, `Cooldown = 0`, an unused `Key` (none if passive), `NerfsPending = true`,
      `OnApply` stamping `<Name>Power` only; comment line + `(Mahfuz, <date>)`.
- [ ] `CombatConfig.<NAME>`: every number, units in comments, shared formulas as functions, asserts at the bottom
      (Cost <= STAMINA_MAX, DPS caps).
- [ ] Power level fits its rarity and has visible counterplay (charge, tell, drain, cancel, overheat).

Server module (2, 3)
- [ ] `ServerScriptService.<Name>`, `--!strict`, header comment (what, date, what the client may send, broadcasts,
      attributes, `Numbers: CombatConfig.<NAME>`).
- [ ] Every msg validated: typeof, NaN, distance from the root, client positions only within Reach/Slack; server
      recasts rays.
- [ ] Use gate: `<Name>Power`, not Ragdoll, alive, WalkSpeed > 0, not in safe zone; Gap pattern; stamina spent last
      (`Combat.spend` / `drainBy` + KICK); `Combat.onAttack` run.
- [ ] Damage only through the passed `hit`; `Combat.from` / `Combat.threat` for ranged; mates and safe zone skipped;
      per-victim `task.spawn`/`pcall`; delayed hits re-check the target.
- [ ] Per-player state cleared on PlayerRemoving; `X.clear(player)` for anything outliving the character; every phase
      has a timeout; `X.debug()` read-out.
- [ ] AbilityService: one `require`, one `Actions.<Id>` entry, `init` if it acts later, `clear` in Unequip.
- [ ] Own RemoteEvent only for fast streams, rate-limited (releases always pass).

Client (2, 4)
- [ ] `StarterPlayerScripts.<Name>Client`: acts only while `Equipped == <Id>`; LMB bound at priority 3000 returning
      Sink, unbound otherwise; keys via one InputBegan that skips gameProcessed.
- [ ] Never decides outcomes; applies server-approved movement to its own character only.
- [ ] `PowerBar.COST` entry.

VFX and audio (4)
- [ ] `<Name>Fx` module or client-side effects, local-only runtime parts, non-colliding, out of the character,
      double cleanup (Debris + state Stop on `char.Destroying`).
- [ ] One signature colour matching the model's accent; white core + coloured glow; Quad Out tweens 0.12-0.45 s;
      impact layers; bursts with `Rate = 0` + `:Emit`.
- [ ] `SOUND` table + `sound()` helper, pitch jitter, low volumes, ids commented with source/date; FAR cull;
      shake honours `NoShake`; FOV restores the lens another script set.
- [ ] Body clips baked into `MoveAnims` as `<Power><Action>` (never hand-edit), start/end at rest.

Model (6)
- [ ] Custom Blender MeshParts only, one flat colour per zone, named `<Group>_<Zone>_<HEX>` (R15 limb or moving group).
- [ ] Zone budget (10-25 prop, 50-75 body/NPC, 2-9 FX), dark-base palette + one accent, Neon only for glow (Plastic
      if the client toggles it), scale checked beside an R15 rig.
- [ ] Stored in ReplicatedStorage anchored, no PrimaryPart/welds/effects; code welds and animates at run time.

Nerfs and tests (5, 3)
- [ ] No nerfs built unless asked; `NerfsPending = true`.
- [ ] Self-checks pass at load (asserts for pure maths, warns for Config checks in AbilityService-required modules);
      play-tested in TestMode against dummies.
