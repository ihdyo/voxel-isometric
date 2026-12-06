# 000142 · Prairie Dog · voxel brief

*Cynomys ludovicianus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#C9A675` | body and head |
| `light` | `#F3E6CE` | belly, muzzle and eye rings |
| `dark` | `#6A4A2A` | the dark tail tip and back shading |
| `eye` | `#1A110C` | eyes |

Background (not modelled): `#D5DAA1` (grassland butter yellow): OKLCH lightness 0.871, chroma 0.075, hue 112.0: The butter yellow of sunlit grassland; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–22 voxels (target 19) from the real size 0.4 m (head-and-body 30–38 cm plus a 7–10 cm tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: alert, chatty and sociable.
- Pose: Standing up tall on its hind legs with the forepaws held to its chest, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one big box, about 40–45 % of the longest side long and 25–30 % of it tall |
| head | one big box high on the front of the body, as wide as the body or nearly, about a quarter of the length |
| muzzle | a smaller box on the head's front; the nose is a dark row on its top front edge |
| ear_l | small blocks on the head's top corners, mirrored to `ear_r` |
| leg_fl, leg_hl | thick pillars, 3 × 3 or thicker, all four reaching z = 0; add a shin (`shin_fl`, `shin_hl`) when a leg is longer than about 8 voxels |
| tail, tail_tip | one or two blocks from the rump, raised or curled in the pose |
| this animal | stands upright on its hind legs: the body upright in the pose |

## Recognisable features (in order of importance)

1. round, plump tan body
2. short-snouted face with big dark eyes
3. small round ears
4. stands up on its hind legs
5. black-tipped tail

## Colour map

- `fur`: body and head
- `light`: belly, muzzle and eye rings
- `dark`: the dark tail tip and back shading
- `eye`: eyes
