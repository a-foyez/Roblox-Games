# Notes 2: screenshots (reference/Screenshots)

Picked from `Catalogue.md`: S05 plus every fighting, VFX, weapon, power, character and UI/HUD entry. 29 opened.

## One line per screenshot (id: shows -> lesson)

- S05 (Action Battle thumb): over-shoulder sword duel, blue-outlined player vs red-outlined foe, white-red 4-point impact star on hit -> team = thick outer rim glow, not body colour; one sharp star at the contact point; blurred cool snowy arena behind; low tight camera.
- S67 Rage shockwave: white faceted rings with red spiked rims, wind blades, red floor cracks, red caster to blue target -> VFX body is white, team colour only on edges/spikes/cracks; rings shrink toward caster to show direction.
- S68 Mana ballista: floating gold crystal bow + greatsword bolt, gaps between pieces, white-hot edges -> "floating segmented crystal" weapon look; white rim line = glow without bloom.
- S78 Phantom Fist: faceted fist in red, orange, white variants on dark bg -> one shape recoloured for tiers/teams; white knuckle glints; trailing spikes show motion.
- S81 Human Missile tiers 1-4: dust billows, heaved plates, flung rocks, star flash, fire on tier 4 -> power scales by adding layers (more dust, then plates, then fire), the white star stays in every tier.
- S88 Divine Release beam: white faceted column, gold rays, swollen orb head, sharp shard streaks -> beams are a white core plus a few sharp coloured streaks; shadow-casting shards read as solid.
- S75 Guardian knight: dark iron faceted knight, red chevron visor, red sword groove and chest crack, red cape, size vs block dummy -> dark base + one hot accent colour in thin lines; always shown beside a Roblox dummy for scale.
- S69 Werewolf: faceted charcoal body, grey chest, amber eyes and claws -> glow only on eyes/claws (danger points); spiky silhouette.
- S82 Bulldozer charge: head-down run, dust trail coloured by ground (grey, sand, green) -> VFX takes the floor colour; poses are big and readable side-on.
- S83 Kickstar kick: leaning side kick, speed lines, skid dust -> plain blocky R6 rig poses; motion shown by 3-4 white speed lines.
- S74 Turret: gunmetal + olive, riveted, orange top trim, orange barrel slots -> rivets/bolts add detail cheaply; one warm accent on a cool grey.
- S76 Tesla coil: copper coil from riveted trapdoors, cyan diamond and cyan door edges -> cyan edge-lines on dark metal = "powered"; bevelled octagon shapes.
- S77 Combo Boxer gloves: red glove, white laced cuff, gold ring, multi-view -> chunky rounded low-poly; shown front/side/top and on the dummy.
- S79 Backfire shield: gunmetal cut-corner frame, honeycomb filling pink bottom-up -> the model itself is the meter (charge shown in the object, not a HUD bar).
- S80 Racket: black + lime -> real objects stay plain, one accent.
- S84 Battle axe: grey crescent blades, cyan gem in a dark socket -> large flat faceted blades, one glowing gem as focal point.
- S85 Explosive barrel: faceted keg, red dynamite, yellow 4-point spark fuses -> same star/spark shape language as impact stars.
- S86 Lucille bat: red-to-orange bat, loose barbed wire -> gradients by face colour, spiky wire = danger read.
- S87 Trident: gold prongs curled forward, teal shaft, cyan gems -> exaggerate the iconic shape (curling prongs).
- S89 (not in catalogue): grey hammer, glowing cyan knot runes in dark panels -> rune glow inset in dark recess for contrast.
- S16 Angel knight boss: gold/white, blown-out bloom -> heavy bloom kills readability (shape lost in white).
- S01 Speed HUD strip: big stat number, level bar, 3 + buttons, coloured multiplier lines -> top-centre stat, bar under it; cluttered coloured text.
- S43 HUD strip: one stat line, cyan bar, four yellow Robux + buttons -> same layout, fewer lines = cleaner (owner's "like" over S01's clutter).
- S14 Side menu: stats on top, dark see-through buttons, only Shop is bright -> one bright call-to-action, everything else muted.
- S42 (AVOID) Six deal column: every button bright, prices everywhere -> too many loud buttons = no hierarchy.
- S52 Health rings: ring over each beast, level in centre, colour by state -> round world-space rings shrink with distance; colour codes owner/state.
- S70 Hot Pot marker + teammate arrow: thin match HUD (timer top centre, rank list left, coins right), red-chevron arrow, distance text, clamps to screen edge -> minimal in-match HUD; markers clamp at edges with distance.
- S71 Mode icons: tile grid, white outline icon, coloured checker tile, dark label band -> icon tiles: one colour per mode, thick white line icons.
- S66 (not in catalogue): purple cauldron icon, dark outline, cel-shading -> 2D icons get dark outlines + 2-tone shading.

## Catalogue notes worth knowing (image skipped)
- Only ONE Action Battle screenshot exists (S05). Everything else is Bright and Fun, Plain or Cozy; style must be inferred from those.
- S31: owner's default creature has a thick close aura and its own sounds but "no orbiting objects".
- S32: dragon approved after 14 rounds -> expect many review rounds.
- S66 and S89 are in the folder but missing from the catalogue (check-style.js should be re-run).

## Patterns across screenshots
- Shape: faceted low-poly, bevelled/cut corners, octagon cylinders, spikes and 4-to-8-point stars for impacts and sparks.
- Colour: one neutral/dark body + ONE accent (red, cyan, lime, gold) as thin lines, gems or edges. White is the "hot" colour.
- Glow: done with white/coloured edge geometry and emissive insets, not bloom. Bloom-heavy S16 is the only unreadable one.
- VFX density: few big readable shapes (rings, billows, shards) plus 3-6 streaks; scale power by adding layers, not particles.
- Team colour (S05, S67): red/blue on outlines, rims, spikes, cracks; VFX core stays white.
- Models presented on flat grey/dark bg beside a block dummy for scale; multiple views for wearables.
- UI: one bright CTA, rest muted; top-centre stat/timer; thin in-match HUD; edge-clamped markers; thick-outlined chunky text.
- Camera: S05 low over-the-shoulder close-up; side-on views for move readability (S82, S83).

## Clashes with the stated Action Battle style
- CLASH: all UI refs (S01, S14, S42, S43, S52, S71) are Bright and Fun: saturated green/yellow, stud textures, Robux deal buttons. Action Battle wants dark base with red/blue; reuse their layout, not their palette.
- CLASH: S05 thumbnail lighting is bright snowy daylight with heavy rim glow, not "cool dim"; it is a thumbnail, so gameplay lighting may still be dim.
- CLASH: S05 shows blood splatter on the player; a kid-friendly arena may want to skip it (owner to decide).
- CLASH: many approved weapons (S77 boxing gloves, S80 racket, S86 bat, S87 trident) are bright toy-like props on light grey, softer than "sharp slashes/shards"; fine as power props but need a dark/glow pass for the arena.
- CLASH: S79 shield uses pink, S68/S88 use gold, S76/S84/S87/S89 cyan; these compete with the red #FF2A3A / blue #2E9BFF team code. Rule needed: non-team accents must not be pure red or blue (cyan is close to team blue).
- CLASH: S16 heavy bloom vs flat shading; avoid.
