# 000175 · Thorny Devil · voxel brief

*Moloch horridus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#C98A4A` | the sandy-orange body |
| `spike` | `#8A5A2A` | the cone-shaped spikes |
| `band` | `#E8C97A` | the pale bands |
| `eye` | `#3A2A1A` | the eyes |

Background (not modelled): `#A9DCFE` (cornflower): OKLCH lightness 0.871, chroma 0.071, hue 237.8: The cornflower is the complement of the skin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.2 m (total length 15–21 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: stubborn, slow and prickly.
- Pose: Walking with a rocking step, one front foot lifted and the spiky head turned to the camera, the fake head hump raised.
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

1. body covered in cone-shaped spikes
2. a fake 'head' hump on the neck
3. sandy orange and brown camouflage
4. small head, round body
5. short legs and curved tail

## Colour map

- `skin`: the sandy-orange body
- `spike`: the cone-shaped spikes
- `band`: the pale bands
- `eye`: the eyes
