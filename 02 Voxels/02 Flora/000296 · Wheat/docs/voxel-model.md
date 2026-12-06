# 000296 · Wheat · voxel brief

*Triticum aestivum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `grain` | `#E8B83A` | the golden ears and stalks |
| `leaf` | `#9AB84A` | the narrow green-yellow leaves |
| `whisker` | `#F2D878` | the long pale whiskers |
| `dark` | `#B8862A` | the darker stalk nodes |

Background (not modelled): `#B5D8FE` (cornflower): OKLCH lightness 0.87, chroma 0.065, hue 250.7: The cornflower is the complement of the grain colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 23–31 voxels (target 27) from the real size 0.9 m (height 0.6–1.2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: golden, patient and breezy; no face: flora has none.
- Pose: Standing as a few stalks with the heavy ears nodding toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, tail, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the clump: a wide low block, or a stack of stems as blocks on z = 0 |
| wing_l | blades or leaves as flat slabs, leaning out (mirror to `wing_r`) |
| head, tail | the plume or the seed head on the top; a drooping blade as `tail` |

## Recognisable features (in order of importance)

1. golden stalks
2. heavy ears with whiskers
3. narrow green-yellow leaves
4. slim upright shape
5. nodes along the stalk

## Colour map

- `grain`: the golden ears and stalks
- `leaf`: the narrow green-yellow leaves
- `whisker`: the long pale whiskers
- `dark`: the darker stalk nodes
