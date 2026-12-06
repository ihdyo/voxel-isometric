# 000199 · Red-kneed Tarantula · voxel brief

*Brachypelma hamorii* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#3A2A24` | the dark brown hairy body |
| `knee` | `#E0662A` | the orange-red knee bands |
| `hair` | `#B0603A` | the reddish hairs on the abdomen |
| `eye` | `#1A1412` | the eyes |

Background (not modelled): `#FBC9A4` (desert apricot): OKLCH lightness 0.871, chroma 0.075, hue 58.1: The apricot of desert sand at dusk; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.14 m (leg span about 14 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: slow, hairy and gentle.
- Pose: Standing on eight bent legs with the front pair raised, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, leg_fl, leg_hl, foot_l, arm_l (+ the _r side).
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the abdomen: a big round box |
| head | the cephalothorax: a smaller box at the front with the eyes painted flat |
| leg_fl, leg_hl, foot_l, arm_l | eight legs (as the octopus's arms): four pairs, bent at a knee, feet on z = 0 |

## Recognisable features (in order of importance)

1. eight thick hairy legs
2. orange-red knee bands
3. round dark abdomen
4. small head with eight eyes
5. two short palps in front

## Colour map

- `body`: the dark brown hairy body
- `knee`: the orange-red knee bands
- `hair`: the reddish hairs on the abdomen
- `eye`: the eyes
