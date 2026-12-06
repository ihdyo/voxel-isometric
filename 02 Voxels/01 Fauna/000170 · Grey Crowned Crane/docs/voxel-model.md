# 000170 · Grey Crowned Crane · voxel brief

*Balearica regulorum* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#6A7480` | the grey body and wings |
| `crown` | `#F2C94C` | the crown of golden bristle feathers |
| `face` | `#F5F0EA` | the white cheek patch |
| `wattle` | `#D6283A` | the red throat pouch |

Background (not modelled): `#D5DAA1` (grassland butter yellow): OKLCH lightness 0.871, chroma 0.075, hue 112.0: The butter yellow of sunlit grassland; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 25–33 voxels (target 29) from the real size 1.1 m (standing height about 1 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: elegant, dignified and a bit dramatic.
- Pose: Standing tall with one long leg lifted and the golden crown fanned, the head turned to the camera.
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

1. golden crown of stiff feathers
2. white cheek patch with a red throat pouch
3. grey body
4. long legs
5. long neck

## Colour map

- `body`: the grey body and wings
- `crown`: the crown of golden bristle feathers
- `face`: the white cheek patch
- `wattle`: the red throat pouch
