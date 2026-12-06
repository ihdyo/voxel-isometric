# 000252 · Zebra Haworthia · voxel brief

*Haworthiopsis attenuata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#2E6A4A` | the dark green pointed leaves |
| `band` | `#F2F0E8` | the raised white pearl bands |
| `light` | `#5AA06A` | the lit leaf tips |
| `tip` | `#8AB890` | the pale leaf tips |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.12 m (height 10–15 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: neat, striped and quiet; no face: flora has none.
- Pose: Sitting as a tight rosette with the stripes facing the camera.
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

1. tight rosette of pointed leaves
2. white pearly stripes
3. dark green leaves
4. small shape
5. stiff upright leaf tips

## Colour map

- `leaf`: the dark green pointed leaves
- `band`: the raised white pearl bands
- `light`: the lit leaf tips
- `tip`: the pale leaf tips
