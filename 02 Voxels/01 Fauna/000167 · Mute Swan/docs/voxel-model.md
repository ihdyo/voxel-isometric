# 000167 · Mute Swan · voxel brief

*Cygnus olor* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `feather` | `#F7F5F0` | the pure white feathers |
| `bill` | `#F08A3A` | the orange bill |
| `knob` | `#1F1B1A` | the black knob and face |
| `foot` | `#4A4A50` | the dark grey legs and feet |

Background (not modelled): `#98E3EE` (river sky blue): OKLCH lightness 0.871, chroma 0.076, hue 207.5: The sky blue of river water; it sets off the feather so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 28–38 voxels (target 33) from the real size 1.5 m (length 1.2–1.6 m; wingspan 2–2.4 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, waddle, flap).

## Personality, pose and expression

- Personality: graceful, proud and a bit bossy.
- Pose: Standing with the wings arched over the back and the neck in an S-curve, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `waddle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low boat-shaped box |
| neck | a block rising from the front of the body (long and curved for a swan) |
| head, beak | a small head with the bill of the brief |
| wing_l | folded slabs on the flanks, or half spread |
| tail | a short block at the rear, lifted |
| leg_l, foot_l | short legs and big flat webbed feet, on z = 0 |

## Recognisable features (in order of importance)

1. long curved S-shaped neck
2. orange bill with a black knob
3. pure white feathers
4. raised arched wings
5. big webbed feet

## Colour map

- `feather`: the pure white feathers
- `bill`: the orange bill
- `knob`: the black knob and face
- `foot`: the dark grey legs and feet
