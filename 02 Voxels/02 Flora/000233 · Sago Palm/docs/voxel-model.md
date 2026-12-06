# 000233 · Sago Palm · voxel brief

*Cycas revoluta* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `frond` | `#2E7A3A` | the glossy dark green fronds |
| `trunk` | `#6A5A48` | the thick shaggy trunk |
| `seed` | `#E8742A` | the orange seeds |
| `new` | `#8AC25A` | the new light green fronds |

Background (not modelled): `#FEC3C2` (rose pink): OKLCH lightness 0.87, chroma 0.068, hue 19.7: The rose pink is the complement of the frond colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 31–43 voxels (target 37) from the real size 2.0 m (height 1–3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: stiff, ancient and proud; no face: flora has none.
- Pose: Standing with the stiff fronds fanned and the crown tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the trunk: a slim tall block (2 × 2 or 3 × 3) on z = 0, with ring bands painted |
| trunk_1 | the upper trunk, so the palm can lean |
| head | the crown: a block at the top with the fruit or the heart |
| wing_l | the fronds: flat slabs out from the top (mirror to `wing_r`), a few long ones, drooping at the tips |

## Recognisable features (in order of importance)

1. thick shaggy trunk
2. crown of stiff glossy fronds
3. fronds curled back at the edges
4. new light green fronds in the middle
5. orange seeds

## Colour map

- `frond`: the glossy dark green fronds
- `trunk`: the thick shaggy trunk
- `seed`: the orange seeds
- `new`: the new light green fronds
