# 000214 · Dragon Blood Tree · voxel brief

*Dracaena cinnabari* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#5E8A4A` | the dense umbrella of sword leaves |
| `trunk` | `#9A8A7A` | the grey thick trunk |
| `red` | `#A6322A` | the dark red resin |
| `dry` | `#B8A058` | the dry yellow leaf tips |

Background (not modelled): `#FDC5B7` (coral): OKLCH lightness 0.87, chroma 0.067, hue 34.4: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 9.0 m (height 8–10 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: odd, proud and ancient; no face: flora has none.
- Pose: Standing with the umbrella crown wide and the branches reaching up, tipped toward the camera.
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

1. umbrella-shaped crown
2. upturned forked branches
3. stiff sword-shaped leaves
4. thick grey trunk
5. dark red resin

## Colour map

- `leaf`: the dense umbrella of sword leaves
- `trunk`: the grey thick trunk
- `red`: the dark red resin
- `dry`: the dry yellow leaf tips
