# 000172 · Bearded Dragon · voxel brief

*Pogona vitticeps* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#C9A06A` | the sandy-tan body |
| `spike` | `#8A6A42` | the spiky beard and side spikes |
| `belly` | `#F2E2C0` | the pale belly |
| `eye` | `#6A4A2A` | the eyes |

Background (not modelled): `#A2DEFD` (cornflower): OKLCH lightness 0.87, chroma 0.075, hue 231.2: The cornflower is the complement of the skin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 18–24 voxels (target 21) from the real size 0.5 m (total length 40–60 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: chill, bold and a bit grumpy.
- Pose: Standing with the head raised and the spiky beard puffed, one front arm waving, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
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

1. spiky beard under the chin
2. broad triangular head
3. sandy tan scales
4. row of side spikes
5. long tapering tail

## Colour map

- `skin`: the sandy-tan body
- `spike`: the spiky beard and side spikes
- `belly`: the pale belly
- `eye`: the eyes
