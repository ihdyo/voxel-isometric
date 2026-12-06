# 000168 · Emu · voxel brief

*Dromaius novaehollandiae* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `feather` | `#8A6F58` | the shaggy brown-grey feathers |
| `neck` | `#6FA3B8` | the bluish bare neck and face |
| `dark` | `#3A2E26` | the dark feather tips |
| `eye` | `#C9962A` | the amber eyes |

Background (not modelled): `#EBD19C` (savanna honey gold): OKLCH lightness 0.87, chroma 0.075, hue 84.7: The honey gold of dry savanna grass; it sets off the feather so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 31–41 voxels (target 36) from the real size 1.9 m (standing height 1.5–1.9 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, flap).

## Personality, pose and expression

- Personality: curious, bouncy and a bit silly.
- Pose: Striding with one long leg lifted, the neck curved and the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, beak, wing_l, tail, leg_l, shin_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a big round box standing on long legs |
| neck | a long thick block, as tall as the legs or taller |
| head, beak | a small head on the neck's top with a flat or short bill |
| wing_l | small slabs on the flanks (or lifted) |
| tail | a fluffy block behind the body |
| leg_l, shin_l, foot_l | powerful thick legs in two parts with a knee, 2 × 2, flat feet; the animal walks |

## Recognisable features (in order of importance)

1. shaggy brown-grey feathers
2. long bluish neck
3. tiny wings
4. strong long legs with three toes
5. small head with big eyes

## Colour map

- `feather`: the shaggy brown-grey feathers
- `neck`: the bluish bare neck and face
- `dark`: the dark feather tips
- `eye`: the amber eyes
