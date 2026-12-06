# 000182 · Tomato Frog · voxel brief

*Dyscophus antongilii* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#E04A2A` | the tomato-red body |
| `belly` | `#F7E2C0` | the cream belly and throat |
| `dark` | `#8A2A1A` | the darker red back shading |
| `eye` | `#2A1A10` | the eyes |

Background (not modelled): `#A4E5CB` (swamp mint): OKLCH lightness 0.871, chroma 0.075, hue 167.9: The mint of swamp water; it sets off the skin so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.1 m (female up to 10 cm long). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `hopper` (pose, idle, hop).

## Personality, pose and expression

- Personality: round, dramatic and a little puffed up.
- Pose: Crouched to hop with the body puffed and the head turned to the camera, the hind legs folded.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): head, body, leg_fl, leg_hl, shin_hl.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a squat box, as wide as long |
| head | a wide flat box with the eyes on its top (B4: frog) |
| leg_fl | short arms in one piece, no elbow, on the chest |
| leg_hl, shin_hl | two flat boards hinged like a clapperboard, inset in the flanks |

## Recognisable features (in order of importance)

1. round plump tomato-red body
2. wide flat mouth
3. big dark eyes
4. short stubby legs
5. cream belly

## Colour map

- `skin`: the tomato-red body
- `belly`: the cream belly and throat
- `dark`: the darker red back shading
- `eye`: the eyes
