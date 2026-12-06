# 000135 · Chimpanzee · voxel brief

*Pan troglodytes* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#2E2520` | body, arms and legs |
| `face` | `#C9A07E` | the bare face, ears, hands and feet |
| `light` | `#8A7A6A` | the grey beard patch |
| `eye` | `#1A110C` | eyes |

Background (not modelled): `#A8E4C5` (rainforest mint): OKLCH lightness 0.869, chroma 0.075, hue 161.8: The mint of the rainforest canopy; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 27–37 voxels (target 32) from the real size 1.4 m (standing height 0.9–1.7 m; knuckle-walking about 1 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: clever, curious and cheeky.
- Pose: Knuckle-walking with one arm reaching forward, the head turned to the camera with a cheeky look.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, torso, head, muzzle, ear_l, leg_fl, shin_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the hips: a box about 30 % of the longest side |
| torso | the shoulders and chest as a bigger box on the hips (high shoulders for an ape or monkey), parent `body` |
| head | one big box on the torso, as wide as the torso |
| muzzle, ear_l | a muzzle block on the head's front; ears on its sides, mirrored |
| leg_fl, shin_fl | the arms double as front legs (B5, knuckle-walkers): thick pillars with an elbow, reaching z = 0 |
| leg_hl | short thick hind legs under the hips |
| tail, tail_tip | a long tail as two blocks (or none for an ape) |
| this animal | the arms double as front legs: `leg_fl` + `shin_fl`; long arms, the knuckles on z = 0 |

## Recognisable features (in order of importance)

1. black fur with a bare, pale face
2. big round ears
3. long arms
4. heavy brow ridge
5. no tail

## Colour map

- `fur`: body, arms and legs
- `face`: the bare face, ears, hands and feet
- `light`: the grey beard patch
- `eye`: eyes
