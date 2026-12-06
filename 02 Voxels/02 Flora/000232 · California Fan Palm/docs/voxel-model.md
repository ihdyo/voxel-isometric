# 000232 · California Fan Palm · voxel brief

*Washingtonia filifera* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `frond` | `#6A9A4A` | the fan-shaped green leaves |
| `trunk` | `#9A8A7A` | the thick grey trunk |
| `skirt` | `#B8924A` | the shaggy skirt of dead fronds |
| `dark` | `#5A4A3A` | the shaded skirt |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the frond colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 15.0 m (height 12–18 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: shaggy, relaxed and tall; no face: flora has none.
- Pose: Standing with the shaggy skirt hanging and the crown tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the trunk: a slim tall block (2 × 2 or 3 × 3) on z = 0, with ring bands painted |
| trunk_1 | the upper trunk, so the palm can lean |
| head | the crown: a block at the top with the fruit or the heart |
| wing_l | the fronds: flat slabs out from the top (mirror to `wing_r`), a few long ones, drooping at the tips |

## Recognisable features (in order of importance)

1. shaggy skirt of dead fronds
2. large fan-shaped leaves
3. thick grey trunk
4. crown at the top
5. threads along the leaf edges

## Colour map

- `frond`: the fan-shaped green leaves
- `trunk`: the thick grey trunk
- `skirt`: the shaggy skirt of dead fronds
- `dark`: the shaded skirt
