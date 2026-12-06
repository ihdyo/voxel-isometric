# 000106 · Ocelot · voxel brief

*Leopardus pardalis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#D9A35A` | body, head and legs |
| `spot` | `#2A1D16` | chain-like spots, stripes and tail rings |
| `belly` | `#F6EAD5` | chin, chest and belly |
| `eye` | `#7A8A2E` | eyes |

Background (not modelled): `#A8E4C5` (rainforest mint): OKLCH lightness 0.869, chroma 0.075, hue 161.8: The mint of the rainforest canopy; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 27–37 voxels (target 32) from the real size 1.4 m (head-and-body 0.7–1 m plus a 0.3–0.45 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: confident, curious and nimble.
- Pose: A cautious stride with one paw lifted, the tail low and curved, the head turned to the camera.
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

1. chain-like spots and stripes
2. golden coat
3. round ears with white marks
4. long banded tail
5. big dark eyes

## Colour map

- `coat`: body, head and legs
- `spot`: chain-like spots, stripes and tail rings
- `belly`: chin, chest and belly
- `eye`: eyes
