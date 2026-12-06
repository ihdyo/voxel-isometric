# 000127 · Bighorn Sheep · voxel brief

*Ovis canadensis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#9A7B5A` | body and legs |
| `rump` | `#F3EDE0` | the white rump patch, muzzle and the backs of the legs |
| `horn` | `#B09A6C` | the big curled horns |
| `dark` | `#3A2E24` | nose, hooves and eye rims |

Background (not modelled): `#BCD6FD` (mountain periwinkle): OKLCH lightness 0.87, chroma 0.061, hue 258.4: The periwinkle of high mountain air; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 31–41 voxels (target 36) from the real size 1.9 m (head-and-body 1.5–1.9 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: tough, steady and proud.
- Pose: Braced on a ledge with one foreleg lifted, the heavy horns curling round, the head turned to the camera.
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

1. massive curled horns
2. brown coat with a white rump patch
3. thick neck
4. stocky legs
5. pale muzzle

## Colour map

- `coat`: body and legs
- `rump`: the white rump patch, muzzle and the backs of the legs
- `horn`: the big curled horns
- `dark`: nose, hooves and eye rims
