# Notes 6: reference/moves code patterns

Run 1: Combat, CombatConfig, MoveFx. Run 2: Task A done (MoveAnims, Ragdoll, TestDummies, Inferno(+Client),
Lucille(+Client); clients skimmed by header + grep). Task B done (notes-6b-compare.md).
Only items NOT already in docs/power-standards.md sections 1-4, or that differ from it.

## Patterns found

### Combat.luau
- Combat.deal returns `(lethal, "blocked"?)`: callers skip knockback when the second value is "blocked" (Combat.deal).
- `Combat.numberFor = model` set around a fast tick's hit: the attacker's client adds to one counting-up damage
  number per body instead of popping a number every tick (Set Ablaze; Combat.deal passes it in the "Number" message).
  Not in power-standards (it lists only `plainNumber`).
- `Combat.launch(from, victim, owner, velocity)`: shared ragdoll throw for any power (Enraged throw, Lucille home run):
  skips anchored / ForceField / blocked; `Heavy` (Guardian) gets half velocity, never limp; `Ragdoll.timed(victim,
  max(2*vy/g, 0.3))`; a player's own client applies it via `FireClient(owner, "Throw", velocity, victim)` (victim sent
  so a respawned client ignores it); NPCs get `Ragdoll.throw` on the server. Not in power-standards (it names only
  `Combat.throw`).
- Hook-list design (Combat.onAttack / blockers / onDealt / threats) avoids circular requires: "power scripts require
  this module, so this can't require them back" (Combat.luau header of hooks). Already partly in standards; the reason is new.
- Damage floor: `deal(..., floor)` sets Health = floor on a lethal hit instead of TakeDamage (matches use 1); ForceField
  checked before, because the floor branch bypasses TakeDamage's ForceField rule (Combat.deal).
- Stamina as 3 attributes (Base, At, Drain) + a pure curve `C.staminaAt` both sides evaluate: zero per-tick traffic
  (CombatConfig.staminaAt / Combat.setStamina). Drains are a per-source table summed into one attribute (Combat.drainBy
  no-ops if the rate is unchanged). Standards mention the attributes; the per-source sum and no-op guard are new.
- `COOLDOWN_SLACK = 0.9` on punches (Combat.swing) = same idea as power GAP_SLACK.

### CombatConfig.luau
- Shared geometry helpers live here, not in a power module: `C.bodyOf(inst)` (walk up Models to one with a Humanoid),
  `C.solidRay(origin, dir, params)` (ray that passes through every body, adding each to the filter, max 8: shortcut
  comment), `C.segDist(a, b, p)` (point-to-segment), `C.punchBox(root, aim, size)` (bad aim falls back to facing).
  DIFFERS: power-standards s3 says `bodyOf` is reached through `Ballista.bodies()`; the reference has it in CombatConfig
  so client and server share it.
- Whole-flight planning in a pure function: `C.barrelPath(from, dir, cast)` takes the raycast as a parameter, so the
  server plans once at release and broadcasts one message; every client redraws the identical path; the self-check runs
  it against fake worlds (flat, wall, ledge, void) at module load. Strong testability pattern (CombatConfig.barrelPath).
- Inferno beam = 9 slices (centre + 8 at Ring), each clipped by its own ray, so a wall covering part of the beam stops
  only that part; `infernoSlice` / `infernoPush` / `infernoRadius` (half-sphere cap at the fist) are pure and
  self-checked (CombatConfig.infernoRays etc.). New hitbox type: segmented cylinder with per-slice lengths.
- Ring damage table `Rings = {{outer, perTick}, ...}` + `C.ablazeTick(dist)` (Set Ablaze).
- Number blocks document design history inline: `-- Mahfuz, 6 Dec 2026 (was 100)`, design-doc path in the header,
  and the self-check asserts encode design intent in words ("lucille: a 30 deg hit lands 1.5x Enraged's",
  "inferno: 720 over 4 s, one bar"). Matches standards s3; the "intent sentence as assert message" is a useful style.
- `Margin` fields (BattleDance, Inferno): studs past the hit radius that still count because "the server sees a running
  body a little late" / "a root sits ~1 stud inside a body". Generalises ComboBoxer's ping rewind cheaply.
- CombatConfig self-check uses `assert` (errors) at load, including `Instance.new("Part")` for punchBox. Standards s3
  allow assert for pure maths; fine, but a bad tweak stops every script that requires CombatConfig (client too).

### MoveFx.luau
- Clip player: decodes MoveAnims quaternion frames once at load (w from x,y,z), per-joint priority blending over the
  Animator's pose (`written`/`base` weak tables detect whether the Animator rewrote the joint), BLEND_IN 0.05 /
  BLEND_OUT 0.08, loops cross-fade over LOOP_FADE 0.15. One PreSimulation connection for all rigs; rigs dropped when the
  char leaves workspace; rig rebuilt when joints are no longer descendants (appearance load / Beast swap).
- Held clips: `HOLD[name]` = seconds where the clip pauses until `letGo`; `HOLD_MAX 3.3` and per-clip `HOLD_LONG`
  (Inferno 4.5) are safety let-gos so a lost release never freezes a pose. Not in standards beyond "letGo".
- Hit-stop: `MoveFx.star` sets `rig.freeze = os.clock()`; clips stand still FREEZE 0.06 s, then every play's start
  shifts by FREEZE (MoveFx.star / PreSimulation loop). Lucille uses C.LUCILLE.Freeze 0.08 server-side.
- Form swap: while the `Beast` attribute is set, `play(name)` picks `Wolf<name>` if it exists (MoveFx.play).
- Self-check asserts every non-loop clip has a PRIORITY, starts/ends at rest or its power's stance (AXE table maps
  clip -> {start pose, end pose}), loops close, flips turn exactly 360 deg.
- `MoveFx.face(char, dir, time)`: turns AutoRotate off, snaps root to the flat aim, gives it back after `time` unless
  something else (wall slide, leap) owns facing; 3 s hard cap (MoveFx.face + Heartbeat).
- Enraged FX is Blender meshes from `ReplicatedStorage.EnragedShockwave` (ShockRing, WindBlade, SpiralRibbon,
  CrackFan/Glow, HitStar) cloned and tweened; size driven by the real hit box (`Config.rageBox`), so "what is seen is
  what is hit". Effect pieces never hold: move at one speed, solid until SOLID 0.17 s, gone by WAVE 0.5 s.
- `MoveFx.shake` exported for powers (Lucille). Hit direction guessed from `lastPunch` table within 0.5 s / 12 studs,
  so no extra network data for the punch-hit look.


### MoveAnims (header + PunchR)
- BUILT FILE (build_moves.py bake + pack_moves.js), never hand-edit. 60 fps; clip = Length, Loop?, Joints it owns
  (others keep playing), Frames = quat x,y,z (w derived), RootPos?. `Props` (l.2386): Pivots, Pieces, Drives, Add
  (layered), Slam, HideY. Clips are module data, not uploaded Animation assets.

### Ragdoll
- Limp = AnimationConstraints off (not Root/Neck) + PlatformStand; rigs carry BallSockets (`shortcut:` Motor6D rigs
  tumble stiff). Limp parts get high-friction GRIP (slid 100+ studs otherwise), originals in a weak table.
  `timed(char, min)`: limp >= min and until speed < 6, +1 s, cap 8 s; per-body turn counter, newest throw wins.

### TestDummies
- `Kind` attribute (Still/Immovable/Moving/Tank/Evader); move only as a player can (Movement/CombatConfig numbers).
  Respawn on Died OR Destroying (guarded once); one 0.1 s pcall'd loop, idle while nobody has `InTestArena`.

### Inferno (+Client)
- Delayed cast on server time: "windup" carries `fireAt`; clients sync wind-up/freeze from GetServerTimeNow, no
  extra messages. Slice lengths computed once at fire and broadcast.
- Tick catch-up capped (MAX_OWED 3) then skipped. Held victims: short stun renewed each tick (HOLD 0.3) so it lapses
  alone; `Shockwave.release(body, ends)` keeps someone else's longer stun. Re-check `casts[player] == c` after every
  hit (a hit can end the round; review M2). Fist pulled back from a wall the owner presses on (review H1).
- `InfernoCasting` (end time) blocks swaps (AbilityService) and punches (Combat.swing); client sets it locally too.
  Client holds itself with LinearVelocity Plane 0 (not WalkSpeed), sinks Space/Q at priority 3000.
- Client draws only within FAR 400 of the camera; missing FX pack = nothing drawn, power still works.

### Lucille (+Client)
- Client sends only "swing"; server picks target (Shuttle.target). Window = (length+AIR_SLACK)/Speed + Grace +
  min(2*ping, 0.35). Client flight policed each Heartbeat (sideways, vertical, teleport); box swept from last root.
- Hit-freeze, then `Combat.launch` in task.delay with re-checks. A refused click answers "stop"; client caps its wait
  (WAIT_MAX 1). Copied from Kickstar rather than shared so the play-tested one stays untouched (D8).

## Comparison with the live place (Task B)
Comparison: see notes-6b-compare.md (7 differ, place newer in all; 47 match).

## CLASH list
- bodyOf location: CombatConfig.bodyOf in reference AND live place vs Ballista in power-standards s3 (confirmed clash).
- None found in Task A files against standards s1-s3.
