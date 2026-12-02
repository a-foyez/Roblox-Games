# Findings: web-shooter polish 13

Current state only, under 8 KB. Each fact has a source and is SETTLED or LEAD. Older detail: jobs/2026-12-02-web-shooter-polish-12/findings.md (F21 code map, F25, D5, D6), polish-11, polish-10 (D1-D4), earlier.

## Facts
- F17 SETTLED (fixed, not retested): swing-key release resets both arms' timers (WebClient endSwing ~373). Source: polish-8 F17.
- F21 SETTLED: WebClient code map: canAct 38, autoTarget 71, aim 95, reach 114, ready 331, endSwing 359, startSwing 392, zip 466, webWrap 489, isSwingKey 524 (C/ButtonL1), isCombatKey 528 (X/ButtonR1), InputBegan 536, InputEnded 556. WebShooter server: use() 126, wrap branch 188. Source: script_read, session 2a1e3506, 2026-12-02 20:00.
- F25/D5/D6 SETTLED: Shift+Z ghosting; swing key is C; Z removed (v210). Source: polish-12.
- F27 LEAD (read-only, session 2a1e3506, 2026-12-02 20:03): nothing in the X path depends on which player it is. Client X goes: InputBegan (canAct) -> held >= HoldTime 0.3 s calls zip(), released sooner calls webWrap() on InputEnded. Every gate X uses (canAct, CanFight, Gap, stamina, server Ragdoll/Gap/safe zone/stamina) is shared with C, which worked for the friend. Two silent-by-design cases explain "nothing happened (no web at all)":
  1. X HELD 0.3 s or longer: zip() only fires if a player body is under the crosshair (or auto-aim within 15% of screen height and ZipRange); aimed at a wall/floor/sky it returns with no web, no sound. Most likely, since C is a hold key and the friend may have held X the same way.
  2. Server safe zone: `safe(root.Position)` refuses every cast, but C would fail there too.
  Not code-explained: a keyboard layout where X is not KeyCode.X (e.g. AZERTY maps by layout? unverified).
  Next: ask the user how the friend pressed X (tap or hold, aimed at a player or not). If hold-at-nothing, offer: make X-hold at nothing fall back to a wrap shot (so X always shows a web), or leave as is.
- F27 update LEAD (session d31490fa, 2026-12-02 20:01): user answer: friend TAPPED X AT A PLAYER. So hold-at-nothing is ruled out. Re-read tap path: InputBegan (needs canAct at press, `processed` false) -> InputEnded webWrap() (ready: canAct, Gap, stamina >= ShotCost) -> server use() wrap branch (Ragdoll, Gap, safe(root), Combat.spend ShotCost) -> FireAllClients "shot" always draws a web, whatever is hit. Nothing per-player or per-target. Silent gates left: (a) character lacks WebPower: only AbilityRegistry line 124 sets it, when that player owns the web power card; in a team test the friend may have had another power (most likely); (b) not CanFight (not in arena / InTestArena); (c) stamina below ShotCost (e.g. drained by sprinting); (d) chat box focused (processed). (a)-(c) also block C, so: ask whether the friend's C swing worked and whether they had the web power card.
- F28 SETTLED: WebClient line 3 header comment still says "hold Z" (stale since D6). Comment only, no behaviour.

## Decisions
- D1-D6 carried (see polish-10, polish-12).
