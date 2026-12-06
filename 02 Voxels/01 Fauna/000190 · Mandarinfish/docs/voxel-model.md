# 000190 · Mandarinfish · voxel brief

*Synchiropus splendidus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#2E7BC9` | the blue swirled body |
| `swirl` | `#EE7A2B` | the orange swirls |
| `belly` | `#F2E9B8` | the pale belly |
| `fin` | `#7DBE5A` | the green-yellow fins |

Background (not modelled): `#DFC8FD` (lavender): OKLCH lightness 0.869, chroma 0.076, hue 304.6: The lavender is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.07 m (length 6–8 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: tiny, showy and shy.
- Pose: Hovering just above the reef with the wide fan-like fins spread, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`. Options: `{"tail_side": 1}`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, flipper_l, tail, tail_tip, flukes.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a deep box, the main mass (a dorsal fin is part of it, a block on its top) |
| head | a box at the front with the mouth painted flat |
| flipper_l | pectoral fins: flat slabs out from the sides, mirrored |
| tail, tail_tip, flukes | the tail narrows then ends in a tail fin (`flukes`), vertical, so the tail sweeps side to side |

## Recognisable features (in order of importance)

1. wavy orange and blue swirls
2. chunky little body
3. wide fan-like fins
4. green-blue head
5. no scales

## Colour map

- `body`: the blue swirled body
- `swirl`: the orange swirls
- `belly`: the pale belly
- `fin`: the green-yellow fins
