# Findings: web-shooter polish 11

Current state only, under 8 KB. Each fact has a source and is SETTLED (verified, will not change) or
LEAD (may have changed, re-check before relying on it). Older detail: jobs/2026-12-02-web-shooter-polish-10/findings.md (F17-F23, D1-D4), polish-9, -8, -7, -6.

## Facts
- F17 SETTLED (fixed, not retested): Z release resets both arms' timers. Source: polish-8 F17.
- F21 SETTLED: WebClient code map: reach (114), aimArm (142), setArm (209), WebArmsFirstPerson (226, Camera+1, also shows WrapLayer garments), fpAim (~258), ready (331), startSwing (392), isSwingKey (524), InputBegan (535), InputEnded (555), Heartbeat (587). Source: script_read, session 443bd24b, place v206.
- F23/D4 SETTLED, RETEST PASSED: layered clothing culls arm skin in first person; the render step now shows garments (Accessory Handle with WrapLayer) while either arm is posed. User 2026-12-02 ~19:15: "yes the arm shows". Place v206. Source: polish-10.
- F24 LEAD (bug open): "z doesnt work while sprinting" (user 2026-12-02 ~19:15). Read so far, nothing sprint-specific found:
  - SprintController (StarterPlayerScripts): only scales Humanoid.WalkSpeed while LeftShift is down and moving; binds no keys, sets no attributes; sprint is free (no stamina).
  - WebClient InputBegan returns if `processed`; isSwingKey = Z or ButtonL1, no modifier check.
  - startSwing: needs not swing, ready(W.SwingCost) (canAct, W.Gap since lastCast, stamina), aim hit not a body; aimArm; task.wait(0.15); then re-checks swingHeld, canAct, reach(char, root, r.Position, W.SwingRange).
  - reach: ray from root+1 to the point must land within W.Slack-0.5 of it and be <= range.
    - Session 3589dfe8 re-read the same code (v207): still nothing sprint-specific. Extra hypothesis (e): keyboard ghosting, many keyboards drop Z while Shift+W are held (input never arrives).
  - TEMP F24 prints added in WebClient v207 (see methods: Read the F24 trace).
  Hypotheses to test in play, in order: (a) `processed` is true for Z while Shift is held (e.g. Shift-lock / ContextActionService sinks it); (b) the 0.15 s wind-up re-check fails at sprint speed (reach from the moved root, or swingHeld); (c) aim() ray differs while sprinting; (d) server refuses (WebShooter sight check from a moved position). Source: script_read, session 443bd24b.

## Decisions
- D1-D4 carried (see polish-10).
- F25 SETTLED: F24 cause found from the user's trace (place v207, 2026-12-02 ~19:35, session 2e7d601e): across ~100 Z presses InputBegan never once saw Z with LeftShift down, while X arrived with Shift down ~70 times. So Shift+Z never reaches the game (keyboard ghosting or a Studio shortcut swallowing Shift+Z); `processed` was always false. Not a code bug. Other refusals seen were normal: aim hit nil (nothing in range), reach false at 173-219 studs (out of range), held false (Z tapped and released inside the 0.15 s wind-up). TEMP F24 prints removed, compile OK, saved v208.
