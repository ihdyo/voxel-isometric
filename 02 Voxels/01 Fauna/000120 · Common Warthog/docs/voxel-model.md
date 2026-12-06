# 000120 · Common Warthog · voxel brief

*Phacochoerus africanus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `hide` | `#8B7A68` | body and legs |
| `mane` | `#3B2F28` | the mane down the back and the tail tuft |
| `tusk` | `#F0E6D0` | the curved tusks |
| `eye` | `#1A1410` | eyes and nose |

Background (not modelled): `#EBD19C` (savanna honey gold): OKLCH lightness 0.87, chroma 0.075, hue 84.7: The honey gold of dry savanna grass; it sets off the hide so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 30–40 voxels (target 35) from the real size 1.8 m (head-and-body 0.9–1.5 m plus a 0.25–0.5 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: busy, bold and a bit comical.
- Pose: Trotting with the tail straight up like an aerial, one foreleg lifted, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, horn_l, tusk_l, leg_fl, leg_hl, tail.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one huge box: the heavy animal's mass, about half of the length and as tall as 40 % of it |
| head | one big box nearly as wide as the body (heavy animals have heavy heads), low and forward on the shoulders |
| muzzle, horn_l, tusk_l | the snout, the horn(s) or the tusks of the brief as separate blocks on the head, mirrored where paired |
| ear_l | small blocks on the head's top corners (the elephant's are big flat slabs) |
| leg_fl, leg_hl | pillars 4 × 4 or 5 × 5, short and straight, all on z = 0 (no knees: heavy animals walk on stiff legs) |
| tail | a short block on the rump |
| this animal | the tusks curve up from the muzzle's corners; the tail stands straight up |

## Recognisable features (in order of importance)

1. big flat head with face warts
2. curved tusks
3. mane down the back
4. tail that stands straight up
5. short sturdy legs

## Colour map

- `hide`: body and legs
- `mane`: the mane down the back and the tail tuft
- `tusk`: the curved tusks
- `eye`: eyes and nose
