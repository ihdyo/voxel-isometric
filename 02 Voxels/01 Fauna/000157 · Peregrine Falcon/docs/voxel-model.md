# 000157 · Peregrine Falcon · voxel brief

*Falco peregrinus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#4B5563` | the blue-grey back and wings |
| `breast` | `#F2E9DA` | the pale barred chest |
| `mask` | `#1F2326` | the black hood and moustache |
| `beak` | `#F2C230` | the yellow base of the bill and the feet |

Background (not modelled): `#AEDBFE` (sky cornflower): OKLCH lightness 0.871, chroma 0.068, hue 241.9: The cornflower of open sky; it sets off the back so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 20–26 voxels (target 23) from the real size 0.6 m (length 34–58 cm; wingspan 74–120 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: fierce, focused and fast.
- Pose: Perched upright with the wings half raised, ready to launch, the head turned to the camera.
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

1. dark hood with a black moustache
2. blue-grey back
3. barred cream chest
4. yellow bill base and feet
5. pointed wings

## Colour map

- `back`: the blue-grey back and wings
- `breast`: the pale barred chest
- `mask`: the black hood and moustache
- `beak`: the yellow base of the bill and the feet
