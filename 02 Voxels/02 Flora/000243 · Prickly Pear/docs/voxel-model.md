# 000243 · Prickly Pear · voxel brief

*Opuntia ficus-indica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pad` | `#5E9A4A` | the flat green pads |
| `fruit` | `#D8365A` | the pink-red fruit |
| `spine` | `#F2E8C8` | the pale spine tufts |
| `bloom` | `#F2B82A` | the yellow flowers |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the pad colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 42–56 voxels (target 49) from the real size 4.0 m (height 3–5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: flat, funny and prickly; no face: flora has none.
- Pose: Standing with the pads stacked and the red fruit on the edges, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the body: a thick block on z = 0, with ribs or spines painted in flat stripes |
| head | the flower or the top: a block on the top of the body |
| arm_l | pads, arms or pups: blocks from the body (mirror to `arm_r`), optional |

## Recognisable features (in order of importance)

1. flat oval green pads
2. stacked branching shape
3. small spine tufts
4. pink-red fruit on the edges
5. yellow flowers

## Colour map

- `pad`: the flat green pads
- `fruit`: the pink-red fruit
- `spine`: the pale spine tufts
- `bloom`: the yellow flowers
