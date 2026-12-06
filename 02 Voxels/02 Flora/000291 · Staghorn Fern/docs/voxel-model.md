# 000291 · Staghorn Fern · voxel brief

*Platycerium bifurcatum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `frond` | `#6AAA5A` | the antler-shaped forked fronds |
| `shield` | `#9A7A4A` | the brown round shield fronds |
| `dark` | `#3E7A3A` | the shaded frond sides |
| `light` | `#A8C878` | the pale fuzzy frond tips |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the frond colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 20–28 voxels (target 24) from the real size 0.7 m (height 50–90 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: odd, antlered and calm; no face: flora has none.
- Pose: Hanging with the antler fronds spread and the shield fronds round behind, tipped toward the camera.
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

1. antler-shaped forked fronds
2. round flat shield fronds
3. growing on a branch
4. green and brown colours
5. pale fuzzy tips

## Colour map

- `frond`: the antler-shaped forked fronds
- `shield`: the brown round shield fronds
- `dark`: the shaded frond sides
- `light`: the pale fuzzy frond tips
