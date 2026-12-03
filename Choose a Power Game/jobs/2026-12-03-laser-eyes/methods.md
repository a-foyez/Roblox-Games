# Methods: laser eyes adjustments

## Check LaserFx in Edit
1. execute_luau: clone ReplicatedStorage.LaserFx, require the clone, build a Model with an anchored "Head" part.
2. Call Start, wait 0.2, Update(rig, pos, true); count emitters on workspace.LaserImpact and enabled Beams under workspace.LaserEyes.
3. Stop, confirm both parts are gone; destroy rig and clone.
