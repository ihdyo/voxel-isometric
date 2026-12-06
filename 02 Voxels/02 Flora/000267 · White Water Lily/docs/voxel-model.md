# 000267 · White Water Lily · voxel brief

*Nymphaea alba* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pad` | `#4F9A5A` | the round glossy green pads |
| `bloom` | `#F7F5EE` | the white pointed petals |
| `centre` | `#F2C82A` | the golden centre |
| `water` | `#8AB8C8` | the water around it |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the pad colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–22 voxels (target 19) from the real size 0.4 m (leaf diameter about 30 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: calm, floating and clean; no face: flora has none.
- Pose: Floating with the white flower open toward the camera and the round pads around it.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the water or the ground: not modelled; the main mass is the leaf pad, a wide flat block |
| neck | the stem under the flower |
| head | the flower: layered petals as a block or two, with a gold centre |
| wing_l | pads or leaves as wide flat slabs |

## Recognisable features (in order of importance)

1. round floating green pads
2. white pointed petals
3. golden centre
4. notched leaf shape
5. low, flat shape

## Colour map

- `pad`: the round glossy green pads
- `bloom`: the white pointed petals
- `centre`: the golden centre
- `water`: the water around it
