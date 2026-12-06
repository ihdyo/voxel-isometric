# 000165 · Kakapo · voxel brief

*Strigops habroptilus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `feather` | `#7FA14A` | the mossy green back, wings and tail |
| `face` | `#D9D58F` | the pale owl-like face |
| `belly` | `#E6E2A0` | the yellow-green belly |
| `bill` | `#C9B99A` | the cream bill |

Background (not modelled): `#FBC1DB` (blush): OKLCH lightness 0.87, chroma 0.074, hue 350.1: The blush is the complement of the feather colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 20–26 voxels (target 23) from the real size 0.6 m (length 58–64 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: gentle, round and curious.
- Pose: Waddling with one foot lifted and the stubby wings half open, the owl-like face turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a tall upright box: the bird stands like the toucan, the body about as tall as it is long |
| head | one big box on the top front of the body, as big as the body is wide, with the crest or the colours of the brief |
| beak | a box (or two stepped boxes) on the head's front, as the species' beak: a thick bill, a hook, a dagger |
| wing_l | flat slabs folded along the flanks (spread out for a bird of prey in the pose), mirrored |
| tail | a block behind the body (long for a long-tailed bird) |
| leg_l, foot_l | thin 1 × 1 or 2 × 2 legs and a flat foot block, both on z = 0 |
| this animal | it walks and does not fly: the plan is a walker; the wings are short slabs on the flanks |

## Recognisable features (in order of importance)

1. owl-like round face with whiskers
2. mossy green mottled feathers
3. short stubby wings
4. strong feet
5. cream hooked bill

## Colour map

- `feather`: the mossy green back, wings and tail
- `face`: the pale owl-like face
- `belly`: the yellow-green belly
- `bill`: the cream bill
