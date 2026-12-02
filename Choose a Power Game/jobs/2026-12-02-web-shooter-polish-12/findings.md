# Findings: web-shooter polish 12

Current state only, under 8 KB. Each fact has a source and is SETTLED or LEAD. Older detail: jobs/2026-12-02-web-shooter-polish-11/findings.md (F17, F21, F23-F25), polish-10 (D1-D4), -9 and earlier.

## Facts
- F17 SETTLED (fixed, not retested): Z release resets both arms' timers. Source: polish-8 F17.
- F21 SETTLED: WebClient code map: startSwing (392), isSwingKey (~523, Z or ButtonL1), isCombatKey (~526, X or ButtonR1), InputBegan (~534), InputEnded (~555). Lines are after the TEMP prints were removed (v208). Source: script_read, sessions 443bd24b / 2e7d601e.
- F25 SETTLED: "Z doesn't work while sprinting" is not a code bug. In the user's trace (v207) InputBegan never saw Z with LeftShift down (~100 presses), but saw X with Shift down ~70 times; `processed` always false. Shift+Z never reaches the game (keyboard ghosting or Studio swallowing Shift+Z). Other refusals were normal: nothing in range, out of range (173-219 studs), or Z tapped and released inside the 0.15 s wind-up. Source: get_console_output, session 2e7d601e, 2026-12-02 ~19:35.
- F26 LEAD: free keys (docs/lessons.md key list): C, V, B and others are not taken. Q E F R T G Z X A D LeftShift LMB are taken.

## Decisions
- D1-D4 carried (see polish-10).
- D5 (pending user): fix F25 by adding a second swing key in isSwingKey (one line), e.g. C, rather than changing sprint or swing logic. Rejected: changing the sprint key (user habit), code changes to swing logic (the logic is fine).
