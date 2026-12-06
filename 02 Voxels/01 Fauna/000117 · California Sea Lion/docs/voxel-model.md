# 000117 · California Sea Lion · voxel brief

*Zalophus californianus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#7A5236` | body and flippers |
| `dark` | `#3C281C` | flippers, whiskers and nose |
| `crest` | `#9A7048` | the male's forehead bump |
| `eye` | `#120C08` | eyes |

Background (not modelled): `#A9DCFE` (ocean cornflower): OKLCH lightness 0.871, chroma 0.071, hue 237.8: The cornflower of open ocean water; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 34–46 voxels (target 40) from the real size 2.4 m (body length 1.5–2.4 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, waddle).

## Personality, pose and expression

- Personality: playful, noisy and show-offy.
- Pose: Propped up on its front flippers with the head and nose lifted, the head turned to the camera as if to bark.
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

1. sleek brown torpedo body
2. long front flippers that prop it up
3. small ear flaps
4. long whiskers
5. domed forehead on a male

## Colour map

- `fur`: body and flippers
- `dark`: flippers, whiskers and nose
- `crest`: the male's forehead bump
- `eye`: eyes
