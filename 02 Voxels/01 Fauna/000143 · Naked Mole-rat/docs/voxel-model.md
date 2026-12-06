# 000143 · Naked Mole-rat · voxel brief

*Heterocephalus glaber* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#E8B8A8` | the pink wrinkly skin |
| `tooth` | `#F2D07A` | the big yellow front teeth |
| `dark` | `#8A5A4A` | the darker back |
| `eye` | `#2A1A14` | eyes |

Background (not modelled): `#DBCAFD` (twilight lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender of cave shade; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.1 m (head-and-body 8–10 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: busy, odd and cheerful.
- Pose: Scurrying forward with one paw lifted, the big front teeth showing, the head turned to the camera.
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

1. wrinkly pink hairless body
2. two big yellow front teeth
3. tiny eyes
4. short legs
5. thin tail

## Colour map

- `skin`: the pink wrinkly skin
- `tooth`: the big yellow front teeth
- `dark`: the darker back
- `eye`: eyes
