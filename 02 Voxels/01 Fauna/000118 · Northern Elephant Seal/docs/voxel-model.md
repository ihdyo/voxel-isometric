# 000118 · Northern Elephant Seal · voxel brief

*Mirounga angustirostris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#9A8A78` | the grey-brown hide |
| `light` | `#CBBFAF` | chest, belly and the scarred neck |
| `dark` | `#4A3E34` | flippers and neck scars |
| `eye` | `#120E0B` | eyes |

Background (not modelled): `#9AE2F2` (coastal sky blue): OKLCH lightness 0.871, chroma 0.075, hue 213.1: The sky blue of a sunny coast; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 42–56 voxels (target 50) from the real size 4.2 m (males up to 4.2 m, females 2.6–3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, waddle).

## Personality, pose and expression

- Personality: heavy, grumpy and booming.
- Pose: Rearing up on its front flippers with the big nose lifted and the head turned to the camera, mouth open mid-roar.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `waddle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, flipper_l, flipper_hl, tail.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long thick box (a torpedo with a rounded back in blocks), lying on z = 0 |
| head | one big box at the front, as wide as the body's front, with a muzzle block |
| flipper_l | front flippers: flat slabs from the shoulders, out to the sides and propping the chest |
| flipper_hl | hind flippers: flat slabs at the back, trailing behind the body (a sea lion folds them forward) |
| tail | a tiny block, or none |

## Recognisable features (in order of importance)

1. huge grey-brown torpedo body
2. big hanging nose (males)
3. short front flippers
4. thick scarred neck
5. round dark eyes

## Colour map

- `skin`: the grey-brown hide
- `light`: chest, belly and the scarred neck
- `dark`: flippers and neck scars
- `eye`: eyes
