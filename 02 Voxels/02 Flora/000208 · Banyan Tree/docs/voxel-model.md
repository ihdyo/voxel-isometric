# 000208 · Banyan Tree · voxel brief

*Ficus benghalensis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3F8A4A` | the dense green crown |
| `root` | `#9A7A58` | the pillar-like aerial roots |
| `bark` | `#7A6552` | the grey-brown trunk |
| `fruit` | `#D8503A` | the small red figs |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 25.0 m (height 20–30 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: wise, wide and welcoming; no face: flora has none.
- Pose: Standing with the wide crown spread out and thick aerial roots hanging, the trunk leaning slightly to the camera.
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

1. wide flat crown
2. thick hanging aerial roots
3. pillar-like extra trunks
4. large oval leathery leaves
5. small red figs

## Colour map

- `leaf`: the dense green crown
- `root`: the pillar-like aerial roots
- `bark`: the grey-brown trunk
- `fruit`: the small red figs
