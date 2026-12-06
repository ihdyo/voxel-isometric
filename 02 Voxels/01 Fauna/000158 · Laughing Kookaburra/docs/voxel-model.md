# 000158 · Laughing Kookaburra · voxel brief

*Dacelo novaeguineae* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#7A5C3E` | the brown back and wings |
| `belly` | `#F3E7D2` | the cream belly and head |
| `stripe` | `#4A3626` | the dark eye stripe |
| `wing` | `#4E8FD6` | the blue patch on the wings |
| `bill` | `#D8D0BE` | the big pale bill |

Background (not modelled): `#BDE1B1` (woodland leaf green): OKLCH lightness 0.871, chroma 0.075, hue 137.9: The leaf green of woodland shade; it sets off the back so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 17–23 voxels (target 20) from the real size 0.45 m (length 40–47 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: cheerful, loud and bold.
- Pose: Perched upright with the big bill tilted up, mid-laugh, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a tall upright box: the bird stands like the toucan, the body about as tall as it is long |
| head | one big box on the top front of the body, as big as the body is wide, with the crest or the colours of the brief |
| beak | a box (or two stepped boxes) on the head's front, as the species' beak: a thick bill, a hook, a dagger |
| wing_l | flat slabs folded along the flanks (spread out for a bird of prey in the pose), mirrored |
| tail | a block behind the body (long for a long-tailed bird) |
| leg_l, foot_l | thin 1 × 1 or 2 × 2 legs and a flat foot block, both on z = 0 |

## Recognisable features (in order of importance)

1. large heavy bill
2. dark brown eye stripe
3. blue patch on the wings
4. cream head and belly
5. big, round head

## Colour map

- `back`: the brown back and wings
- `belly`: the cream belly and head
- `stripe`: the dark eye stripe
- `wing`: the blue patch on the wings
- `bill`: the big pale bill
