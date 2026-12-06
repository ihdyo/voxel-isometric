# 000153 · Rockhopper Penguin · voxel brief

*Eudyptes chrysocome* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#2A2F36` | the black back and flippers |
| `belly` | `#F5F2EA` | the white belly |
| `crest` | `#F2C94C` | the yellow eyebrow plumes |
| `eye` | `#D6282A` | the red eyes |

Background (not modelled): `#A9DCFE` (ocean cornflower): OKLCH lightness 0.871, chroma 0.071, hue 237.8: The cornflower of open ocean water; it sets off the back so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 19–25 voxels (target 22) from the real size 0.55 m (standing height 45–58 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, waddle, flap).

## Personality, pose and expression

- Personality: feisty, jumpy and cheeky.
- Pose: Mid-hop with the feet together, the flippers out and the yellow plumes flared, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `waddle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a tall upright box (a bowling pin in blocks) with the white belly |
| head, beak | a head box on top with the bill of the brief; the head markings painted flat |
| wing_l | flippers: flat slabs held out from the shoulders over a white flank so they read |
| tail | a tiny block behind |
| leg_l, foot_l | short stubby legs and flat feet, on z = 0 |

## Recognisable features (in order of importance)

1. yellow spiky eyebrow plumes
2. red eyes
3. short orange-red bill
4. black back, white belly
5. pink feet

## Colour map

- `back`: the black back and flippers
- `belly`: the white belly
- `crest`: the yellow eyebrow plumes
- `eye`: the red eyes
