# 000130 · Saiga · voxel brief

*Saiga tatarica* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#C9A97A` | body and legs |
| `light` | `#F2E8D5` | belly and chest |
| `nose` | `#9A7B5A` | the big droopy nose |
| `horn` | `#E6D9B4` | the ringed horns (males) |

Background (not modelled): `#AADBFF` (cornflower): OKLCH lightness 0.869, chroma 0.071, hue 240.5: The cornflower is the complement of the coat colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 28–38 voxels (target 33) from the real size 1.5 m (head-and-body 1–1.4 m plus a 0.1 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: odd, gentle and a bit shy.
- Pose: Trotting with the head turned to the camera, the big nose swinging, one foreleg lifted.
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

1. huge drooping, rounded nose
2. pale sandy coat
3. short ringed horns on males
4. big dark eyes
5. slender legs

## Colour map

- `coat`: body and legs
- `light`: belly and chest
- `nose`: the big droopy nose
- `horn`: the ringed horns (males)
