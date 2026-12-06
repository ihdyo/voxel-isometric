# 000179 · American Alligator · voxel brief

*Alligator mississippiensis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#4F5B3A` | the dark olive-green body |
| `belly` | `#E8E2C0` | the cream belly and jaw |
| `dark` | `#26281C` | the ridges and back armour |
| `eye` | `#C9A227` | the golden eyes |

Background (not modelled): `#A4E5CB` (swamp mint): OKLCH lightness 0.871, chroma 0.075, hue 167.9: The mint of swamp water; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 42–56 voxels (target 49) from the real size 4.0 m (total length 3–4.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, yawn).

## Personality, pose and expression

- Personality: patient, calm and menacing.
- Pose: Lunging forward with the jaw slightly open and the tail swept to one side, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `yawn`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, snout, jaw, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low box lying close to the ground, with a ridge of darker scutes down the back |
| head, snout, jaw | a long flat head (`head`, `snout`) and a separate lower `jaw` that opens in the yawn |
| leg_fl, leg_hl | short bowed legs out from the flanks, feet on z = 0 |
| tail, tail_tip | a thick tail, as long as the body, as two blocks |

## Recognisable features (in order of importance)

1. broad U-shaped snout
2. armoured ridged back
3. powerful tail
4. eyes and nostrils on top of the head
5. short, bowed legs

## Colour map

- `skin`: the dark olive-green body
- `belly`: the cream belly and jaw
- `dark`: the ridges and back armour
- `eye`: the golden eyes
