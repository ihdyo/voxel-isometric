# 000290 · Soft Tree Fern · voxel brief

*Dicksonia antarctica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `frond` | `#4F9A4A` | the long arching feathery fronds |
| `trunk` | `#8A6A4A` | the shaggy brown fibrous trunk |
| `new` | `#9AC25A` | the new curled fiddleheads |
| `dark` | `#2E6A3A` | the shaded fronds |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the frond colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 45–56 voxels (target 53) from the real size 5.0 m (height 3–15 m; a young plant about 5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: soft, ancient and shady; no face: flora has none.
- Pose: Standing with the shaggy trunk and the crown of fronds arching, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the trunk or the crown base: a block on z = 0 |
| trunk_1 | the upper trunk (a tree fern) or a stem |
| head | the heart of the crown |
| wing_l | the fronds: flat slabs arching out (mirror to `wing_r`), a few long ones |

## Recognisable features (in order of importance)

1. shaggy fibrous trunk
2. crown of long feathery fronds
3. curled fiddleheads
4. tree-like shape
5. arching fronds

## Colour map

- `frond`: the long arching feathery fronds
- `trunk`: the shaggy brown fibrous trunk
- `new`: the new curled fiddleheads
- `dark`: the shaded fronds
