# 000251 · Hens-and-chicks · voxel brief

*Sempervivum tectorum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#6AAA6A` | the green leaves |
| `tip` | `#A8456A` | the reddish-purple leaf tips |
| `pup` | `#8AC27A` | the lighter baby rosettes |
| `stone` | `#8A8A88` | the grey stone |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.1 m (height 5–10 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: cosy, small and busy; no face: flora has none.
- Pose: Sitting as a tight rosette with the baby rosettes around it, tipped toward the camera.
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
2. reddish-purple leaf tips
3. baby rosettes around the base
4. short runners
5. low shape

## Colour map

- `leaf`: the green leaves
- `tip`: the reddish-purple leaf tips
- `pup`: the lighter baby rosettes
- `stone`: the grey stone
