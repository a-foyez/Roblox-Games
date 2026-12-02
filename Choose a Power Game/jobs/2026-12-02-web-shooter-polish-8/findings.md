# Findings: web-shooter polish 8

Current state only, under 8 KB. Older detail: jobs/2026-12-02-web-shooter-polish-7/findings.md (F11-F17) and polish-6 (F1-F14).

## Facts
- F16 SETTLED (partly works): WebFx.line beams parent to workspace.WebFxLocal, so web lines show in first person (user: "yes"). WebClient "WebArmsFirstPerson" (BindToRenderStep at Camera+1) sets LocalTransparencyModifier = 0 on the posed side's UpperArm, LowerArm, Hand and WebShooter model, then copies the Head's value back the frame after. Source: polish-7 F16; user message 2026-12-02 ~18:36.
- F17 SETTLED (fixed, not retested): left arm stuck pointing after a Z swing. Cause: endSwing and the others' "release" handler reset only p.rUntil, but Z alternates wrists and a left swing sets lUntil = math.huge. Both now set lUntil = 0 too. Compiles; place v204. Source: script_read WebClient + multi_edit 2026-12-02 18:38 (session fe3692d0).
- F18 LEAD: In first person the posed arms stay hidden but the web shooters show, and it "looks glitchy" (likely flicker). So our LTM = 0 write reaches the gadget parts but not (or not for the rendered frame) the arm parts. No other place script writes LocalTransparencyModifier except WebClient and TeleportFx (script_grep 2026-12-02 18:37). Untested guesses: (a) the PlayerModule TransparencyController writes the character's cached limb parts every frame or after Camera+1 (gadget parts may not be in its cache, which would also explain why gadgets show at all times); (b) the engine hides limbs near the camera. Check with methods step 5 before changing code. Source: user message 2026-12-02 ~18:36; script_grep.

## Decisions
- D1 (carried): Round is the default band; square only on detected blocky arms. Source: polish-7 D1.
- D2 (carried): first person shows only the firing side while it is posed. If the arm blocks the view once visible, drop UpperArm from ARM. Source: polish-7 HANDOFF next action.
