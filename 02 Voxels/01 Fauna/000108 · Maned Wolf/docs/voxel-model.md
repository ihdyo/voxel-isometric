# 000108 · Maned Wolf · voxel brief

*Chrysocyon brachyurus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#C9622B` | body, neck and legs |
| `mane` | `#2B1D17` | black mane, socks and muzzle |
| `light` | `#F3E7D3` | throat, ear insides and tail tip |
| `eye` | `#6B4A1E` | eyes |

Background (not modelled): `#D5DAA1` (grassland butter yellow): OKLCH lightness 0.871, chroma 0.075, hue 112.0: The butter yellow of sunlit grassland; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 29–39 voxels (target 34) from the real size 1.6 m (head-and-body 1–1.3 m plus a 0.4 m tail; shoulder height 74–90 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: shy, tall and watchful.
- Pose: A high-stepping stride with a foreleg lifted, the huge ears pricked, the head turned to the camera.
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
| this animal | the legs are long: build each as a leg plus a shin hinged at a knee, 2 × 2 or 3 × 3 |

## Recognisable features (in order of importance)

1. very long, thin black legs
2. fox-red coat
3. dark mane along the neck
4. huge upright ears
5. white throat and tail tip

## Colour map

- `coat`: body, neck and legs
- `mane`: black mane, socks and muzzle
- `light`: throat, ear insides and tail tip
- `eye`: eyes
