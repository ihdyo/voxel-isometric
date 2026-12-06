# 000273 · Moth Orchid · voxel brief

*Phalaenopsis amabilis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3E8A4A` | the broad glossy green leaves |
| `bloom` | `#F7F2F5` | the wide white petals |
| `lip` | `#E8509A` | the pink-magenta lip |
| `centre` | `#F2C230` | the yellow centre |

Background (not modelled): `#DBD89E` (butter yellow): OKLCH lightness 0.871, chroma 0.076, hue 105.4: The butter yellow is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 20–26 voxels (target 23) from the real size 0.6 m (height 30–90 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: elegant, calm and glossy; no face: flora has none.
- Pose: Standing with the arching stem of flowers open toward the camera.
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

1. big flat white flowers
2. pink-yellow lip
3. broad glossy green leaves
4. arching stem
5. thick roots

## Colour map

- `leaf`: the broad glossy green leaves
- `bloom`: the wide white petals
- `lip`: the pink-magenta lip
- `centre`: the yellow centre
