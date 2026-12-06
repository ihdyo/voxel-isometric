# 000166 · Mandarin Duck · voxel brief

*Aix galericulata* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#D9702A` | the orange cheek ruff and sail feathers |
| `head` | `#2E8B8B` | the green-teal crest and head |
| `chest` | `#6A3A5A` | the purple-maroon breast |
| `wing` | `#F4EBD9` | the white eye stripe and belly |

Background (not modelled): `#98E3EE` (river sky blue): OKLCH lightness 0.871, chroma 0.076, hue 207.5: The sky blue of river water; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 17–23 voxels (target 20) from the real size 0.45 m (length 41–49 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, waddle, flap).

## Personality, pose and expression

- Personality: dapper, calm and showy.
- Pose: Floating pose on land: standing with the sail feathers raised and the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `waddle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low boat-shaped box |
| neck | a block rising from the front of the body (long and curved for a swan) |
| head, beak | a small head with the bill of the brief |
| wing_l | folded slabs on the flanks, or half spread |
| tail | a short block at the rear, lifted |
| leg_l, foot_l | short legs and big flat webbed feet, on z = 0 |

## Recognisable features (in order of importance)

1. orange sail-like wing feathers
2. multicoloured crest and cheek ruff
3. white eye stripe
4. red bill
5. purple breast

## Colour map

- `body`: the orange cheek ruff and sail feathers
- `head`: the green-teal crest and head
- `chest`: the purple-maroon breast
- `wing`: the white eye stripe and belly
