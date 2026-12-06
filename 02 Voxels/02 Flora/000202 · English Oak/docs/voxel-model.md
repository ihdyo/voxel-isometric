# 000202 · English Oak · voxel brief

*Quercus robur* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4F8A3A` | the green crown |
| `bark` | `#6B4A30` | the thick furrowed trunk |
| `acorn` | `#B8873A` | the acorns |
| `light` | `#7FB35A` | the lit leaf patches |

Background (not modelled): `#FEC5B1` (coral): OKLCH lightness 0.869, chroma 0.071, hue 40.2: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 25.0 m (height of a mature tree, typically 20–40 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sturdy, patient and old; no face: flora has none.
- Pose: Standing tall with the crown leaning slightly to the camera, a few acorns showing in the leaves.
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

1. broad dome-shaped crown
2. thick furrowed trunk
3. lobed green leaves
4. acorns in little caps
5. wide twisting branches

## Colour map

- `leaf`: the green crown
- `bark`: the thick furrowed trunk
- `acorn`: the acorns
- `light`: the lit leaf patches
