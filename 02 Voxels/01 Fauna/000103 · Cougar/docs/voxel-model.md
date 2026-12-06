# 000103 · Cougar · voxel brief

*Puma concolor* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#C9A27A` | body, head, legs and tail |
| `belly` | `#F2E6D3` | chin, chest and belly |
| `dark` | `#3B2F2A` | ear backs, tail tip and muzzle marks |
| `eye` | `#7A8F3B` | eyes |

Background (not modelled): `#A2DEFD` (cornflower): OKLCH lightness 0.87, chroma 0.075, hue 231.2: The cornflower is the complement of the coat colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 34–46 voxels (target 40) from the real size 2.4 m (head-and-body 1.0–1.8 m plus a 0.6–0.9 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: silent, powerful and calm.
- Pose: A low stalking step with the head down and turned to the camera, the long tail hanging in a soft curve.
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

1. plain tawny coat
2. long heavy tail with a dark tip
3. small round head with a white muzzle
4. powerful hind legs
5. dark ear backs

## Colour map

- `coat`: body, head, legs and tail
- `belly`: chin, chest and belly
- `dark`: ear backs, tail tip and muzzle marks
- `eye`: eyes
