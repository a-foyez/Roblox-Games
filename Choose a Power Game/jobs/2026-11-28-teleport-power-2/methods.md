# Methods: Teleportation power

## Playtest teleport via MCP
1. start_stop_play(true). On Client: Remotes.TestTeleport:FireServer(true) to enter the test arena.
2. Client: Remotes.TestLoadout:FireServer({"Teleport"}, {}) and check the Loadout attribute.
3. Client: Remotes.Ability:FireServer("F", a Vector3 on the arena floor) then read HumanoidRootPart position after 0.6 s.
4. Barrier check: aim at a wall point; root must end on the near side of the wall, on the ground.
5. Bad input: FireServer("F", "x"), a point 500 studs away, a NaN vector: position must not change.
6. get_console_output for errors; start_stop_play(false); save_place.
