# 000181 · Fire Salamander · voxel brief

*Salamandra salamandra* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#1F1D1C` | the glossy black body |
| `spot` | `#F2C230` | the bright yellow spots and stripes |
| `belly` | `#4A4644` | the dark belly |
| `eye` | `#0F0E0E` | the eyes |

Background (not modelled): `#B6E2B6` (forest leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green of forest leaves; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.2 m (total length 15–25 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sprawler` (pose, idle, walk).

## Personality, pose and expression

- Personality: calm, slow and bright.
- Pose: Crawling with one front foot lifted and the tail curved, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sprawler; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low box lying close to the ground |
| head | a flat wide box at the front |
| leg_fl, leg_hl | short stubby legs sticking out sideways from the flanks, swept about the vertical in the walk |
| tail, tail_tip | a thick tail as two blocks, flat on z = 0 |

## Recognisable features (in order of importance)

1. glossy black body
2. bright yellow blotches
3. wide flat head with bulging eyes
4. four short legs
5. long round tail

## Colour map

- `skin`: the glossy black body
- `spot`: the bright yellow spots and stripes
- `belly`: the dark belly
- `eye`: the eyes
