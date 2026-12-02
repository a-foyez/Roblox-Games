# Progress: web-shooter polish 10

Dated log, newest last. Format: `YYYY-MM-DD HH:MM — what happened`.

- 2026-12-02 18:57 — Job started by session 3f747173-3ee0-426a-824f-110a670cc194 (carried over from jobs/2026-12-02-web-shooter-polish-9/, closed at hand-off #3). First-person aim offset in place (F22, v205).
- 2026-12-02 18:57 — Hand-off #1 started
- 2026-12-02 18:58 — Hand-off #1 saved
- 2026-12-02 19:00 — Resumed by session 927e65c9-4e74-418a-9c1a-5a5c2e4a4a15
- 2026-12-02 19:03 — User retest: "Arm does not show, only gadget" (first person). Debugging.
- 2026-12-02 19:04 — Root cause found in a live play test: layered-clothing sweater culls the arm skin (F23). Fix planned (D4), not written; Studio was in Play.
- 2026-12-02 19:06 — Hand-off #2 started
- 2026-12-02 19:07 — Hand-off #2 saved
- 2026-12-02 19:10 — D4 written in WebClient render step (garment Handles with WrapLayer get LTM 0 while either arm is posed, camera value once after); compiles; saved v206. Waiting on user retest.
- 2026-12-02 19:15 — User retest: arm shows in first person (D4 works). New request: Z doesn't work while sprinting.
- 2026-12-02 19:13 — Hand-off #3 started (50% checkpoint); wraps up to jobs/2026-12-02-web-shooter-polish-11/
