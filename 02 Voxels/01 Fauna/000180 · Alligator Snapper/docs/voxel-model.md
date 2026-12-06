# 000180 · Alligator Snapper · voxel brief

*Macrochelys temminckii* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `shell` | `#5A5448` | the ridged brown-grey shell |
| `skin` | `#6E6A52` | the head and legs |
| `beak` | `#3A362D` | the hooked beak |
| `tongue` | `#E88A9A` | the pink worm-like lure |

Background (not modelled): `#98E3EE` (river sky blue): OKLCH lightness 0.871, chroma 0.076, hue 207.5: The sky blue of river water; it sets off the shell so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 22–30 voxels (target 26) from the real size 0.8 m (shell length 50–80 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: patient, ancient and grumpy.
- Pose: Crawling with the big head raised and the beak open, the head turned to the camera, one foreleg lifted.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, neck, head, beak, leg_fl, leg_hl, tail.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the shell: a wide domed box (a high step in the middle, a low rim), the biggest part |
| neck, head, beak | a thick neck out of the front, a big head box, the hooked beak on its front |
| leg_fl, leg_hl | thick stumpy legs under the shell's rim, feet on z = 0 |
| tail | a short block at the back |

## Recognisable features (in order of importance)

1. three ridges along the shell
2. big head with a hooked beak
3. pink worm-like tongue lure
4. long spiky tail
5. brown-grey rough shell

## Colour map

- `shell`: the ridged brown-grey shell
- `skin`: the head and legs
- `beak`: the hooked beak
- `tongue`: the pink worm-like lure
