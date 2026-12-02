# Findings: web-shooter polish 9

Current state only, under 8 KB. Older detail: jobs/2026-12-02-web-shooter-polish-8/findings.md (F16-F19), polish-7 (F11-F17), polish-6 (F1-F14).

## Facts
- F17 SETTLED (fixed, not retested): left arm stuck after a Z swing. endSwing and the "release" handler now reset lUntil as well as rUntil. Place v204. Source: polish-8 F17.
- F19 SETTLED: the camera is not the cause. No PlayerModule in play; an arm LTM = 0 written at Camera+1 stays 0 through RenderStep Last; a posed arm with LTM 0 renders in first person. Source: polish-8 F19 (MCP playtest).
- F20 LEAD: in-play trace 2026-12-02 ~18:55 (session 587d2a6f). Setup: Server OnApply(WebShooter) + player attribute InTestArena = true (without it CanFight is false in the lobby and Z/X silently do nothing). First person via CameraMaxZoomDistance = 0.5. (a) ScreenCapture_2, taken 150 ms after an X press: a big round cylinder (gadget band seen end-on) plus red at lower right; it fills ~1/5 of the screen. Likely the "glitchy" look: the arm points straight along the view, so the camera looks down the arm and sees mostly the band's round end, very close. (b) A RenderStep-Last logger (logs only on change, 1500 frames) across a later X press saw RightUpperArm/LowerArm/Hand and gadget LTM stay 1.00 the whole time. Unclear whether that X fired (Gap/stamina, or the press landed while the logger was idle). So: not settled whether WebArmsFirstPerson ever writes 0 in a real fire. Next check: log inside WebClient's own step (temporary print of `on` and the arm LTM after setArm), not from a separate binding.
- F21 SETTLED: WebClient code facts (script_read 2026-12-02): aimArm(char, side, target, time) sets p.r/p.l + until; PreSimulation eases p.wr/p.wl toward 1 and points the arm with Transform; WebArmsFirstPerson (line 226, Camera+1) computes w = max(wr or wl, wt) and calls setArm(char, ARM[side], 0) while w > 0.01, then the Head's LTM once after. X tap = webWrap (line 450, aimArm 0.4 s, side alternates); X hold = zip (right arm only, 0.5 s); Z = startSwing (aimArm 0.3 s then math.huge until release). WebSwingCam (line 528) also binds at Camera+1 (roll only).

## Decisions
- D1 (carried): Round is the default band; square only on detected blocky arms. Source: polish-7 D1.
- D2 (carried): first person shows only the firing side while it is posed. If the arm blocks the view once visible, drop UpperArm from ARM. Source: polish-7 HANDOFF next action.
