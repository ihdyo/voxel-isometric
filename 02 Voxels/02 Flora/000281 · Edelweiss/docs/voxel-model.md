# 000281 · Edelweiss · voxel brief

*Leontopodium nivale* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#8AA888` | the woolly grey-green leaves |
| `bloom` | `#F2F0E6` | the white felt-like star bracts |
| `centre` | `#E8D870` | the tiny yellow flower heads |
| `stem` | `#7A9A78` | the woolly stem |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.12 m (height 5–20 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: small, woolly and tough; no face: flora has none.
- Pose: Standing with the white star turned toward the camera and the woolly leaves around it.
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

1. white star-shaped woolly bracts
2. tiny yellow flower heads
3. grey-green woolly leaves
4. small low shape
5. felt-like texture

## Colour map

- `leaf`: the woolly grey-green leaves
- `bloom`: the white felt-like star bracts
- `centre`: the tiny yellow flower heads
- `stem`: the woolly stem
