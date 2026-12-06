# 000152 · King Penguin · voxel brief

*Aptenodytes patagonicus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#3A4048` | the blue-grey back and flippers |
| `belly` | `#F4F1E8` | the white belly |
| `patch` | `#F29E1B` | the orange ear patches and chest |
| `bill` | `#E6753A` | the bill's orange stripe |

Background (not modelled): `#9DE0F8` (glacier sky blue): OKLCH lightness 0.87, chroma 0.075, hue 222.3: The sky blue of sea ice and glacier; it sets off the back so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 23–31 voxels (target 27) from the real size 0.95 m (standing height 0.85–0.95 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, waddle, flap).

## Personality, pose and expression

- Personality: elegant, proud and calm.
- Pose: Standing tall with the flippers held out and the head turned to the camera, one foot slightly forward.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `waddle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a tall upright box (a bowling pin in blocks) with the white belly |
| head, beak | a head box on top with the bill of the brief; the head markings painted flat |
| wing_l | flippers: flat slabs held out from the shoulders over a white flank so they read |
| tail | a tiny block behind |
| leg_l, foot_l | short stubby legs and flat feet, on z = 0 |

## Recognisable features (in order of importance)

1. orange-gold ear patches
2. slender bill with an orange stripe
3. white belly, grey-black back
4. flippers held out
5. upright stance

## Colour map

- `back`: the blue-grey back and flippers
- `belly`: the white belly
- `patch`: the orange ear patches and chest
- `bill`: the bill's orange stripe
