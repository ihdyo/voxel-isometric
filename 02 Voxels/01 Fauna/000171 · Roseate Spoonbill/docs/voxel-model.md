# 000171 · Roseate Spoonbill · voxel brief

*Platalea ajaja* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#F29AB5` | the pink wings and body |
| `neck` | `#F5F0EA` | the white neck and chest |
| `bill` | `#C9B99A` | the grey-green spoon bill |
| `accent` | `#E8456B` | the carmine shoulder patch |

Background (not modelled): `#9EE5D4` (wetland aqua): OKLCH lightness 0.87, chroma 0.075, hue 177.8: The aqua of wetland shallows; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 22–30 voxels (target 26) from the real size 0.8 m (standing height 66–86 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: dreamy, dainty and busy.
- Pose: Wading with one long leg lifted and the spoon bill swinging low, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, beak, wing_l, tail, leg_l, shin_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | an oval box on long legs |
| neck | a tall thin block, about as long as the legs |
| head, beak | a small head box with the beak of the brief (a long dagger, a spoon, a short bill) |
| wing_l | folded slabs on the flanks, or lifted for the pose |
| tail | a short block behind |
| leg_l, shin_l, foot_l | long thin legs in two parts with a knee, 1 × 1, a flat foot, built the same on both sides so it can walk |

## Recognisable features (in order of importance)

1. flat spoon-shaped bill
2. bright pink body
3. bare greenish head
4. long pink legs
5. white neck

## Colour map

- `body`: the pink wings and body
- `neck`: the white neck and chest
- `bill`: the grey-green spoon bill
- `accent`: the carmine shoulder patch
