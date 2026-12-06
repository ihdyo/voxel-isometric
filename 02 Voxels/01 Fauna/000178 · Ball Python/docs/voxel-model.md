# 000178 · Ball Python · voxel brief

*Python regius* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#6A4A2A` | the dark brown body |
| `blotch` | `#D9A441` | the golden-tan blotches |
| `belly` | `#F2E8D0` | the cream belly |
| `eye` | `#2A1A10` | the eyes |

Background (not modelled): `#A1DEFC` (cornflower): OKLCH lightness 0.869, chroma 0.075, hue 229.9: The cornflower is the complement of the skin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 24–32 voxels (target 28) from the real size 1.0 m (total length 1–1.5 m; posed coiled with the head reared, about 1 m on its longest side). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle, sniff).

## Personality, pose and expression

- Personality: shy, calm and curious.
- Pose: Coiled with the front of the body lifted in a soft curve, the tongue flicking, the head turned to the camera.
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

1. dark brown body with golden blotches
2. small head wider than the neck
3. coiled in a ball
4. smooth shiny scales
5. forked tongue

## Colour map

- `skin`: the dark brown body
- `blotch`: the golden-tan blotches
- `belly`: the cream belly
- `eye`: the eyes
