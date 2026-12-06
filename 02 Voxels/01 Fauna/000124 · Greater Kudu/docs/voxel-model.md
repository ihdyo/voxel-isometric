# 000124 · Greater Kudu · voxel brief

*Tragelaphus strepsiceros* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#8A8378` | body and legs |
| `stripe` | `#F2EEE5` | the white body stripes and the chevron between the eyes |
| `dark` | `#3B342D` | beard, face, throat and tail |
| `horn` | `#B89F6E` | the long spiral horns |

Background (not modelled): `#BDE1B1` (woodland leaf green): OKLCH lightness 0.871, chroma 0.075, hue 137.9: The leaf green of woodland shade; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 35–47 voxels (target 41) from the real size 2.6 m (shoulder height 1–1.5 m; head-and-body 1.85–2.45 m plus a tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, reach).

## Personality, pose and expression

- Personality: elegant, wary and quiet.
- Pose: Standing tall with one foreleg lifted, ears wide open and the spiral horns raised, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `reach`.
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

1. huge spiralling horns
2. white stripes along the grey-brown body
3. big rounded ears
4. white chevron between the eyes
5. long legs

## Colour map

- `coat`: body and legs
- `stripe`: the white body stripes and the chevron between the eyes
- `dark`: beard, face, throat and tail
- `horn`: the long spiral horns
