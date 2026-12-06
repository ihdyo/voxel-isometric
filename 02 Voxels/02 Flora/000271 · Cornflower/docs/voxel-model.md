# 000271 · Cornflower · voxel brief

*Centaurea cyanus* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#3A6AD8` | the bright blue frilly petals |
| `stem` | `#7AA068` | the slim grey-green stem and leaves |
| `centre` | `#8A3AB0` | the purple-pink centre |
| `bud` | `#9AB080` | the green bud scales |

Background (not modelled): `#F7CBA1` (apricot): OKLCH lightness 0.87, chroma 0.074, hue 65.3: The apricot is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 20–26 voxels (target 23) from the real size 0.6 m (height 30–90 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: bright, slim and cheerful; no face: flora has none.
- Pose: Standing with the blue flower head turned to the camera and the stem slightly bent.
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

1. bright blue frilly petals
2. slim grey-green stem
3. narrow leaves
4. ring of trumpet-shaped petals
5. round flower head

## Colour map

- `bloom`: the bright blue frilly petals
- `stem`: the slim grey-green stem and leaves
- `centre`: the purple-pink centre
- `bud`: the green bud scales
