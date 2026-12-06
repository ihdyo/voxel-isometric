# 000186 · Ocean Sunfish · voxel brief

*Mola mola* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#9AA3AE` | the silver-grey body |
| `fin` | `#6F7983` | the darker tall fins |
| `mouth` | `#E4C9B8` | the small pale mouth |
| `eye` | `#1F1F22` | the eyes |

Background (not modelled): `#FEC3C2` (rose pink): OKLCH lightness 0.87, chroma 0.068, hue 19.7: The rose pink is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 34–46 voxels (target 40) from the real size 2.5 m (fin tip to fin tip about 2.5 m, longer than its body; posed on its side the height is the longest side). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: sleepy, round and unbothered.
- Pose: Swimming upright with the tall fins stretched and the small mouth open, the eye turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`. Options: `{"tail_side": 1}`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, flipper_l, tail, tail_tip, flukes.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a deep box, the main mass (a dorsal fin is part of it, a block on its top) |
| head | a box at the front with the mouth painted flat |
| flipper_l | pectoral fins: flat slabs out from the sides, mirrored |
| tail, tail_tip, flukes | the tail narrows then ends in a tail fin (`flukes`), vertical, so the tail sweeps side to side |
| this animal | the fish is a tall disc: the dorsal and anal fins are big blocks on its top and bottom; the rear end is a frilled `tail` block, not a tail fin |

## Recognisable features (in order of importance)

1. round flat body like a swimming head
2. tall pointed fins top and bottom
3. small beak-like mouth
4. frilly rounded back end
5. big gentle eye

## Colour map

- `body`: the silver-grey body
- `fin`: the darker tall fins
- `mouth`: the small pale mouth
- `eye`: the eyes
