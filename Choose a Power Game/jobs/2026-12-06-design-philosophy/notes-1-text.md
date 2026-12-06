# Notes 1: reference text pass (agent, 6 Dec 2026)

Rules NOT already in the known list. Source = file + section. Status: done; rest in notes-1b-text.md.

## VFX recipes (`VFX Recipes.md`). All 24 are Bright and Fun; NO Action Battle recipe exists yet
- Format for a new one (How to add one): next V-number, newest at bottom; Where / Dials (only changes) / Layers / Timing (+ EmitCount, EmitDelay, EmitDuration) / Level scaling / Owner's words. Add it in the same job the effect is approved.
- Shared texture ids used again and again: 4sided_Star 90431684950883 (flare/twinkle), glow 867619398, Glow5 11037544815 (ground blob), glowbeam 13576015697, shockwave 13195681934 (rings), ToonSmoke 12131540394 (8x8 flipbook, unlit dust), sparks side round 8511527728, chunky stars 8120666025, smoke (default).
- Repeated words/stamps: Fredoka, #141418 outline, tilted -7, always on top; slam in 0.18 s (Back), drift up 1.5 studs, hold 0.35-0.8 s, fade 0.25 s (V05, V13, V15, V19).
- White flash = Highlight pure white shape, fade 0.15-0.35 s; 0.12 s could not be seen in a match, use 0.25 s (V21).
- Sizes scale off the Hitbox radius/height, with a minimum in studs (V08-V20).
- Far cut-off: past 150 studs only core and glow (V03, V17, V19, V20).
- V01 purchase pop: 0.12 s squash, 140 real confetti parts, PointLight FFE2A0 r18 b4->0, smoke puff, 5 s fall with sway. No shake.
- V02 treasure glow: idle, Brightness 2 ("avoid going too bright"), star twinkles raycast onto the surface, stages scale rate.
- V03 spawn beam: build-up 0.25 s, snap: beam (core flat LightEmission 0.15/Brightness 1.3 + additive halo LightEmission 1/Brightness 1.6 at 1.8x width), rings 2.5/5/7, 10 stars, white Highlight; beam thins 0.65 s, done 0.9 s.
- V04 chest used/back: SurfaceGui Spec textures draw a black square, so pad glow is rounded-frame fringes.
- V05 merge: slide 0.4 s Quad in, fuse flare 14, 16 stars, word MERGED!.
- V06 defeat: beam 1.6 wide gone 0.15 s, whole 0.7 s; chain sounds +1 semitone per step within 2.5 s, cap 12; others hear it at 1.6x pitch via a sound group.
- V07 busted: only squad FX with shake (0.25 s within 60 studs); red flare 16, beam 5x44, 24 stars, 18 sparks.
- V08 stun: body reacts first (hop 0.28 s, hard nod, freeze, tremble); 3 fat drawn stars roll out; a star means stun and nothing else.
- V09 timer rings: unlit (Neon "glows too much"), Transparency 0.3, SurfaceGui circle on a flat part 0.1 above raycast ground; stack outward; colours snare red/stun yellow/slow blue.
- V10 heal: green "+" text signs every 0.45 s, pop 0.12 s Back, rise 0.8 s; nothing red, nothing flying in.
- V11 reduced hit: 3 degree nod 0.18 s + 2 pale dust puffs; no flash/glow.
- V12 reflect: camera-facing rounded-frame mirror (1.3x radius; 2.2x "too big"), beam bolt thins 0.18 s, two flares 0.05 s apart.
- V13 protect: blue shield icon from rounded frames, never red; "!" stamp for taunted.
- V14 damage-up aura: thin red lines (Squash 2, FacingCameraWorldUp, LightEmission 0.4, Brightness 1.5) rising from a slab at the feet; 24/s per stud of radius; a power-up, not a cloud.
- V15 big hit: gold number only, flinch 0.3 s; sound kept subtle (vol 0.3).
- V16 knockback/pull: the body is the effect (arc 55% time/70% distance then skid), dust trail 22/s; no star.
- V18 loot: body dip/pop 0.32 s + own sound per currency.
- V20 skins: add to a base effect, never replace its timing; solid pieces chunky faceted SmoothPlastic; puffs unlit.
- V22 rage shockwave (our game's ancestor, Superpower): faceted Neon Blender meshes, unit-sized, cloned/tweened by code, Debris. "Nothing arrives and holds": steady speed, solid 0.17 s, gone by 0.5 s, rings 0.04 s apart; star gone 0.25 s; cracks 0.08 s in, gone 0.75 s; 0.06 s freeze of the swing on land. Drawn at the real hitbox so seen = hit.
- V23 mana ballista: real-size pieces, effects unit-sized; facets lit, only white-hot second meshes glow (Neon flattens a faceted piece); charge 3 s; streak gone ~0.5 s; stuck sword 6 s then crumbles.
- V24 Phantom Fist+: heat steps white/yellow x3/orange x6/red x9; solid 0.15 s, gone 0.5 s; every piece ends at the hitbox's far end (a blast reaching past the hit "made runners look hittable"); our own blast drawn at the click, not from the server message; small camera shake only on our own landed hits.

## VFX Method section 11: feedback words -> settings
Change 1-2 settings per round. too floaty -> shorter Lifetime, more Drag, snap ~0.05 s · not punchy -> bigger snap, hit-stop 0.05-0.08, flash, stronger contrast, louder sound · too busy -> fewer detail, lower Rate · looks cheap/stickers -> VFX Studio flipbooks, dark contrast layer, eased Size/Transparency curves, random Rotation · too bright -> lower core Brightness, LightEmission <1 on body · too subtle -> bigger core, glow, ground layer, longer fade · too big -> smaller Size/Speed · wrong element -> change body flipbook + colours first · can't tell what happened -> build-up 0.5-1 s, keep snap · loops badly -> match loop lengths, fade ends. Unknown word: ask in one line, add it to the table.

## Model build/import rules (`Character and Model Design Method.md`, `00 START HERE.md`)
- Interview order (CMDM 1): forms, theme (3-4, one recommended), shape language, pose, size vs 5-stud avatar, base + ONE accent colour, VFX (own questions per moment: aura, movement, wind-up, hit, special), animations, order of work, then a 2nd short per-part round. Record exact words in findings.md. Skip needs owner's yes.
- Spec (CMDM 2): spec.md with tri budgets (20k/mesh), VFX list, hitbox radius, stop for look verdict, numbered checks.
- Board is the plan, not the detail: model must end richer than its board (CMDM 3).
- Build from a script (build-<name>.py), rebuild never hand-edit; one folder per model (.blend, scripts, renders, export/); tag pieces by body part; 1 Blender unit = 1 stud (CMDM 3).
- Renders: 3/4 front, side, face close-up + anything new; one change per round in owner's words into progress.md (CMDM 4).
- "Make it cooler" round: per empty area coded options (T1, K1...), model vs VFX, recommended set, never busy (CMDM 5).
- Rig: max 2 influences/vertex, hard pieces one bone each; Idle + Run + attack (wind-up whose last frame = release's first; release settles into Idle frame 0) (CMDM 6).
- No snap-back: seam gap <= 1-2 degrees measured in script; recovery 0.5-0.7 s smoothstep (0.3-0.4 at fast speeds); Run/Idle fade ~0.25 s; >180 degree swing plays release a layer up with no fade (CMDM 6 warning).
- Thrown projectiles leave the hand at release in an upward arc, never flat (CMDM 6).
- Attack length follows attack speed; calm heavy things speed-up <= x1.3 (CMDM 6).
- Export split by material: a MeshPart shows one colour (CMDM 6.4).
- Studio import (CMDM 7): owner imports via File > Import 3D, Claude never uploads; RootPart anchored, invisible, PrimaryPart; clips as KeyframeSequences played from client; priorities Idle/Movement/Action; Neon only for glowing crystal; face -Z; Model:ScaleTo; round hitbox radius from torso+head only, draw a circle to check.
- VFX on models (CMDM 8): Studio only, client module attach(model, kind) -> setMoving/setCharging/destroy (destroy safe twice); aura thick and close, swells in wind-up; NO orbiting objects; ground effects follow the model; VFX Studio texture list = github Sytranom/VFXStudio VFXData.json; meshes from Plugin.rbxm via Lune; never insert its Cmdr tool unlocked.
- START HERE extras: glTF/GLB also fine; check size once beside a 1-stud part; compare RenderFidelity Automatic vs Precise; textures <= 4096, one UV set 0-1, OpenGL normals; CollisionFidelity Box/Hull unless precise needed; no blood/gore by default; clash order: owner's latest word > game Style.md > style note > method notes; models from Blender, never Studio's AI mesh generator.
- From recipes: after 3D Importer, Blender +Y = Roblox +Z, Blender +Z = Roblox +Y; a MeshPart's pivot is its bounding-box centre, so second meshes need an Offset (Blender X negated) (V22, V24). Studio's importer shrinks a model over 2048 wide (M07, M11). Merged meshes need PreciseConvexDecomposition collision (M07).

## Sounds (CMDM 9)
- Positional Sounds on bones; all ids in one SFX table at the top of the VFX module.
- Cover movement, wind-up, release, idle ambience. Never silent when moving.
- Two words per model before volumes: how loud it moves, how loud it attacks.
- Movement sound by how it moves (footfall from foot bone height, slight random pitch).
- Roblox-licensed audio first (ProSoundEffects, APM); check IsLoaded and TimeLength > 0; the owner's ears decide.

## Map/arena rules
- Map Design Method: measurements sheet (R15 5.2 tall; walk 16; JumpPower 50 -> 6.4 studs high, 8.2 flat; gravity 196.2); cover/walls players must not climb 8+; steps <= 1 stud; plan to scale in Claude Design, approved before build; test-dummy walk-through (PathfindingService reach, measure, budget, screenshots at 0.3-0.4); phone budget ~500 draw calls/500k tris; 1024 textures; filler CanCollide/CastShadow off; spawn faces the action; edges contain with real-looking edges; view out ends in fog/horizon, not nothing; feedback-word table (section 7); approved zone -> M-recipe (sections 0-7).
- Map Recipes M07-M13 (Superpower arenas for this game's lineage, Bright and Fun): fight floor = area of 180 x 180 (round r 102 or 180 sq), a handful (4-6) of big point-symmetric pieces, centre clear; "way too many assets... way more open"; every standable top reachable by ladder/stairs/jump or barred (slip zone) up to +80; barrier ring to +80, DeathBarrier/kill Y; ArenaSpawn on the floor; ladders as trusses; budget 45-120k tris, meshes named by hex, < 20k each; colour script per arena (colour-<arena>.luau) with Roblox materials (plain colour reads as plastic: add seams, trims, mottling); pale colours darkened in Studio (sat x1.4, value x0.8); walled arenas ship without surroundings; sunny midday clock 12:30, fog 300-1200; small props never on fight floor; checks with raycasts (RespectCanCollide) and top-surface ray sample.

## CLASH with known list
- All approved recipes are Bright and Fun; none uses the Action Battle palette or dials. V22-V24 (this game's line) are styled Bright and Fun, not Action Battle. Owner must say which style wins for new powers.
- V07/V21/V24 use little or no shake; V24 shake only on own landed hits. Known dial says 0.6-1.2 studs shake on hits.
- V22 hit-stop is a 0.06 s freeze of the swing (fits); VFX Method 11 says 0.05-0.08 (wider than 0.06-0.08).
- V09: ring Neon "glows too much"; V02 Brightness 2 vs known 4-6 (both B&F idle/indicator, not hits).
- Arenas M07-M13 are 3v3; this game is 1v1v1v1.

## Left (done; rest in notes-1b-text.md)
- Not yet read: `reference/models/**` GUIDE.md (7 arenas) and the 21 layout/clips/joints JSON files; the 5 style Changelogs.
