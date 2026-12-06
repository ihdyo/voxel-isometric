# 000137 · White-handed Gibbon · voxel brief

*Hylobates lar* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#2B2420` | body and arms |
| `hand` | `#F4EEDF` | the white hands, feet and the ring round the face |
| `face` | `#1A1412` | the dark face |
| `eye` | `#C9962A` | eyes |

Background (not modelled): `#A8E4C5` (rainforest mint): OKLCH lightness 0.869, chroma 0.075, hue 161.8: The mint of the rainforest canopy; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 23–31 voxels (target 27) from the real size 0.9 m (body height 45–65 cm; arms long). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: light, loud and acrobatic.
- Pose: Reaching up with one long arm as if grabbing a branch, the other arm swinging, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, torso, head, muzzle, ear_l, leg_fl, shin_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the hips: a box about 30 % of the longest side |
| torso | the shoulders and chest as a bigger box on the hips (high shoulders for an ape or monkey), parent `body` |
| head | one big box on the torso, as wide as the torso |
| muzzle, ear_l | a muzzle block on the head's front; ears on its sides, mirrored |
| leg_fl, shin_fl | the arms double as front legs (B5, knuckle-walkers): thick pillars with an elbow, reaching z = 0 |
| leg_hl | short thick hind legs under the hips |
| tail, tail_tip | a long tail as two blocks (or none for an ape) |
| this animal | long arms (`leg_fl` + `shin_fl` as arms), short legs; stands or lopes on its hind legs |

## Recognisable features (in order of importance)

1. long, slim arms
2. white hands and feet
3. white ring round a dark face
4. black fur
5. no tail

## Colour map

- `fur`: body and arms
- `hand`: the white hands, feet and the ring round the face
- `face`: the dark face
- `eye`: eyes
