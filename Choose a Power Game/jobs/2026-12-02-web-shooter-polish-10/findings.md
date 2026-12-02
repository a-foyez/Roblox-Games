# Findings: web-shooter polish 10

Current state only, under 8 KB. Older detail: jobs/2026-12-02-web-shooter-polish-9/findings.md (F17-F21), polish-8 (F16-F19), polish-7 (F11-F17), polish-6 (F1-F14).

## Facts
- F17 SETTLED (fixed, not retested): left arm stuck after a Z swing. endSwing and the "release" handler reset lUntil as well as rUntil. Source: polish-8 F17.
- F19 SETTLED: the camera is not the cause of hidden arms; LTM 0 written at Camera+1 sticks and renders. Source: polish-8 F19.
- F20 SETTLED: on a real X/Z fire the arm and gadget un-hide (LTM 0) and re-hide after. The "glitchy" look was the arm pointing straight down the view line, so only the band's round end showed. Source: polish-9 F20.
- F21 SETTLED: WebClient code map: aimArm (142), blend/pointAt (175-197), ARM + setArm (208), WebArmsFirstPerson (226, Camera+1), fpAim (new, ~244), PreSimulation pose loop (~268). X tap = webWrap (aimArm 0.4 s, alternates), X hold = zip (right arm), Z = startSwing (until release). Line numbers after line 243 shifted by ~24 in v205. Source: polish-9 F21 + v205 edit.
- F22 SETTLED (not retested): first-person aim offset, place v205. fpAim(char, shoulderJoint, target, sign) returns target unchanged unless char is mine and the camera is within 1.5 studs of the Head; otherwise aims from the shoulder along (dirToTarget - cam.Up*0.55 + cam.Right*sign*0.35).Unit, about 33 deg off the view line, down and toward the arm's own side (R = +1, L = -1). Both pointAt calls use it. Script compiles (loadstring in Edit); direction checked by a self-check (down-right for R). The web line still starts at the nozzle (beam attached to the nozzle) and goes to the real target. Source: session 3f747173, 2026-12-02.

## Decisions
- D1 (carried): Round is the default band; square only on detected blocky arms. Source: polish-7 D1.
- D2 (carried): first person shows only the firing side while posed. If the arm still blocks the view, drop UpperArm from ARM. Source: polish-7.
- D3: offset the aim only in first person (third person keeps pointing straight at the target, already accepted). Fixed 33 deg rather than distance-scaled: the arm length is fixed, so a fixed angle puts the hand at the same screen spot for any target distance. Rejected: shifting the target point by k*distance (same result, more code). Source: session 3f747173.
