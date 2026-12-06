# 000268 · Giant Water Lily · voxel brief

*Victoria amazonica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pad` | `#4F9A5A` | the huge round green pads |
| `rim` | `#8A3A4A` | the red-purple upturned rim |
| `bloom` | `#F7D5E0` | the white-pink petals |
| `rib` | `#A83A4A` | the spiny red ribs |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the pad colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 18–24 voxels (target 21) from the real size 0.5 m (pad diameter up to 3 m; shown at the flower and pad edge height about 0.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: giant, calm and strong; no face: flora has none.
- Pose: Floating with the big pad edges raised and the flower open toward the camera.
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

1. huge round pads with upturned edges
2. big white-pink flower
3. spiny red ribs
4. floating pad shape
5. low flat shape

## Colour map

- `pad`: the huge round green pads
- `rim`: the red-purple upturned rim
- `bloom`: the white-pink petals
- `rib`: the spiny red ribs
