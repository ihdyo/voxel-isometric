# 000209 · Olive Tree · voxel brief

*Olea europaea* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#8FA070` | the silvery-green leaves |
| `bark` | `#7A6E62` | the twisted grey trunk |
| `olive` | `#5A6A2E` | the green olives |
| `dark` | `#2E2A2A` | the ripe black olives |

Background (not modelled): `#FBC1DB` (blush): OKLCH lightness 0.87, chroma 0.074, hue 350.1: The blush is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 10.0 m (height 8–15 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: calm, sunny and wise; no face: flora has none.
- Pose: Standing with the twisted trunk leaning a little and the crown tipped toward the camera, olives hanging.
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

1. twisted gnarled trunk
2. narrow silvery-green leaves
3. small green and black olives
4. rounded crown
5. rough grey bark

## Colour map

- `leaf`: the silvery-green leaves
- `bark`: the twisted grey trunk
- `olive`: the green olives
- `dark`: the ripe black olives
