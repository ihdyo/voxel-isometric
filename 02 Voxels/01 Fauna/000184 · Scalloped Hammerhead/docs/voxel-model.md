# 000184 · Scalloped Hammerhead · voxel brief

*Sphyrna lewini* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#7E8A96` | the grey-brown back and sides |
| `belly` | `#F2F2EE` | the white underside |
| `fin` | `#5A6670` | the darker fin tips |
| `eye` | `#1A1A1E` | the eyes |

Background (not modelled): `#A9DCFE` (ocean cornflower): OKLCH lightness 0.871, chroma 0.071, hue 237.8: The cornflower of open ocean water; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 37–49 voxels (target 43) from the real size 3.0 m (length 2.5–3.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim, yawn).

## Personality, pose and expression

- Personality: calm, curious and a little odd.
- Pose: Banking in a gentle turn with the hammer head level and turned to the camera, the tail swept to one side.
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

1. wide hammer-shaped head with an eye at each tip
2. tall first dorsal fin
3. slate-grey back and white belly
4. long crescent tail
5. pointed pectoral fins

## Colour map

- `body`: the grey-brown back and sides
- `belly`: the white underside
- `fin`: the darker fin tips
- `eye`: the eyes
