# 000266 · Sacred Lotus · voxel brief

*Nelumbo nucifera* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#5AAA6A` | the big round green leaves |
| `bloom` | `#F2A0C0` | the layered pink petals |
| `centre` | `#F2C82A` | the golden seed pod and centre |
| `stem` | `#8AB06A` | the tall pale stalks |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 26–34 voxels (target 30) from the real size 1.2 m (height 1–1.5 m above the water). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: calm, pure and serene; no face: flora has none.
- Pose: Standing with the big pink flower open toward the camera among round leaves.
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

1. layered pink petals
2. golden centre with a seed pod
3. big round leaves on tall stalks
4. water pad base
5. calm shape

## Colour map

- `leaf`: the big round green leaves
- `bloom`: the layered pink petals
- `centre`: the golden seed pod and centre
- `stem`: the tall pale stalks
