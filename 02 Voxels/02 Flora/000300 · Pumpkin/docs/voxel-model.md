# 000300 · Pumpkin · voxel brief

*Cucurbita pepo* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pumpkin` | `#F28A1A` | the round ribbed orange pumpkin |
| `leaf` | `#4F8A3A` | the big lobed green leaves |
| `stem` | `#7A8A3A` | the curly green stem |
| `bloom` | `#F7C42A` | the yellow trumpet flowers |

Background (not modelled): `#B5D8FE` (cornflower): OKLCH lightness 0.87, chroma 0.065, hue 250.7: The cornflower is the complement of the pumpkin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–22 voxels (target 19) from the real size 0.4 m (fruit diameter about 0.3–0.4 m; vine 3–6 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: round, orange and cosy; no face: flora has none.
- Pose: Sitting with the big orange pumpkin and the curly stem, the vine leaves behind, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the fruit: one big ribbed or round block sitting on z = 0 |
| neck | the stem: a short thick block on the top |
| head | the cap or the curl on the stem, optional |
| wing_l | big flat leaves out to the sides (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. round ribbed orange pumpkin
2. curly green stem
3. big lobed leaves
4. yellow trumpet flowers
5. creeping vine

## Colour map

- `pumpkin`: the round ribbed orange pumpkin
- `leaf`: the big lobed green leaves
- `stem`: the curly green stem
- `bloom`: the yellow trumpet flowers
