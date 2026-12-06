# 000298 · Pampas Grass · voxel brief

*Cortaderia selloana* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#8AA878` | the long arching blue-green leaves |
| `plume` | `#F2EEE6` | the huge silvery-white plumes |
| `stalk` | `#C9B87A` | the tall pale stalks |
| `dark` | `#5A7A58` | the shaded leaf bases |

Background (not modelled): `#FBC1DB` (blush): OKLCH lightness 0.87, chroma 0.074, hue 350.1: The blush is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 34–46 voxels (target 40) from the real size 2.5 m (height 2–3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: fluffy, tall and breezy; no face: flora has none.
- Pose: Standing as a big clump with the plumes swaying toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, tail, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the clump: a wide low block, or a stack of stems as blocks on z = 0 |
| wing_l | blades or leaves as flat slabs, leaning out (mirror to `wing_r`) |
| head, tail | the plume or the seed head on the top; a drooping blade as `tail` |

## Recognisable features (in order of importance)

1. huge fluffy silvery plumes
2. long arching blue-green leaves
3. tall pale stalks
4. big round clump
5. sharp leaf edges

## Colour map

- `leaf`: the long arching blue-green leaves
- `plume`: the huge silvery-white plumes
- `stalk`: the tall pale stalks
- `dark`: the shaded leaf bases
