# 000279 · Bird of Paradise · voxel brief

*Strelitzia reginae* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4DA05A` | the big paddle-shaped leaves |
| `bloom` | `#F28A1A` | the bright orange crest petals |
| `blue` | `#3A5AD6` | the blue tongue petals |
| `bract` | `#8A9A4A` | the green boat-shaped base |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 28–38 voxels (target 33) from the real size 1.5 m (height 1–2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: bold, bright and exotic; no face: flora has none.
- Pose: Standing with the crested flower turned toward the camera and the big leaves spread.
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

1. orange and blue crest like a bird's head
2. green boat-shaped base
3. big paddle-shaped leaves
4. tall stalk
5. bold colours

## Colour map

- `leaf`: the big paddle-shaped leaves
- `bloom`: the bright orange crest petals
- `blue`: the blue tongue petals
- `bract`: the green boat-shaped base
