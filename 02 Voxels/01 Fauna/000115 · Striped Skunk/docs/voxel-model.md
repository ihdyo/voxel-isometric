# 000115 · Striped Skunk · voxel brief

*Mephitis mephitis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#26211F` | body, legs and face |
| `stripe` | `#F7F3EA` | the two white back stripes and the nose stripe |
| `tail` | `#EFEBE3` | the white-streaked tail |
| `eye` | `#0F0D0C` | eyes |

Background (not modelled): `#C8DEA8` (meadow lime): OKLCH lightness 0.871, chroma 0.076, hue 125.9: The lime of a spring meadow; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 20–28 voxels (target 24) from the real size 0.7 m (head-and-body 0.4–0.5 m plus a 0.2–0.3 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: calm, polite and a little smug.
- Pose: Strolling with the tail raised over the back like a flag, the head turned to the camera.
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

## Recognisable features (in order of importance)

1. black body with two white stripes
2. big bushy white-streaked tail
3. small head with a white nose stripe
4. short legs
5. tiny ears

## Colour map

- `coat`: body, legs and face
- `stripe`: the two white back stripes and the nose stripe
- `tail`: the white-streaked tail
- `eye`: eyes
