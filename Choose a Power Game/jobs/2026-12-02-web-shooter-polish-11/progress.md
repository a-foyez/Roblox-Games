# Progress: web-shooter polish 11

Dated log, newest last. Format: `YYYY-MM-DD HH:MM — what happened`.

- 2026-12-02 19:13 — Job started by session 443bd24b-7b1c-48aa-81ad-9da7072330bd (carried over from jobs/2026-12-02-web-shooter-polish-10/, closed at hand-off #3). First-person arm accepted; open: Z while sprinting.
- 2026-12-02 19:13 — Hand-off #1 started
- 2026-12-02 19:14 — Hand-off #1 saved
- 2026-12-02 19:14 — Resumed by session 3589dfe8-d363-4cca-9c88-ab5a552f9635. Re-read reach, startSwing, InputBegan, SprintController: still nothing sprint-specific.
- 2026-12-02 19:20 — Added TEMP F24 prints in WebClient (InputBegan for Z/X with processed + shift; startSwing ready/aim/wind-up refusals). Compile OK, saved v207. Asked user to playtest.
- 2026-12-02 19:20 — Hand-off #2 started
- 2026-12-02 19:21 — Hand-off #2 saved
- 2026-12-02 19:35 — Resumed by session 2e7d601e-88ab-4eeb-9507-3de1e3990c79. Read the [F24] trace: Shift+Z never reaches InputBegan, X with Shift does (F25). Removed TEMP F24 prints, compile OK, saved v208.
- 2026-12-02 19:40 — Hand-off #3 started
- 2026-12-02 19:41 — Closed, continued in jobs/2026-12-02-web-shooter-polish-12/
