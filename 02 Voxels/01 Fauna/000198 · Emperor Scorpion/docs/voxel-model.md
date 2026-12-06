# 000198 · Emperor Scorpion · voxel brief

*Pandinus imperator* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#2E2C34` | the glossy black body |
| `claw` | `#3C3A45` | the big black pincers |
| `joint` | `#7A5A38` | the brown joints and legs |
| `sting` | `#8A4A30` | the brownish sting |

Background (not modelled): `#FBC9A4` (desert apricot): OKLCH lightness 0.871, chroma 0.075, hue 58.1: The apricot of desert sand at dusk; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.18 m (length 12–20 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: tough, calm and a bit grumpy.
- Pose: Standing with the big pincers held out in front and the tail curled up over the back, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, arm_l, leg_fl, leg_hl, foot_l, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a wide flat box (the carapace and abdomen) |
| head | a small block at the front with the eyes painted flat |
| arm_l | the big pincers: two blocks held forward, mirrored |
| leg_fl, leg_hl, foot_l | the walking legs, thin |
| tail, tail_tip | the tail curled up over the back as two or three blocks, with the sting |

## Recognisable features (in order of importance)

1. massive pincers
2. glossy black body
3. curled tail with a small sting
4. eight strong legs
5. small eyes on the head

## Colour map

- `body`: the glossy black body
- `claw`: the big black pincers
- `joint`: the brown joints and legs
- `sting`: the brownish sting
