# Methods: Teleportation power

## Playtest teleport via MCP
1. start_stop_play(true). On Client: Remotes.TestTeleport:FireServer(true) to enter the test arena.
2. Client: Remotes.TestLoadout:FireServer({"Teleport"}, {}) and check the Loadout attribute.
3. Client: Remotes.Ability:FireServer("F", Vector3.new(-3000, 0, -50)) (known floor point outside SafeZone) then read HumanoidRootPart position after 1 s. Wait 8.5 s between shots (cooldown is spent even on rejects).
4. Barrier check: teleport to (-2950,0,-50), then raycast +X 100 studs to WallE and fire at the hit; root must end ~3 studs inside the wall, on the ground.
5. Bad input: FireServer("F", "x"), a point 500 studs away, a NaN vector: position must not change.
6. get_console_output for errors; start_stop_play(false); save_place.
