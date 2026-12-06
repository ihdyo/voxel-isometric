# 000258 · Giant Pitcher Plant · voxel brief

*Nepenthes rajah* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pitcher` | `#6A9A4A` | the green jug-shaped pitchers |
| `rim` | `#8A2A4A` | the red-purple rim and speckles |
| `lid` | `#4A7A3A` | the round lids |
| `leaf` | `#5AB05A` | the long leaves |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the pitcher colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 23–31 voxels (target 27) from the real size 0.9 m (pitcher height about 0.4 m on a plant about 0.9 m tall). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: hungry, deep and weird; no face: flora has none.
- Pose: Standing with the big pitcher open and the lid raised, the rim tipped toward the camera.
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

1. deep jug-shaped pitchers
2. wide red-purple rim
3. round lid
4. long climbing leaves
5. speckled colour

## Colour map

- `pitcher`: the green jug-shaped pitchers
- `rim`: the red-purple rim and speckles
- `lid`: the round lids
- `leaf`: the long leaves
