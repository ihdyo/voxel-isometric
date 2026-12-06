# 000277 · Foxglove · voxel brief

*Digitalis purpurea* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#C94A9A` | the pink-purple tubular bells |
| `leaf` | `#6AA060` | the soft wrinkled green leaves |
| `spot` | `#6A2A5A` | the dark spots inside the bells |
| `stem` | `#7AAA6A` | the tall green stem |

Background (not modelled): `#C4DFAB` (lime): OKLCH lightness 0.871, chroma 0.075, hue 130.2: The lime is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 28–38 voxels (target 33) from the real size 1.5 m (height 1–2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: tall, speckled and dramatic; no face: flora has none.
- Pose: Standing tall with the spire of bells hanging toward the camera.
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

1. tall spire of pink-purple bells
2. dark spots inside the bells
3. rosette of soft leaves
4. tall green stem
5. tubular flowers

## Colour map

- `bloom`: the pink-purple tubular bells
- `leaf`: the soft wrinkled green leaves
- `spot`: the dark spots inside the bells
- `stem`: the tall green stem
