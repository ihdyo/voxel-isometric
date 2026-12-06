# 000237 · Wild Strawberry · voxel brief

*Fragaria vesca* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `berry` | `#D8362A` | the red berries |
| `leaf` | `#4F9A3A` | the toothed green leaves |
| `flower` | `#F7F5EC` | the small white flowers |
| `seed` | `#F2D56A` | the tiny yellow seeds |

Background (not modelled): `#9DE5D6` (aqua): OKLCH lightness 0.87, chroma 0.075, hue 180.0: The aqua is the complement of the berry colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.2 m (height about 20 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: small, sweet and juicy; no face: flora has none.
- Pose: Sitting with the berries hanging over the leaves, a white flower open, tipped toward the camera.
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

1. bright red berries with seeds on the skin
2. three-part toothed leaves
3. small white flowers
4. low creeping shape
5. runners

## Colour map

- `berry`: the red berries
- `leaf`: the toothed green leaves
- `flower`: the small white flowers
- `seed`: the tiny yellow seeds
