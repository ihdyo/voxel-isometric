# 000247 · Christmas Cactus · voxel brief

*Schlumbergera truncata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `segment` | `#4F9A5A` | the flat green notched segments |
| `bloom` | `#E83A8A` | the bright pink-magenta flowers |
| `stem` | `#7AB05A` | the lighter segment edges |
| `centre` | `#F5E0A0` | the cream flower centres |

Background (not modelled): `#DFD69D` (butter yellow): OKLCH lightness 0.87, chroma 0.075, hue 100.2: The butter yellow is the complement of the segment colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–20 voxels (target 17) from the real size 0.3 m (height 20–40 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: festive, drooping and bright; no face: flora has none.
- Pose: Sitting with the chains of segments draped and the flowers open, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the body: a thick block on z = 0, with ribs or spines painted in flat stripes |
| head | the flower or the top: a block on the top of the body |
| arm_l | pads, arms or pups: blocks from the body (mirror to `arm_r`), optional |

## Recognisable features (in order of importance)

1. chains of flat notched segments
2. bright pink-magenta flowers at the tips
3. drooping shape
4. no spines
5. forest cactus

## Colour map

- `segment`: the flat green notched segments
- `bloom`: the bright pink-magenta flowers
- `stem`: the lighter segment edges
- `centre`: the cream flower centres
