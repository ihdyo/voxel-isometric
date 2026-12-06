# 000116 · Small-clawed Otter · voxel brief

*Aonyx cinereus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#7A5C45` | back, head and tail |
| `light` | `#E9D8C1` | chin, cheeks and throat |
| `dark` | `#3A2B22` | paws, nose and whiskers |
| `eye` | `#1A120D` | eyes |

Background (not modelled): `#98E3EE` (river sky blue): OKLCH lightness 0.871, chroma 0.076, hue 207.5: The sky blue of river water; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 23–31 voxels (target 27) from the real size 0.9 m (head-and-body 0.45–0.55 m plus a 0.25–0.35 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: playful, nosy and chatty.
- Pose: Standing up on its hind legs on the ground with a paw to its chest, head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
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
| this animal | it can stand tall on its hind legs: keep the body upright in the pose |

## Recognisable features (in order of importance)

1. chocolate-brown fur
2. cream face and throat
3. flat head with round ears
4. thick tapered tail
5. short, stubby claws

## Colour map

- `fur`: back, head and tail
- `light`: chin, cheeks and throat
- `dark`: paws, nose and whiskers
- `eye`: eyes
