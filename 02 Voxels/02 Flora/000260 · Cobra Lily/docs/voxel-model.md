# 000260 · Cobra Lily · voxel brief

*Darlingtonia californica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `tube` | `#6AAA4A` | the green hooded tubes |
| `tongue` | `#B8362A` | the forked red-purple tongue |
| `hood` | `#9AC25A` | the lighter hood with windows |
| `dark` | `#3E7A3A` | the shaded tube sides |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the tube colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 20–26 voxels (target 23) from the real size 0.6 m (height 30–100 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sly, upright and hooded; no face: flora has none.
- Pose: Standing with the cobra hoods raised and the forked tongue showing, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the base: a short thick block on z = 0 |
| neck | the stem or the pitcher's tube |
| head | the trap, the pitcher or the flower: a hinged block with the teeth or the rim painted flat |
| wing_l | leaves as flat slabs (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. upright twisting tubes
2. hood like a cobra's head
3. forked red-purple tongue
4. pale windows in the hood
5. green cluster

## Colour map

- `tube`: the green hooded tubes
- `tongue`: the forked red-purple tongue
- `hood`: the lighter hood with windows
- `dark`: the shaded tube sides
