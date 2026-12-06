# 000275 · Daffodil · voxel brief

*Narcissus pseudonarcissus* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#F7D020` | the yellow petals and trumpet |
| `stem` | `#5AAA4A` | the slim green stem and leaves |
| `trumpet` | `#F2A22A` | the deeper orange trumpet rim |
| `dark` | `#3E7A3A` | the shaded leaf edges |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–21 voxels (target 18) from the real size 0.35 m (height 20–50 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: cheerful, bright and bold; no face: flora has none.
- Pose: Standing with the yellow trumpet turned toward the camera and the long leaves beside.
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

1. ruffled yellow trumpet
2. six yellow petals
3. slim green stem
4. long flat leaves
5. upright shape

## Colour map

- `bloom`: the yellow petals and trumpet
- `stem`: the slim green stem and leaves
- `trumpet`: the deeper orange trumpet rim
- `dark`: the shaded leaf edges
