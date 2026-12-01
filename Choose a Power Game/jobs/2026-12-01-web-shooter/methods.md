# Methods: Web-shooter (Spider) power

## Playtest via MCP (from laser-eyes-2)
1. start_stop_play(true). On Client: Remotes.TestTeleport:FireServer(true) to enter the test arena.
2. Client: Remotes.TestLoadout:FireServer({"WebShooter"}, {}) (the new power's Id) and check the Loadout attribute.
3. Drive keys with user_keyboard_input (Client); check dummy health in workspace.TestArena.Dummies.
4. Bad input: wrong types, NaN vectors, points out of range: no effect, no error.
5. screen_capture during each ability for the VFX.
6. get_console_output; start_stop_play(false); save_place.

## Blender export (to fill in)
1. Save .blend and .fbx inside jobs/2026-12-01-web-shooter/assets/ (hook blocks paths outside the project).
