# 000201 · Common Cuttlefish · voxel brief

*Sepia officinalis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#8B7355` | the mottled brown body |
| `fin` | `#C9B392` | the pale wavy side fin |
| `arm` | `#6B5640` | the darker arms and tentacles |
| `eye` | `#E8C54A` | the golden eyes |

Background (not modelled): `#9AE2F2` (coastal sky blue): OKLCH lightness 0.871, chroma 0.075, hue 213.1: The sky blue of a sunny coast; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–20 voxels (target 17) from the real size 0.3 m (mantle length up to 45 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: clever, quick and moody.
- Pose: Hovering with the side fins rippling and two long tentacles held forward, the big eyes turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, wing_l, leg_fl, leg_hl, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the mantle: a long oval box with the fin along its edge (`wing_l`, flat) |
| head | a block at the front with big eyes painted flat |
| leg_fl, leg_hl, arm_l | eight short arms and two longer tentacles as thick blocks in front |

## Recognisable features (in order of importance)

1. oval body with a wavy side fin
2. W-shaped pupils in big eyes
3. eight short arms and two tentacles
4. mottled skin that changes
5. chalky cuttlebone

## Colour map

- `body`: the mottled brown body
- `fin`: the pale wavy side fin
- `arm`: the darker arms and tentacles
- `eye`: the golden eyes
