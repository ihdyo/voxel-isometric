# 000177 · Green Anaconda · voxel brief

*Eunectes murinus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#5C6B3A` | the olive-green body |
| `blotch` | `#2A2A1F` | the big dark oval blotches |
| `belly` | `#D9D2A8` | the cream belly and lips |
| `eye` | `#C9962A` | the eyes |

Background (not modelled): `#A4E5CB` (swamp mint): OKLCH lightness 0.871, chroma 0.075, hue 167.9: The mint of swamp water; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 37–49 voxels (target 43) from the real size 3.0 m (total length 3–6 m; posed coiled with the head reared, about 3 m on its longest side). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle, sniff).

## Personality, pose and expression

- Personality: heavy, patient and unbothered.
- Pose: Coiled with the front of the body reared up in an S-curve, the tongue flicking, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`, `sniff`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, tongue, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the coil: a wide low block (or a stacked spiral of two or three blocks) on z = 0 |
| neck | the reared upper body, a thick block rising from the coil (with the hood if the species has one) |
| head | a flat wedge box on the neck, wider than the neck |
| tongue | a thin forked block on the head's front |
| tail, tail_tip | the rest of the body trailing from the coil, as two blocks |

## Recognisable features (in order of importance)

1. thick olive body with dark oval blotches
2. flat broad head with eyes on top
3. cream belly and lips
4. coiled body
5. forked tongue

## Colour map

- `skin`: the olive-green body
- `blotch`: the big dark oval blotches
- `belly`: the cream belly and lips
- `eye`: the eyes
