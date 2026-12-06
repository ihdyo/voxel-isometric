# 000111 · Brown Bear · voxel brief

*Ursus arctos* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#7A5230` | body, head and legs |
| `hump` | `#5B3A22` | shoulder hump, ears and paws |
| `light` | `#C9A877` | muzzle and frosted shoulder tips |
| `eye` | `#1F1712` | eyes and nose |

Background (not modelled): `#B6E2B6` (forest leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green of forest leaves; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 34–46 voxels (target 40) from the real size 2.5 m (body length 1.4–2.8 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: strong, curious and unhurried.
- Pose: A heavy stride with the near foreleg lifted, the nose up sniffing, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, horn_l, tusk_l, leg_fl, leg_hl, tail.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one huge box: the heavy animal's mass, about half of the length and as tall as 40 % of it |
| head | one big box nearly as wide as the body (heavy animals have heavy heads), low and forward on the shoulders |
| muzzle, horn_l, tusk_l | the snout, the horn(s) or the tusks of the brief as separate blocks on the head, mirrored where paired |
| ear_l | small blocks on the head's top corners (the elephant's are big flat slabs) |
| leg_fl, leg_hl | pillars 4 × 4 or 5 × 5, short and straight, all on z = 0 (no knees: heavy animals walk on stiff legs) |
| tail | a short block on the rump |

## Recognisable features (in order of importance)

1. big shoulder hump
2. broad round head with a dished face
3. thick brown coat
4. huge long-clawed paws
5. short round ears

## Colour map

- `fur`: body, head and legs
- `hump`: shoulder hump, ears and paws
- `light`: muzzle and frosted shoulder tips
- `eye`: eyes and nose
