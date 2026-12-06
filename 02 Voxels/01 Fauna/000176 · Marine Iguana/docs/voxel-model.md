# 000176 · Marine Iguana · voxel brief

*Amblyrhynchus cristatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#4A4E54` | the dark grey body |
| `crest` | `#2A2D32` | the spiny crest and tail |
| `salt` | `#E8E6DE` | the white salt crust on the head |
| `patch` | `#C9503A` | the red patches (breeding males) |

Background (not modelled): `#98E4E4` (reef aqua): OKLCH lightness 0.87, chroma 0.075, hue 195.9: The aqua of shallow reef water; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 24–32 voxels (target 28) from the real size 1.0 m (total length 0.6–1.3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: chill, stubborn and salty.
- Pose: Perched on a rock edge, the head raised and turned to the camera, the crest standing, one front foot lifted.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, jaw, tongue, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low box held off the ground on bowed legs |
| head | a big wedge-like box at the front; crests, frills and horns of the brief are blocks on it |
| leg_fl, leg_hl | stubby bowed legs out from the flanks, 2 × 2 or 3 × 3, feet flat on z = 0 |
| tail, tail_tip | a long tapering tail as two blocks |
| tongue | a thin forked block on the head, optional |

## Recognisable features (in order of importance)

1. dark grey spiky crest
2. blunt, flat face
3. white salt crust on the head
4. long flat swimming tail
5. clawed toes for gripping rocks

## Colour map

- `skin`: the dark grey body
- `crest`: the spiny crest and tail
- `salt`: the white salt crust on the head
- `patch`: the red patches (breeding males)
