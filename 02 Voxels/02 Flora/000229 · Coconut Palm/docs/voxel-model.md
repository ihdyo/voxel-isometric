# 000229 · Coconut Palm · voxel brief

*Cocos nucifera* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `frond` | `#4A9A4A` | the long feathery fronds |
| `trunk` | `#A08A6A` | the slim ringed grey-brown trunk |
| `nut` | `#6A4A2A` | the brown coconuts |
| `green` | `#8AC25A` | the young green coconuts |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the frond colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 20.0 m (height 15–30 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: breezy, relaxed and sunny; no face: flora has none.
- Pose: Standing with the trunk curved and the fronds swaying, tipped toward the camera.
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

1. slim curved ringed trunk
2. long feathery fronds
3. cluster of coconuts
4. crown at the top
5. swaying shape

## Colour map

- `frond`: the long feathery fronds
- `trunk`: the slim ringed grey-brown trunk
- `nut`: the brown coconuts
- `green`: the young green coconuts
