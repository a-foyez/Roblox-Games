# Methods: Laser Eyes power

## Playtest via MCP (from teleport-power-2 methods)
1. start_stop_play(true). On Client: Remotes.TestTeleport:FireServer(true) to enter the test arena.
2. Client: Remotes.TestLoadout:FireServer({"LaserEyes"}, {}) and check the Loadout attribute.
3. Client: Remotes.Ability:FireServer("E","start"), then FireServer("E", a dummy HumanoidRootPart.Position) a few times, wait 2 s, FireServer("E","stop"). Check dummy health dropped and console is clean.
4. Bad input: FireServer("E", "x"), a NaN vector, a point 500 studs away: no damage, no error.
5. screen_capture while beam active for a look at the VFX.
6. get_console_output; start_stop_play(false); save_place.
