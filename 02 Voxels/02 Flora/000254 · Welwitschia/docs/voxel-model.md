# 000254 · Welwitschia · voxel brief

*Welwitschia mirabilis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#6A7A3A` | the two long strap-like leaves |
| `stump` | `#7A6A58` | the low woody stump |
| `cone` | `#D9502A` | the red-orange cones |
| `dry` | `#B8A060` | the dry yellow leaf ends |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 26–34 voxels (target 30) from the real size 1.2 m (height of the stump about 1 m; leaves up to 4 m long). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: ancient, strange and tough; no face: flora has none.
- Pose: Sitting with the two strap leaves sprawled in ribbons and the cones lifted, tipped toward the camera.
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

1. two giant strap-like leaves
2. torn into ribbons
3. low woody stump
4. red-orange cones
5. ground-hugging shape

## Colour map

- `leaf`: the two long strap-like leaves
- `stump`: the low woody stump
- `cone`: the red-orange cones
- `dry`: the dry yellow leaf ends
