# 000194 · Emperor Dragonfly · voxel brief

*Anax imperator* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#3C78D8` | the blue abdomen |
| `thorax` | `#4DA85A` | the green thorax and face |
| `wing` | `#D7E6EE` | the clear wings with dark veins |
| `eye` | `#2B6E3F` | the big green-blue eyes |

Background (not modelled): `#9EE5D4` (wetland aqua): OKLCH lightness 0.87, chroma 0.075, hue 177.8: The aqua of wetland shallows; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.08 m (length 7.5–8 cm; wingspan 10–11 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: quick, sharp-eyed and showy.
- Pose: Hovering over a reed with the four long wings spread wide and the huge eyes turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, horn_l, wing_l, leg_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a small thin box (the thorax and abdomen) |
| head | a small block with the eyes painted flat, and `horn_l` antennae |
| wing_l | big flat slabs laid out sideways (spread wings, B5), the markings painted flat, mirrored |
| leg_l | thin legs under the body |

## Recognisable features (in order of importance)

1. blue abdomen with a dark stripe
2. bright green thorax
3. huge wraparound eyes
4. two pairs of long clear wings
5. thin legs

## Colour map

- `body`: the blue abdomen
- `thorax`: the green thorax and face
- `wing`: the clear wings with dark veins
- `eye`: the big green-blue eyes
