# 000125 · White-tailed Deer · voxel brief

*Odocoileus virginianus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A87B52` | body and legs |
| `white` | `#F7F3EA` | the tail's underside, belly, throat and face rings |
| `antler` | `#D6C6A5` | the branching antlers |
| `dark` | `#2A211B` | nose, ear rims and hooves |

Background (not modelled): `#B6E2B6` (forest leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green of forest leaves; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 31–43 voxels (target 37) from the real size 2.0 m (head-and-body 1.5–2.2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: alert, gentle and jumpy.
- Pose: Head up and ears wide, one foreleg lifted, the head turned to the camera, the tail half raised.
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

1. branching antlers on the male
2. big white tail flag
3. red-brown coat
4. large ears
5. white belly and throat

## Colour map

- `coat`: body and legs
- `white`: the tail's underside, belly, throat and face rings
- `antler`: the branching antlers
- `dark`: nose, ear rims and hooves
