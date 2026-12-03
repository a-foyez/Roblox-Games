# Findings: web-shooter polish 14

Current state only, under 8 KB. Each fact has a source and is SETTLED or LEAD. Older detail: jobs/2026-12-02-web-shooter-polish-13/findings.md (F27 gate lists), polish-12 (F25, D5, D6), polish-10 (D1-D4).

## Facts
- F17 SETTLED (fixed, not retested): swing-key release resets both arms' timers (WebClient endSwing). Source: polish-8 F17.
- F21 SETTLED: WebClient code map (v212, lines shifted ~+22 after ready()): canAct 38, autoTarget 71, aim 95, ready 331, whyNot ~336 (temp), endSwing ~381, webWrap ~511, isSwingKey ~547, isCombatKey ~551, InputBegan ~559, InputEnded ~582. WebShooter server: use() 126, wrap branch ~191. AbilityService dispatch: Actions.WebShooter 192. Source: script_read, session 94c94ef7, 2026-12-02 20:06.
- F25/D5/D6 SETTLED: Shift+Z ghosting; swing key is C; Z removed (v210). Source: polish-12.
- F27 LEAD: friend tapped X at a player in a team test and nothing happened (no web). User confirmed 2026-12-02 ~20:05 the friend OWNED the web power card. Code has no per-player branch; no other script binds X (script_grep KeyCode.X: only WebClient; BindAction: only BallistaLock, BeastClaw). Not yet known: whether the friend's C worked, whether they were in the arena. Remaining causes: CanFight false, stamina, chat focus, key not arriving (layout), server owner/safe-zone gate. Next: read the [WebX] trace (methods.md). Source: session 94c94ef7.
- F28 SETTLED (fixed v212): WebClient header comment now says "hold C".
- F29 SETTLED: temporary trace in v212 (saved): WebClient `whyNot(cost)` + 3 `[WebX]` warns (press, tap release, sent); WebShooter 3 `[WebX]` warns (got wrap + ragdoll/safe, refused, accepted). Both compile (loadstring). Must be removed after the retest. Source: multi_edit + execute_luau, session 94c94ef7, 2026-12-02 20:06. Re-checked 2026-12-02 20:10 (script_grep "WebX": all 6 warns + whyNot present; Studio in Edit), session 8286236f. Re-checked 2026-12-03 20:05: still present (WebClient 617/651/678, WebShooter 147/194/197); edgeAim at WebClient 130, called at 477, session ad533145.

## Decisions
- D1-D6 carried (see polish-10, polish-12).
- D7: trace instead of guessing a fix, because every X gate is shared with C and nothing per-player exists in code; options rejected: blind rewrite of the tap path (no evidence), asking more questions only (user may not know the friend's state).
- F30 SETTLED (built, not playtested): C swing edge aim. User 2026-12-03 ~20:00: "for the web shooters, can you make it target the closest edge the player is looking at if theyre looking into space". WebClient `edgeAim` (after `reach`): when the centre ray hits nothing (or is out of reach), rings of rays out to 30 deg (3 deg steps, 6*i spokes), first ring with a hit that passes bodyOf + reach, refined by 5 angle halvings. startSwing uses it; X wrap/zip unchanged (D8). Edit check: aim 10 deg above a roof hit its front edge (tilt 7.2 deg, expected ~7.1). Saved v231. Source: session 2515061f.
- D8: edge aim only on C swing: X wrap is an attack (snapping it to a wall in the sky is pointless) and X hold only pulls bodies. Rejected: applying to all three.
