# Findings: web-shooter polish 12

Current state only, under 8 KB. Each fact has a source and is SETTLED or LEAD. Older detail: jobs/2026-12-02-web-shooter-polish-11/findings.md (F17, F21, F23-F25), polish-10 (D1-D4), -9 and earlier.

## Facts
- F17 SETTLED (fixed, not retested): Z release resets both arms' timers. Source: polish-8 F17.
- F21 SETTLED: WebClient code map: startSwing (392), isSwingKey (~524, C or ButtonL1 since v210), isCombatKey (~526, X or ButtonR1), InputBegan (~534), InputEnded (~555). Lines are after the TEMP prints were removed (v208). Source: script_read, sessions 443bd24b / 2e7d601e.
- F25 SETTLED: "Z doesn't work while sprinting" is not a code bug. In the user's trace (v207) InputBegan never saw Z with LeftShift down (~100 presses), but saw X with Shift down ~70 times; `processed` always false. Shift+Z never reaches the game (keyboard ghosting or Studio swallowing Shift+Z). Other refusals were normal: nothing in range, out of range (173-219 studs), or Z tapped and released inside the 0.15 s wind-up. Source: get_console_output, session 2e7d601e, 2026-12-02 ~19:35.
- F26 SETTLED: C was free (script_grep `KeyCode.C[^a-z]` no matches, session 6cddc8e1, 2026-12-02 19:42). Z is now free again.

## Decisions
- D1-D4 carried (see polish-10).
- D5 (done, user chose C 2026-12-02 ~19:45; user confirmed "yes C works" ~19:50): fix F25 by adding a second swing key in isSwingKey (one line), e.g. C, rather than changing sprint or swing logic. Rejected: changing the sprint key (user habit), code changes to swing logic (the logic is fine).
- D6 (done, v210, not retested): user "remove Z as a keybind" (2026-12-02 ~19:50). Z removed from isSwingKey; WebShooter Registry Key "Z" -> "C", Description "[C/X] Hold C ...", and all 4 WebClient `FireServer("Z", ...)` -> "C" (AbilityService routes by power.Key == first arg, line 246). Verified: compiles, 0 "Z" tags, 4 "C", no KeyCode.Z anywhere. Rejected: keep Key "Z" internally (HUD would still show [Z]).
- F27 LEAD: friend's X "nothing happened" in a Team Test (2 players). Not investigated yet. Ideas: AbilityService handler (line 238) returns early if `equipped[player]`/standing fails for the 2nd player; WebShooter server X path; client CanFight/InTestArena gate. Note Z/C worked for the friend, so equip and routing work: look at what differs for X only (target pick "nearest screen centre", isCombatKey, server wrap/yank validation).
