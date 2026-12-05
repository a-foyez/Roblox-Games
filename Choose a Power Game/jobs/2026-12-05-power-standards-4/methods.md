# Methods: power-standards-4 (carried over)

## Read a group of scripts (Edit mode, read-only)
1. script_read each path with studio_id from list_roblox_studios (F1 may be stale) (whole file; for files > 600 lines read in 2-3 ranges with should_read_entire_file=false and end_line_one_indexed_inclusive).
2. Write the patterns seen straight into docs/power-standards.md under the right heading, citing the script, before reading the next group.
3. Note per power in the doc's power table: key/inputs, remote messages, cooldown, damage, range, stamina, model, nerfs (NerfPool).

## Inspect a power model
1. execute_luau (Edit): for each ReplicatedStorage model (e.g. ReplicatedStorage.Tesla), return one string.format line per BasePart: class, name, size, material, colour, Transparency, MeshId set?, TextureID / SurfaceAppearance set?, plus counts of Attachments, Beams, ParticleEmitters, Lights, Welds. Return a single string (only the first return value shows).
2. screen_capture: clone the model to a temp spot in workspace beside an R15 dummy, capture, then destroy the clone. Do not save the place with the clone in it.

## Inspect the web-shooter .blend
1. Blender MCP: open jobs/2026-12-01-web-shooter/assets/WebShooter.blend (ask first if Blender has unsaved work), get_objects_summary, get_object_detail_summary per object (modifiers, materials, vertex/tri counts), viewport screenshot.
