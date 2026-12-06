# 000138 · Golden Lion Tamarin · voxel brief

*Leontopithecus rosalia* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#F08A24` | body, mane and tail |
| `face` | `#3A2A20` | the dark face, hands and feet |
| `light` | `#FFC15A` | the lighter golden mane |
| `eye` | `#1A110C` | eyes |

Background (not modelled): `#A8E4C5` (rainforest mint): OKLCH lightness 0.869, chroma 0.075, hue 161.8: The mint of the rainforest canopy; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 20–28 voxels (target 24) from the real size 0.7 m (head-and-body 20–34 cm plus a 31–40 cm tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: lively, small and bright.
- Pose: Perched on all fours with one hand lifted, the mane puffed and the head turned to the camera.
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

## Recognisable features (in order of importance)

1. glowing golden-orange fur
2. lion-like mane round a dark face
3. long thin fingers
4. long tail
5. tiny size

## Colour map

- `fur`: body, mane and tail
- `face`: the dark face, hands and feet
- `light`: the lighter golden mane
- `eye`: eyes
