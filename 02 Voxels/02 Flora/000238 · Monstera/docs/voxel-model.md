# 000238 · Monstera · voxel brief

*Monstera deliciosa* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#2E7A3E` | the glossy dark green leaves |
| `stem` | `#7AA04A` | the light green stems |
| `root` | `#8A6A48` | the brown aerial roots |
| `light` | `#5AB05A` | the lit leaf parts |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 26–34 voxels (target 30) from the real size 1.2 m (height of a potted plant about 1.2 m; in the wild it climbs up to 20 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: lush, bold and cool; no face: flora has none.
- Pose: Standing with the big split leaves spread and tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, mane, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the main mass: a wide low block on z = 0 |
| head | the flowers, the fruit or the crown on the top, painted as flat colour patches |
| mane | a tuft of foliage as a block, optional |
| arm_l | side shoots, optional |

## Recognisable features (in order of importance)

1. huge heart-shaped leaves
2. deep splits and oval holes
3. thick stems
4. brown aerial roots
5. glossy dark green colour

## Colour map

- `leaf`: the glossy dark green leaves
- `stem`: the light green stems
- `root`: the brown aerial roots
- `light`: the lit leaf parts
