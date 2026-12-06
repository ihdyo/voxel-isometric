# 000148 · Quokka · voxel brief

*Setonix brachyurus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#9A7656` | body and tail |
| `belly` | `#E3C9A6` | belly, cheeks and chin |
| `dark` | `#4A3626` | ears, paws and nose |
| `eye` | `#1A110C` | eyes |

Background (not modelled): `#9AE2F2` (coastal sky blue): OKLCH lightness 0.871, chroma 0.075, hue 213.1: The sky blue of a sunny coast; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 22–30 voxels (target 26) from the real size 0.8 m (head-and-body 40–54 cm plus a 25–30 cm tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `hopper` (pose, idle, hop).

## Personality, pose and expression

- Personality: sunny, curious and chubby.
- Pose: Sitting up on its hind legs and tail with a forepaw lifted, the smiling head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, torso, head, muzzle, ear_l, leg_fl, leg_hl, shin_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the lower body: a big box with the hind legs on its flanks and the tail to the ground |
| torso | a smaller upper body on `body`, hinged at the waist, carrying the forepaws and the head |
| head | one big box on the torso, with a muzzle block |
| ear_l | upright blocks on the head's top, mirrored |
| leg_fl | small forepaws on the chest |
| leg_hl, shin_hl | the clapperboard hind leg (B4): a thigh slab on the flank and a long lower board at an angle |
| tail, tail_tip | a thick tail reaching the ground behind |

## Recognisable features (in order of importance)

1. round smiling face
2. small round ears
3. short furry tail
4. stands on its hind legs
5. chubby brown body

## Colour map

- `fur`: body and tail
- `belly`: belly, cheeks and chin
- `dark`: ears, paws and nose
- `eye`: eyes
