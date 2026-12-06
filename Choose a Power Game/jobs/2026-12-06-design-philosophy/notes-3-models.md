# Notes 3: reference models (PARTIAL: section 1 renders 17/27 done; left: mana-ballista, phantom-fist, set-ablaze, 7 arenas + their section 4 clash checks)

Status: section 2 done; section 3 moved to notes-7-animations.md. Section 1: assets, characters and 6 effects
viewed. NOT viewed yet: mana-ballista (round1-sheet-a), phantom-fist (front34), set-ablaze (lineup, rings),
all 7 arenas (`*-aerial.png`). Next agent: view those, add their lines, finish patterns and section 4 checks.

Renders: `reference/models/<group>/<name>/renders/` (`round<N>-<view>`, effects `r1-*`, arenas `<arena>-aerial`).

## 1. Per-model one-liners
Format: shape / zones (colours) / blockiness / silhouette. Bevel everywhere = thin light edge, seen only close up.
- battle-axe: crescent double bit on pole / 4 (slate, brown, dark grip, cyan Neon gem) / med / strong.
- bear-trap: cone-tooth ring, box hinges, plate chain / 3 (slate, white, orange) / high / clear from top.
- boxing-gloves 1c: 8-sided lofted mitt, octagon cuff / 4 (red, white, gold, dark red) / low, round-ish / strong.
- deployable-unit: hex pod, stepped base, octagon gatling / 6 (slate, olive, orange, glass, grey) / high / busy rivets.
- explosive-barrel r2: 8-sided barrel, iron hoops, octagon dynamite / 4 (brown, iron, red, yellow spark) / med / v. strong.
- hex-barrier r3: clipped-corner frame, hex grid / 3 (slate, magenta Neon, smoked glass) / high / strong.
- impale-trident: 8-sided shaft, curved barbed prongs / 4 (gold, teal, black, cyan gems) / med / excellent.
- lucille: tapered faceted bat, barbed wire coil / 4 (red-orange, black, white) / low / busy spike cloud.
- shuttle-racket: ~16-gon head, lattice strings / 4 (black, lime, white, dark grip) / med / strong.
- tesla: octagon tower, copper coil, 3 tier discs, hatch / 5 (slate, copper, white, cyan Neon) / high / strong, tall.
- guardian r3: horned knight, slab sword, cape / 3+glow (near-black x2, red cape, red Neon) / low / strong far, muddy close.
- werewolf r2: hunched spiky-fur lofts, muzzle, tail / 4 (dark brown, light grey, slate-blue, amber) / low / excellent.
- diamond-crusher: flat zig-zag bolts, crack decal, rock ring, slash / yellow, black, brown / flat cards.
- enraged-shockwave: white ribbon rings rimmed with red spikes, streaks, star / 3 / very loud.
- human-missile: rock chunks, flame tongues, smoke icospheres / orange, slate, white / jittered low-poly.
- inferno: icosphere orb + gold shell, spikes, star, 12-sided beam, rays / white, gold, pale yellow / strong.
- meditation: mint cross pickups + ground ring / 1 colour / blocky crosses / reads on dark only.

Patterns so far:
- 3-5 flat colours: one dark neutral, 1-2 identity colours, ONE bright glow (cyan/magenta/red/amber).
- Cylinders visibly 8-sided, flat face to camera; round = polygon, never smooth.
- At game distance parts read as hard blocks; bevel is only a highlight line.
- Characters swap blockiness for jagged lofts; silhouette carried by spikes, horns, ears, claws.
- Effects = flat cards, stars, shards, few alpha shells; spark stars and zig-zags recur.

## 2. Build recipe (from the scripts)

1. Script header: one `build-<name>.py` per model, run in Blender (`exec(compile(open(p).read(), p, "exec"))`, or
   effects in a background Blender: `blender.exe -b --factory-startup --python <file>`). It wipes the scene (`reset()`
   removes all objects, collections, orphan meshes/materials/cameras/lights), rebuilds from nothing, saves
   `<name>.blend`, renders `renders/<ROUND>-<view>.png`, and with `EXPORT = True` writes `export/<Name>.fbx` +
   `export/<Name>-layout.json`. Constants at the top: `HERE`, `ROUND`, `EXPORT`, hex palette.
2. Units: 1 Blender unit = 1 stud. Blender (x, y, z) = Roblox (-x, z, y). Origin at floor level / centre.
   Character scale: Guardian is 7 studs tall; preview always includes a 5-stud blocky avatar for scale.
3. Geometry built in bmesh, never with modifiers (zero `modifiers.new` in any script). Primitives:
   - Box: `bmesh.ops.create_cube` scaled, then `bmesh.ops.bevel(offset=min(bevel, min(size)*0.45), segments=1,
     affect="EDGES", profile=0.5, clamp_overlap=True)`. Arenas clamp at `0.3*min(size)`.
   - Bevel widths used (studs): 0.03 most common, then 0.02, 0.04, 0.06/0.05; trim/rivet details 0.01-0.015;
     big arena slabs 0.1-0.3; 0 for glow seams, pits and preview boxes. Default arg in assets is 0.04.
     Always ONE segment (a single chamfer, never a rounded bevel).
   - Cylinder: `bmesh.ops.create_cone(segments=sides)`, sides 8 by default, 6 for bolts/rivets/hinges/small parts,
     4 for rods/trims (diamond section), 12 only for big effect tubes. Rotate by pi/sides so a FLAT face points
     forward. Width given flat-to-flat: `r = width/2/cos(pi/8)`. Taper with `r2` for frustums and points (r2=0).
   - Characters and organic parts: `loft()` of polygon rings (`tube(pts, n=8, phase=22.5)`; n=4 phase 45 for thin
     trims/horns/glow lines; n=6 phase 30 for hands/feet/grips), `spike()` diamond points, `slab()` stacked
     rectangles. Radius 0 ends a tube in a point. Optional `rough` jitter for rock/fur.
   - Effects: low icospheres (subdiv 1-2) jittered 0.03-0.05 for orbs ("never a smooth ball"), 5-sided lofted
     tongues, 4-sided shards, flat triangle rays, 12-sided open tube 1 stud long that the client stretches.
4. One mesh per (part, colour): name `<Rig or Part>_<What>_<HEX>`; colour is read from the name in Studio
   (arenas also ship `colour-<arena>.luau`). Pieces sharing a colour and rig are merged into one mesh.
5. Shading: every polygon `use_smooth = False` (scripts count `smooth_faces` and expect 0). No auto smooth anywhere.
6. Materials `M_<HEX>`: Principled, base colour = hex ** 2.2 (sRGB to linear), roughness 0.5-0.7 (effects 0.85),
   metallic 0 (Guardian armour 0.35). Glow colours in an `EMIT`/`GLOW` dict: emission = same colour,
   strength 0.4-4 (Neon in Studio); Guardian sets base black for glow so it shows exact hex. Glow = one accent colour
   per model (Guardian removed an ember buckle to keep "one accent only"). Effects use alpha (see-through shells,
   `surface_render_method = "BLENDED"`) for layered light.
7. Rigging: moving parts are Empties (`Rig_<name>` / `J_<joint>`); each mesh's origin is moved to its rig pivot and
   parented to it. Characters: R15-named joints (Root, Waist, Neck, Shoulder/Elbow/Wrist, Hip/Knee/Ankle) plus extras
   (Grip, CapeTop/CapeLow). Left side written once and mirrored for right; check `left_right_mirror`.
8. Final mesh pass: `remove_doubles(1e-5)`, `triangulate` (characters), `recalc_face_normals`; store `tris` per object.
9. Budgets: arenas assert <= 20000 tris per mesh and <= 65000 total. Assets/characters report total and max tris
   (no hard assert found).
10. Export (identical in all 20 exporting scripts): select made meshes only, then
    `bpy.ops.export_scene.fbx(use_selection=True, apply_scale_options="FBX_SCALE_UNITS", axis_forward="Z",
    axis_up="Y", object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False, bake_anim=False,
    path_mode="COPY", embed_textures=True)`. Export in the rest pose (doors shut, lift 0). Write a layout JSON
    (per piece: rig/joint, centre, size in Roblox axes, tris; pivots; stance) for the Luau loader.
11. Preview: floor box, 5-stud avatar, sun 3.0 + fill 1.1-1.6 (+ rim 1.4), view transform "Standard", EEVEE,
    sky (0.42,0.5,0.58), 960x540 or 1200x900 PNG; cameras front34, side, back34, top (ortho), detail. Return a
    `result` dict of checks (tris, pieces, heights, hexes, smooth_faces).

## 3. Animation recipe
See notes-7-animations.md.

## 4. Clashes with the stated style
- CLASH (minor): effects use 12-sided tubes/domes (Inferno BeamBand, BeamCap, Mana?) and icospheres, beyond
  "6-8-sided cylinders". Justified there as faceted light, still flat-shaded.
- CLASH (minor): Inferno uses semi-transparent emissive shells (alpha 0.15-0.65), not only flat Neon zones.
- CLASH (minor): Guardian armour is metallic 0.35 in Blender (Studio material may differ); most others metallic 0.
- Characters are not bevelled blocks: built from 8/6/4-sided lofts with no bevel op. Still faceted and flat.
- CLASH (seen): lucille bat looks red-to-orange gradient; barbed wire is a dense spike cloud (noisy, many accents).
- CLASH (seen): hex-barrier is smoked glass + ~100 Neon hex cells: glow area far beyond "accent only".
- CLASH (seen): meditation ring looks smooth (high segment count); mint-only, low contrast on light arenas.
- CLASH (seen): guardian near-black armour in 2-3 close tones, many small facets: muddy up close. Gloves and
  lucille use many-facet rounded lofts (less blocky). Deployable-unit rivet noise. Tesla top: stray red ring.
- Inferno beam and human-missile flame: soft alpha shells with render grain, not flat zones.
- Still open: mana-ballista, set-ablaze, phantom-fist not yet viewed.
