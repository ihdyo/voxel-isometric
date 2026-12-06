# 000183 · American Bullfrog · voxel brief

*Lithobates catesbeianus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#5F8A3C` | the green back and head |
| `belly` | `#E8E4B8` | the pale yellow-white belly |
| `dark` | `#3A5A24` | the dark patches |
| `eye` | `#C9A227` | the golden eyes |

Background (not modelled): `#FBC1DB` (blush): OKLCH lightness 0.87, chroma 0.074, hue 350.1: The blush is the complement of the skin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.2 m (head-and-body 9–15 cm; legs stretched about 0.4 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `hopper` (pose, idle, hop).

## Personality, pose and expression

- Personality: loud, laid-back and bold.
- Pose: Crouched on the bank with the throat puffed and the head turned to the camera, one front foot lifted.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): head, body, leg_fl, leg_hl, shin_hl.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a squat box, as wide as long |
| head | a wide flat box with the eyes on its top (B4: frog) |
| leg_fl | short arms in one piece, no elbow, on the chest |
| leg_hl, shin_hl | two flat boards hinged like a clapperboard, inset in the flanks |

## Recognisable features (in order of importance)

1. big round eardrum behind each eye
2. green mottled skin
3. wide mouth
4. big bulging eyes
5. long webbed hind legs

## Colour map

- `skin`: the green back and head
- `belly`: the pale yellow-white belly
- `dark`: the dark patches
- `eye`: the golden eyes
