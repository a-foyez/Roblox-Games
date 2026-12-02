# Methods: web-shooter polish 10

## Trace first-person arms in play (F20)
1. start_stop_play true.
2. execute_luau Server: `local p = game.Players:GetPlayers()[1]` (wait for p.Character), `require(game.ReplicatedStorage.AbilityRegistry).Powers.WebShooter.OnApply(p, p.Character)`, `p:SetAttribute("InTestArena", true)` (CanFight is false in the lobby without it).
3. execute_luau Client: `game.Players.LocalPlayer.CameraMaxZoomDistance = 0.5`.
4. To see what WebClient itself writes, the logger must live in WebClient: in Edit, add a temporary `print` in the WebArmsFirstPerson step (side, on, arm LTM after setArm) and remove it after. A separate BindToRenderStep logger cannot see `poses`.
5. Fire with user_keyboard_input (X keyPress, wait 150 ms), then screen_capture. Wait > W.Gap between presses.
6. get_console_output, then start_stop_play false. Remove the temporary print, save.
Note: Studio Client execute_luau can time out on WaitForChild; use FindFirstChild.

## Check a gadget fit in Edit
1. execute_luau Edit: rig = Players:CreateHumanoidModelFromDescription(R15), parent to workspace, require(AbilityRegistry:Clone()).Powers.WebShooter.OnApply(nil, rig), print part sizes, destroy the rig.

## Measure an arm pose in play
1. start_stop_play true; execute_luau Client: rel() = UpperTorso.CFrame:PointToObjectSpace(RightHand.Position); apply the pose for 10 Heartbeats; a 90 deg turn should move rel() > 1.5 studs. Stop the playtest after.


## Read the F24 trace (polish-11)
1. After the user's playtest: get_console_output, look for lines starting `[F24]`.
2. No `[F24] key Z` line while sprinting = the key never reached the game (keyboard ghosting on Shift+W+Z, or Studio focus): test whether X fires while sprinting.
3. `processed true` = something sinks Z (look for ContextActionService binds on Z / Shift-lock).
4. `start refused` / `aim refused` / `wind-up refused` name the failed check; fix that check.
5. Remove every line containing `-- TEMP F24` (script_grep "TEMP F24"), loadstring compile-check, save.
