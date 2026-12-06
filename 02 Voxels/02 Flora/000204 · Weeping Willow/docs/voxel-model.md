# 000204 · Weeping Willow · voxel brief

*Salix babylonica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#8DB84E` | the long drooping leaf curtains |
| `bark` | `#6A5440` | the short gnarled trunk |
| `twig` | `#C9B05A` | the yellow-green twigs |
| `shade` | `#5E8A3A` | the shaded inner leaves |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 15.0 m (height 10–20 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: dreamy, calm and soft; no face: flora has none.
- Pose: Standing with the long branches hanging down in curtains and swaying toward the camera.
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

1. long drooping branches
2. short gnarled trunk
3. narrow green leaves
4. rounded crown
5. curtain-like shape

## Colour map

- `leaf`: the long drooping leaf curtains
- `bark`: the short gnarled trunk
- `twig`: the yellow-green twigs
- `shade`: the shaded inner leaves
