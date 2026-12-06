# 000107 · Pallas's Cat · voxel brief

*Otocolobus manul* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A8A096` | body, head, legs and tail |
| `light` | `#E6E2DA` | frosted fur on the face, chest and belly |
| `dark` | `#403A36` | tail rings and cheek stripes |
| `eye` | `#C9A227` | eyes |

Background (not modelled): `#E3D59C` (steppe butter yellow): OKLCH lightness 0.871, chroma 0.075, hue 96.0: The butter yellow of dry steppe; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 23–31 voxels (target 27) from the real size 0.9 m (head-and-body 46–65 cm plus a 21–31 cm tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: grumpy, fluffy and unimpressed.
- Pose: Planted with the near paw lifted, the flat round face turned to the camera in a grumpy stare, the tail low.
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

## Recognisable features (in order of importance)

1. flat, round, fluffy face
2. small low-set ears on the sides of the head
3. thick grey fur with dark stripes
4. short legs and bushy ringed tail
5. round pupils

## Colour map

- `coat`: body, head, legs and tail
- `light`: frosted fur on the face, chest and belly
- `dark`: tail rings and cheek stripes
- `eye`: eyes
