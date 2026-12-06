# 000239 · Pineapple · voxel brief

*Ananas comosus* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fruit` | `#E8B02A` | the golden pineapple skin |
| `leaf` | `#4F8A3A` | the stiff spiky green leaves |
| `crown` | `#6AAA3A` | the green crown on the fruit |
| `dark` | `#9A6A2A` | the brown diamond edges |

Background (not modelled): `#B5D8FE` (cornflower): OKLCH lightness 0.87, chroma 0.065, hue 250.7: The cornflower is the complement of the fruit colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 24–32 voxels (target 28) from the real size 1.0 m (height 1–1.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: spiky, sweet and sunny; no face: flora has none.
- Pose: Standing with the fruit and the spiky crown tipped toward the camera, the leaves splayed.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the fruit: one big ribbed or round block sitting on z = 0 |
| neck | the stem: a short thick block on the top |
| head | the cap or the curl on the stem, optional |
| wing_l | big flat leaves out to the sides (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. diamond-patterned golden skin
2. leafy crown on top
3. stiff spiky green leaves
4. oval fruit
5. low rosette shape

## Colour map

- `fruit`: the golden pineapple skin
- `leaf`: the stiff spiky green leaves
- `crown`: the green crown on the fruit
- `dark`: the brown diamond edges
