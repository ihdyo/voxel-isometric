# 000249 · Aloe Vera · voxel brief

*Aloe vera* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#5AA050` | the thick pointed green leaves |
| `tooth` | `#E8E0B0` | the small pale teeth |
| `bloom` | `#F2A22A` | the yellow-orange flowers |
| `stem` | `#8AB060` | the pale flower stalk |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 22–30 voxels (target 26) from the real size 0.8 m (height 50–100 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: calm, soothing and fresh; no face: flora has none.
- Pose: Standing with the leaves fanned and the flower spike rising, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stem or the heart: a short thick block on z = 0 |
| wing_l | the leaves: a ring of broad flat slabs out and up from the body (mirror to `wing_r`; two pairs, one higher), the tips and edges painted flat |
| head | the flower spike, the bud or the heart on the top, optional |

## Recognisable features (in order of importance)

1. rosette of thick pointed leaves
2. toothed edges
3. tall flower spike
4. tubular yellow-orange flowers
5. water-filled leaves

## Colour map

- `leaf`: the thick pointed green leaves
- `tooth`: the small pale teeth
- `bloom`: the yellow-orange flowers
- `stem`: the pale flower stalk
