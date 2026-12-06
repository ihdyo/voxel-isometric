# 000149 · Sugar Glider · voxel brief

*Petaurus breviceps* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#9CA3AF` | the soft grey back |
| `belly` | `#F3EFE8` | the cream belly and cheeks |
| `stripe` | `#2F2F33` | the dark back and face stripe |
| `eye` | `#0F0E0E` | the big black eyes |

Background (not modelled): `#D4CDFE` (dusk lavender): OKLCH lightness 0.87, chroma 0.068, hue 291.5: The lavender of the evening sky; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–22 voxels (target 19) from the real size 0.4 m (head-and-body 16–21 cm plus a 15–21 cm tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, flap).

## Personality, pose and expression

- Personality: tiny, zippy and wide-eyed.
- Pose: Mid-glide with the skin flaps spread out like a cape and the tail trailing, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, ear_l, wing_l (the gliding skin flap, a flat slab), leg_fl, leg_hl, tail.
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
| this animal | the gliding flaps are flat `wing_l` / `wing_r` slabs from wrist to ankle, spread out in the pose |

## Recognisable features (in order of importance)

1. stretched gliding skin from wrists to ankles
2. big black eyes
3. dark stripe down the back
4. bushy tail
5. large ears

## Colour map

- `fur`: the soft grey back
- `belly`: the cream belly and cheeks
- `stripe`: the dark back and face stripe
- `eye`: the big black eyes
