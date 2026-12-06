# 000185 · Whale Shark · voxel brief

*Rhincodon typus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#4E6E8E` | the blue-grey back and sides |
| `spot` | `#F5F2E6` | the white spots and stripes |
| `belly` | `#DAD8CC` | the pale belly |
| `dark` | `#2E4660` | the dark fins and mouth line |

Background (not modelled): `#A2E5CD` (tropical mint): OKLCH lightness 0.87, chroma 0.075, hue 170.2: The mint of tropical shallows; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 48–56 voxels (target 56) from the real size 10.0 m (length 10–12 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim, yawn).

## Personality, pose and expression

- Personality: gentle, huge and unbothered.
- Pose: Gliding with the wide mouth slightly open and the tail swept to one side, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`, `yawn`. Options: `{"tail_side": 1}`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, snout, jaw, flipper_l, tail, tail_tip, flukes.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long thick torpedo of blocks; the dorsal fin a block on its top |
| head, snout, jaw | a wedge head with a separate `jaw` that opens |
| flipper_l | big pectoral fins, mirrored |
| tail, tail_tip, flukes | the tail and a crescent tail fin, vertical |

## Recognisable features (in order of importance)

1. wide flat head with the mouth across the front
2. blue-grey back covered in white spots
3. pale stripes along the sides
4. three ridges along each flank
5. crescent tail

## Colour map

- `body`: the blue-grey back and sides
- `spot`: the white spots and stripes
- `belly`: the pale belly
- `dark`: the dark fins and mouth line
