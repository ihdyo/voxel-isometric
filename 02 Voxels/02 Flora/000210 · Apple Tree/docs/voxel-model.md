# 000210 · Apple Tree · voxel brief

*Malus domestica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#5E9A3A` | the green leaves |
| `apple` | `#D8362A` | the red apples |
| `bark` | `#6A5240` | the short rough trunk |
| `bloom` | `#F7D5DC` | the pink-white blossoms |

Background (not modelled): `#EBC5F3` (orchid): OKLCH lightness 0.87, chroma 0.074, hue 320.4: The orchid is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 45–56 voxels (target 53) from the real size 5.0 m (height 3–6 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: friendly, round and generous; no face: flora has none.
- Pose: Standing with the crown round and the apples hanging, the crown tipped toward the camera.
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

1. round leafy crown
2. glossy red apples
3. short rough trunk
4. oval green leaves
5. pink-white blossoms

## Colour map

- `leaf`: the green leaves
- `apple`: the red apples
- `bark`: the short rough trunk
- `bloom`: the pink-white blossoms
