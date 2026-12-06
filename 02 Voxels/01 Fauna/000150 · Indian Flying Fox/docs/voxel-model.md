# 000150 · Indian Flying Fox · voxel brief

*Pteropus giganteus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#4A3F3A` | the dark brown body and wings |
| `mantle` | `#D9A441` | the golden-tan mantle on the neck and shoulders |
| `face` | `#2A221F` | the fox-like face |
| `eye` | `#140F0D` | eyes |

Background (not modelled): `#D4CDFE` (dusk lavender): OKLCH lightness 0.87, chroma 0.068, hue 291.5: The lavender of the evening sky; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 28–38 voxels (target 33) from the real size 1.5 m (wingspan 1.2–1.5 m; body 0.3–0.4 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: calm, wise and a bit goth.
- Pose: Wings half spread, flapping upward, the fox-like face turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, wing_l, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a compact box |
| head | a fox-like box with a muzzle and big ears |
| wing_l | huge flat slabs held out sideways, the arm and the finger bones as a darker rim (mirror to `wing_r`) |
| leg_l, foot_l | short legs with hooked feet, on z = 0 |

## Recognisable features (in order of importance)

1. huge leathery wings
2. fox-like face with big eyes
3. golden-tan mantle
4. dark brown fur
5. clawed thumbs

## Colour map

- `fur`: the dark brown body and wings
- `mantle`: the golden-tan mantle on the neck and shoulders
- `face`: the fox-like face
- `eye`: eyes
