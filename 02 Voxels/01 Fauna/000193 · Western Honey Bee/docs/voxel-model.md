# 000193 · Western Honey Bee · voxel brief

*Apis mellifera* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#F0B52A` | the golden-yellow body |
| `stripe` | `#2A2118` | the dark stripes and head |
| `wing` | `#DCE8F0` | the pale clear wings |
| `fuzz` | `#C99436` | the furry thorax |

Background (not modelled): `#FCC1D9` (garden blush): OKLCH lightness 0.871, chroma 0.074, hue 352.5: The blush of a flower garden; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.014 m (length 12–15 mm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: busy, buzzy and tidy.
- Pose: Hovering with the wings spread out to the sides, the pollen baskets full and the head turned to the camera.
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

1. golden body with dark stripes
2. two pairs of clear wings
3. furry thorax
4. big dark eyes
5. pollen baskets on the hind legs

## Colour map

- `body`: the golden-yellow body
- `stripe`: the dark stripes and head
- `wing`: the pale clear wings
- `fuzz`: the furry thorax
