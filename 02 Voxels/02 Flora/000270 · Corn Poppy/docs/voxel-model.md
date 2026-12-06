# 000270 · Corn Poppy · voxel brief

*Papaver rhoeas* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#E0302A` | the silky scarlet petals |
| `stem` | `#6AAA4A` | the thin hairy green stem and leaves |
| `centre` | `#2A1E1E` | the dark centre |
| `bud` | `#8A9A4A` | the nodding hairy bud |

Background (not modelled): `#9BE5DB` (aqua): OKLCH lightness 0.871, chroma 0.075, hue 185.3: The aqua is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 18–24 voxels (target 21) from the real size 0.5 m (height 30–70 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: delicate, bright and brave; no face: flora has none.
- Pose: Standing with the red bowl-shaped flower open toward the camera and the stem slightly curved.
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

1. four silky scarlet petals
2. dark centre
3. thin hairy stem
4. lobed green leaves
5. nodding bud

## Colour map

- `bloom`: the silky scarlet petals
- `stem`: the thin hairy green stem and leaves
- `centre`: the dark centre
- `bud`: the nodding hairy bud
