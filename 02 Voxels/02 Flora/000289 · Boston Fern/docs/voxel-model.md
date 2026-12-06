# 000289 · Boston Fern · voxel brief

*Nephrolepis exaltata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `frond` | `#4F9A4A` | the long arching feathery fronds |
| `light` | `#8AC25A` | the lighter new fronds |
| `dark` | `#2E6A3A` | the dark shaded fronds |
| `stem` | `#7A6A4A` | the brown frond stalks |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the frond colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 22–30 voxels (target 26) from the real size 0.8 m (height 0.5–1 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: lush, soft and fountain-like; no face: flora has none.
- Pose: Standing as a fountain of arching fronds, tipped toward the camera.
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

1. long arching feathery fronds
2. many narrow leaflets
3. fountain shape
4. lighter new fronds
5. brown frond stalks

## Colour map

- `frond`: the long arching feathery fronds
- `light`: the lighter new fronds
- `dark`: the dark shaded fronds
- `stem`: the brown frond stalks
