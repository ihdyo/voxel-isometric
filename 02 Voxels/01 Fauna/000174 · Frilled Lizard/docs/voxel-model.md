# 000174 · Frilled Lizard · voxel brief

*Chlamydosaurus kingii* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#9A7B52` | the brown body |
| `frill` | `#E8872A` | the orange-red neck frill |
| `inner` | `#F5D56A` | the yellow frill edge and mouth |
| `eye` | `#2A1A10` | the eyes |

Background (not modelled): `#9AE1F3` (sky blue): OKLCH lightness 0.869, chroma 0.075, hue 215.4: The sky blue is the complement of the skin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 22–30 voxels (target 26) from the real size 0.8 m (total length 60–90 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: dramatic, bold and showy.
- Pose: Rearing up with the huge frill flared wide and the mouth open, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, jaw, tongue, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low box held off the ground on bowed legs |
| head | a big wedge-like box at the front; crests, frills and horns of the brief are blocks on it |
| leg_fl, leg_hl | stubby bowed legs out from the flanks, 2 × 2 or 3 × 3, feet flat on z = 0 |
| tail, tail_tip | a long tapering tail as two blocks |
| tongue | a thin forked block on the head, optional |
| this animal | the frill is a big flat disc on the neck (a `neck` section turning with the head) |

## Recognisable features (in order of importance)

1. huge round neck frill
2. upright stance on hind legs
3. long thin tail
4. bright mouth when open
5. spiky brown body

## Colour map

- `skin`: the brown body
- `frill`: the orange-red neck frill
- `inner`: the yellow frill edge and mouth
- `eye`: the eyes
