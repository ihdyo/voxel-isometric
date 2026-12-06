# 000136 · Mandrill · voxel brief

*Mandrillus sphinx* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#6B6A4A` | the olive-brown coat |
| `face` | `#3A7DD6` | the blue ridges on the muzzle |
| `nose` | `#D6283A` | the red nose stripe |
| `beard` | `#F2D9A0` | the yellow-orange beard |

Background (not modelled): `#B6E2B6` (forest leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green of forest leaves; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 25–33 voxels (target 29) from the real size 1.1 m (head-and-body 0.55–1.1 m plus a very short tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: bold, moody and flashy.
- Pose: Walking on all fours with a foreleg lifted, the colourful face turned to the camera.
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

1. red nose stripe with blue ridges
2. yellow-orange beard
3. olive-brown coat
4. heavy brow and deep-set eyes
5. short stubby tail

## Colour map

- `fur`: the olive-brown coat
- `face`: the blue ridges on the muzzle
- `nose`: the red nose stripe
- `beard`: the yellow-orange beard
