# 000215 · Joshua Tree · voxel brief

*Yucca brevifolia* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#6A8A3A` | the spiky green leaf tufts |
| `trunk` | `#8A7258` | the shaggy brown trunk |
| `dry` | `#C9AE5A` | the dry yellow-brown skirt |
| `bloom` | `#F2EFD0` | the cream flower buds |

Background (not modelled): `#EBC5F3` (orchid): OKLCH lightness 0.87, chroma 0.074, hue 320.4: The orchid is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 7.0 m (height 5–10 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: quirky, tough and spiky; no face: flora has none.
- Pose: Standing with the arms reaching up and the spiky tufts bristling, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the trunk: one thick block standing on z = 0, about 40 % of the height |
| trunk_1 | the upper trunk, a block on `body`, so the tree can lean |
| head | the crown: one or two big blocks (a stepped pyramid at most), wider than the trunk, the colours painted in flat bands |
| arm_l | a big branch or two, as blocks from the trunk (arm_r by the mirror), optional |

## Recognisable features (in order of importance)

1. shaggy trunk
2. twisting upturned branches
3. spiky leaf tufts
4. dry skirt of old leaves
5. creamy flower buds

## Colour map

- `leaf`: the spiky green leaf tufts
- `trunk`: the shaggy brown trunk
- `dry`: the dry yellow-brown skirt
- `bloom`: the cream flower buds
