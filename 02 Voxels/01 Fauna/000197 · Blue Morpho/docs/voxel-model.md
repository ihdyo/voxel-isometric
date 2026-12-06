# 000197 · Blue Morpho · voxel brief

*Morpho menelaus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `wing` | `#2E7FE0` | the vivid blue wings |
| `edge` | `#1E1A24` | the black wing edges and tips |
| `body` | `#5A3A28` | the dark brown body |
| `spot` | `#F2EFE6` | the white dots along the edge |

Background (not modelled): `#FAC9A3` (apricot): OKLCH lightness 0.87, chroma 0.075, hue 59.4: The apricot is the complement of the wing colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.15 m (wingspan 12–20 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: dreamy, flashy and light.
- Pose: Wings spread open and tilted to the camera, the antennae up, in the middle of a flap.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, horn_l, wing_l, leg_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a small thin box (the thorax and abdomen) |
| head | a small block with the eyes painted flat, and `horn_l` antennae |
| wing_l | big flat slabs laid out sideways (spread wings, B5), the markings painted flat, mirrored |
| leg_l | thin legs under the body |

## Recognisable features (in order of importance)

1. brilliant metallic-blue wings
2. black wing edges with white dots
3. dark brown body
4. short antennae
5. big wings

## Colour map

- `wing`: the vivid blue wings
- `edge`: the black wing edges and tips
- `body`: the dark brown body
- `spot`: the white dots along the edge
