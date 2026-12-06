# 000131 · Grevy's Zebra · voxel brief

*Equus grevyi* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#F3F0E8` | the white body and legs |
| `stripe` | `#26211F` | the narrow black stripes, mane and tail |
| `muzzle` | `#C9A27A` | the tan muzzle |
| `ear` | `#E8DFD0` | the big round ears |

Background (not modelled): `#EBD19C` (savanna honey gold): OKLCH lightness 0.87, chroma 0.075, hue 84.7: The honey gold of dry savanna grass; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 37–49 voxels (target 43) from the real size 3.0 m (head-and-body 2.5–3 m plus a 0.4–0.75 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: regal, alert and a little jumpy.
- Pose: Head high and ears forward, one foreleg lifted, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, muzzle, ear_l, horn_l, leg_fl, shin_fl, leg_hl, shin_hl, tail.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one big box, about 40 % of the height-to-length frame; the withers (shoulders) a little higher than the rump |
| neck | a thick block rising forward from the shoulders; the head's top about level with or above the back |
| head | a long box, narrower than the body (hoofed animals have long heads), with a muzzle block at its front |
| ear_l, horn_l | ears out to the side; horns or antlers (if the species has them) as stepped blocks on the head's top, mirrored |
| leg_fl, shin_fl, leg_hl, shin_hl | long legs in two parts hinged at a knee, 3 × 3 or thicker, all four on z = 0; a lifted foreleg for the pose |
| tail | a short block on the rump (a long thin tail is `tail` + `tail_tip`) |

## Recognisable features (in order of importance)

1. narrow black-and-white stripes
2. big round fuzzy ears
3. white belly
4. stiff upright mane
5. large head

## Colour map

- `coat`: the white body and legs
- `stripe`: the narrow black stripes, mane and tail
- `muzzle`: the tan muzzle
- `ear`: the big round ears
