# 000234 · Traveller's Palm · voxel brief

*Ravenala madagascariensis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4DA05A` | the giant paddle-shaped leaves |
| `trunk` | `#9A8A6A` | the slim grey-brown trunk |
| `stem` | `#8AC25A` | the pale green leaf stalks |
| `dark` | `#2E6A3A` | the shaded leaf undersides |

Background (not modelled): `#FDC2CA` (rose pink): OKLCH lightness 0.869, chroma 0.068, hue 9.5: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 12.0 m (height 10–15 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: flat, elegant and fan-shaped; no face: flora has none.
- Pose: Standing with the fan of leaves open toward the camera in one flat plane.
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

1. flat fan of paddle leaves
2. slim trunk
3. banana-like leaf blades
4. long pale leaf stalks
5. symmetrical shape

## Colour map

- `leaf`: the giant paddle-shaped leaves
- `trunk`: the slim grey-brown trunk
- `stem`: the pale green leaf stalks
- `dark`: the shaded leaf undersides
