# 000114 · Wolverine · voxel brief

*Gulo gulo* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#4A3427` | body, head and legs |
| `stripe` | `#C9B08A` | the pale gold stripe along each flank |
| `dark` | `#241A14` | face mask, legs and tail |
| `eye` | `#0F0B09` | eyes |

Background (not modelled): `#9DE0F8` (glacier sky blue): OKLCH lightness 0.87, chroma 0.075, hue 222.3: The sky blue of sea ice and glacier; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 25–33 voxels (target 29) from the real size 1.1 m (head-and-body 65–105 cm plus a 0.2–0.25 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: tough, restless and fierce.
- Pose: Loping through snow with a paw lifted, the head turned to the camera, the bushy tail low.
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

1. dark brown, stocky body
2. pale stripe along each flank
3. bushy dark tail
4. broad, big-clawed paws
5. small round ears

## Colour map

- `fur`: body, head and legs
- `stripe`: the pale gold stripe along each flank
- `dark`: face mask, legs and tail
- `eye`: eyes
