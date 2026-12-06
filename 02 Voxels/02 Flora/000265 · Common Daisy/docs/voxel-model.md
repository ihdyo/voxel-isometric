# 000265 · Common Daisy · voxel brief

*Bellis perennis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `stem` | `#5AAA4A` | the green stem and leaf rosette |
| `petal` | `#F7F5EE` | the white petals |
| `centre` | `#F2C82A` | the yellow centre |
| `tip` | `#E8A0B8` | the pink petal tips |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the stem colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.08 m (height 5–10 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: small, sweet and easy; no face: flora has none.
- Pose: Standing with the flower head turned to the camera and the leaves spread flat.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stem: a thick block on z = 0 (thicker than real, like a toy) |
| neck | the upper stem under the flower, so the flower can nod |
| head | the flower: a flat disc of petals as one or two blocks, with a centre colour painted flat, turned to the camera |
| wing_l | the leaves: one or two flat slabs from the stem (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. flat white petals with pink tips
2. yellow centre
3. green leaf rosette
4. short stem
5. small round shape

## Colour map

- `stem`: the green stem and leaf rosette
- `petal`: the white petals
- `centre`: the yellow centre
- `tip`: the pink petal tips
