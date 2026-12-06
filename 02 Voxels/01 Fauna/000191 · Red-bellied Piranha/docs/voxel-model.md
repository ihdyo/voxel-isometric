# 000191 · Red-bellied Piranha · voxel brief

*Pygocentrus nattereri* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#8A98A8` | the silver-grey back and sides |
| `belly` | `#D9462E` | the red-orange belly |
| `fin` | `#6A7684` | the darker fins |
| `eye` | `#E0B63A` | the golden eyes |

Background (not modelled): `#98E3EE` (river sky blue): OKLCH lightness 0.871, chroma 0.076, hue 207.5: The sky blue of river water; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.25 m (length 20–30 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: fierce-looking, snappy and shy.
- Pose: Cruising with the jaw slightly open to show the teeth and the tail swept to one side, the eye turned to the camera.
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

1. strong blunt jaw with triangular teeth
2. red-orange belly
3. deep silver-grey body
4. forked tail
5. big golden eye

## Colour map

- `body`: the silver-grey back and sides
- `belly`: the red-orange belly
- `fin`: the darker fins
- `eye`: the golden eyes
