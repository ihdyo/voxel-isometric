# 000123 · Impala · voxel brief

*Aepyceros melampus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#B5703A` | back and flanks |
| `light` | `#F0E4D0` | belly, chest and face stripes |
| `dark` | `#231B16` | rump stripes, ear tips and tail |
| `horn` | `#3A322C` | the lyre-shaped horns (males) |

Background (not modelled): `#9AE1F3` (sky blue): OKLCH lightness 0.869, chroma 0.075, hue 215.4: The sky blue is the complement of the coat colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 30–40 voxels (target 35) from the real size 1.8 m (head-and-body 1.1–1.5 m plus a 0.3 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: quick, jumpy and elegant.
- Pose: Mid-leap with the forelegs tucked up and the head turned to the camera, horns swept back.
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

1. lyre-shaped horns on males
2. reddish-brown back and paler flanks
3. black rump and tail stripes
4. slender long legs
5. white belly and chin

## Colour map

- `coat`: back and flanks
- `light`: belly, chest and face stripes
- `dark`: rump stripes, ear tips and tail
- `horn`: the lyre-shaped horns (males)
