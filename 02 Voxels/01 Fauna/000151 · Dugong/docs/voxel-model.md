# 000151 · Dugong · voxel brief

*Dugong dugon* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#8A8F99` | the body and flippers |
| `belly` | `#C9CDD3` | the paler belly |
| `dark` | `#4A4E57` | the snout and flipper tips |
| `eye` | `#14151A` | eyes |

Background (not modelled): `#A2E5CD` (tropical mint): OKLCH lightness 0.87, chroma 0.075, hue 170.2: The mint of tropical shallows; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 37–49 voxels (target 43) from the real size 3.0 m (body length 2.4–3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: gentle, slow and dreamy.
- Pose: Gliding with the flippers out and the snout down grazing, the head turned to the camera, the tail flukes raised.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, snout, flipper_l, tail, flukes.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long thick box, rounded at the front, tapering to the tail |
| head, snout | a small head (small beside the body) with a downturned snout block |
| flipper_l | short paddle flippers on the sides, mirrored |
| tail, flukes | the tail narrows to a flat paddle or crescent (`flukes`), horizontal, like a whale's |

## Recognisable features (in order of importance)

1. downturned snout
2. whale-like fluked tail
3. smooth grey body
4. small paddle flippers
5. tiny eyes

## Colour map

- `skin`: the body and flippers
- `belly`: the paler belly
- `dark`: the snout and flipper tips
- `eye`: eyes
