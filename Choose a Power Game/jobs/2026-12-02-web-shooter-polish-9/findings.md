# Findings: web-shooter polish 9

Current state only, under 8 KB. Older detail: jobs/2026-12-02-web-shooter-polish-8/findings.md (F16-F19), polish-7 (F11-F17), polish-6 (F1-F14).

## Facts
- F17 SETTLED (fixed, not retested): left arm stuck after a Z swing. endSwing and the "release" handler now reset lUntil as well as rUntil. Place v204. Source: polish-8 F17.
- F19 SETTLED: the camera is not the cause. No PlayerModule in play; an arm LTM = 0 written at Camera+1 stays 0 through RenderStep Last; a posed arm with LTM 0 renders in first person. Source: polish-8 F19 (MCP playtest).
- F20 SETTLED: the arm un-hide works on a real fire; the problem is the look. Trace printed inside WebClient's WebArmsFirstPerson step (2026-12-02, session b4579adb, first person, OnApply + InTestArena set): X tap -> "R true w=0.59 LTM 0", then "R false LTM 1"; Z hold -> R and L true with LTM 0, both back to 1 after release. Earlier capture (session 587d2a6f, ScreenCapture_2, 150 ms after X): the gadget band seen end-on as a big round cylinder filling ~1/5 of the screen, because the arm points straight down the view line. That is the "glitchy" look. Trace removed, place saved (v204, code identical).
- F21 SETTLED: WebClient code facts (script_read 2026-12-02): aimArm(char, side, target, time) sets p.r/p.l + until; PreSimulation eases p.wr/p.wl toward 1 and points the arm with Transform; WebArmsFirstPerson (line 226, Camera+1) computes w = max(wr or wl, wt) and calls setArm(char, ARM[side], 0) while w > 0.01, then the Head's LTM once after. X tap = webWrap (line 450, aimArm 0.4 s, side alternates); X hold = zip (right arm only, 0.5 s); Z = startSwing (aimArm 0.3 s then math.huge until release). WebSwingCam (line 528) also binds at Camera+1 (roll only).

## Decisions
- D1 (carried): Round is the default band; square only on detected blocky arms. Source: polish-7 D1.
- D2 (carried): first person shows only the firing side while it is posed. If the arm blocks the view once visible, drop UpperArm from ARM. Source: polish-7 HANDOFF next action.
