# 000257 · Venus Flytrap · voxel brief

*Dionaea muscipula* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#5AAA4A` | the green leaf stalks and trap backs |
| `inside` | `#D8362A` | the red inside of the traps |
| `tooth` | `#E8D45A` | the pale tooth-like spikes |
| `dark` | `#2E6A3A` | the dark leaf edges |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.15 m (height 10–20 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sneaky, snappy and small; no face: flora has none.
- Pose: Standing with one trap wide open showing red and the teeth, tipped toward the camera.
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

1. two-lobed hinged traps
2. red inside with tooth-like spikes
3. rosette of flat leaves
4. green leaf stalks
5. small low shape

## Colour map

- `leaf`: the green leaf stalks and trap backs
- `inside`: the red inside of the traps
- `tooth`: the pale tooth-like spikes
- `dark`: the dark leaf edges
