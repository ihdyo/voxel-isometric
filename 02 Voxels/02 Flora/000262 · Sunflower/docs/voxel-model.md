# 000262 · Sunflower · voxel brief

*Helianthus annuus* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `petal` | `#F7C41F` | the golden-yellow petals |
| `centre` | `#5A3A22` | the dark brown seed centre |
| `stem` | `#4F9A3A` | the thick green stem and leaves |
| `dark` | `#8A5A22` | the orange-brown ring around the centre |

Background (not modelled): `#B5D8FE` (cornflower): OKLCH lightness 0.87, chroma 0.065, hue 250.7: The cornflower is the complement of the petal colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 31–43 voxels (target 37) from the real size 2.0 m (height 1.5–3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sunny, tall and cheerful; no face: flora has none.
- Pose: Standing with the big flower head turned to the camera.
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

1. huge flower head with golden petals
2. dark brown seed centre
3. thick green stem
4. big heart-shaped leaves
5. tall straight shape

## Colour map

- `petal`: the golden-yellow petals
- `centre`: the dark brown seed centre
- `stem`: the thick green stem and leaves
- `dark`: the orange-brown ring around the centre
