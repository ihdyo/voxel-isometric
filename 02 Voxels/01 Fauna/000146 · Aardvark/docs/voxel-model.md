# 000146 · Aardvark · voxel brief

*Orycteropus afer* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `hide` | `#B59A82` | body and legs |
| `belly` | `#8A7058` | the darker belly and ears |
| `snout` | `#D9B8A8` | the pinkish snout |
| `eye` | `#2A1A12` | eyes |

Background (not modelled): `#EBD19C` (savanna honey gold): OKLCH lightness 0.87, chroma 0.075, hue 84.7: The honey gold of dry savanna grass; it sets off the hide so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 30–40 voxels (target 35) from the real size 1.8 m (head-and-body 1–1.3 m plus a 0.5–0.6 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: gentle, busy and nocturnal.
- Pose: Sniffing along the ground with the long snout down, one forepaw lifted, the head turned to the camera.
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

## Recognisable features (in order of importance)

1. long tube-shaped snout
2. big upright donkey-like ears
3. arched back
4. thick tapered tail
5. strong shovel claws

## Colour map

- `hide`: body and legs
- `belly`: the darker belly and ears
- `snout`: the pinkish snout
- `eye`: eyes
