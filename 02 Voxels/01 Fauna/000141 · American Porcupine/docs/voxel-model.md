# 000141 · American Porcupine · voxel brief

*Erethizon dorsatum* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `quill` | `#5A4B3C` | the dark brown quills and fur |
| `tip` | `#F2EAD2` | the pale quill tips |
| `face` | `#2F261F` | face, paws and nose |
| `eye` | `#150F0B` | eyes |

Background (not modelled): `#B6E2B6` (forest leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green of forest leaves; it sets off the quill so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 23–31 voxels (target 27) from the real size 0.9 m (head-and-body 60–90 cm including the tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: slow, prickly and unbothered.
- Pose: Waddling with one forepaw lifted, the quills raised along the back, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one big box, about 40–45 % of the longest side long and 25–30 % of it tall |
| head | one big box high on the front of the body, as wide as the body or nearly, about a quarter of the length |
| muzzle | a smaller box on the head's front; the nose is a dark row on its top front edge |
| ear_l | small blocks on the head's top corners, mirrored to `ear_r` |
| leg_fl, leg_hl | thick pillars, 3 × 3 or thicker, all four reaching z = 0; add a shin (`shin_fl`, `shin_hl`) when a leg is longer than about 8 voxels |
| tail, tail_tip | one or two blocks from the rump, raised or curled in the pose |
| this animal | the quills are flat painted stripes and pale tips on the back and tail, not separate spikes |

## Recognisable features (in order of importance)

1. back covered in sharp quills
2. round dark face with a blunt nose
3. stocky hunched body
4. strong curved claws
5. thick, quill-covered tail

## Colour map

- `quill`: the dark brown quills and fur
- `tip`: the pale quill tips
- `face`: face, paws and nose
- `eye`: eyes
