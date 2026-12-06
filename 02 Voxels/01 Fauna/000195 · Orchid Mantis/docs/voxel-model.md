# 000195 · Orchid Mantis · voxel brief

*Hymenopus coronatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#F5ECEE` | the pearly white body |
| `pink` | `#F2A0C0` | the pink petal-shaped legs and tips |
| `green` | `#9EC27A` | the green markings |
| `eye` | `#6A4A7A` | the dark eyes |

Background (not modelled): `#B6E2B6` (leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.07 m (female length 6–7 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: calm, elegant and sneaky.
- Pose: Standing on four legs with the raptorial forelegs held up and one petal-leg lifted, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, torso, head, horn_l, arm_l, leg_fl, leg_hl, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long thin abdomen box |
| torso | the thorax, long and upright, at the front of the body |
| head | a small triangular head block with big eyes painted flat; `horn_l` antennae |
| arm_l | the folded raptorial forelegs, held up in front |
| leg_fl, leg_hl | the four walking legs, thin |
| wing_l | folded wings along the back, optional |

## Recognisable features (in order of importance)

1. petal-shaped legs
2. pearly white body with pink tips
3. folded raptorial forelegs
4. small triangular head
5. big eyes

## Colour map

- `body`: the pearly white body
- `pink`: the pink petal-shaped legs and tips
- `green`: the green markings
- `eye`: the dark eyes
