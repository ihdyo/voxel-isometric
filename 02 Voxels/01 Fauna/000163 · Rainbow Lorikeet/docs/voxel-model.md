# 000163 · Rainbow Lorikeet · voxel brief

*Trichoglossus moluccanus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#2E9E54` | the green back, wings and tail |
| `chest` | `#F2A12B` | the orange-yellow chest |
| `head` | `#2F57C9` | the blue head |
| `bill` | `#E8502A` | the orange-red bill |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–20 voxels (target 17) from the real size 0.3 m (length 25–30 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: loud, lively and colourful.
- Pose: Perched with the wings half open and one claw lifted, the blue head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, beak, wing_l, tail, leg_l, foot_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a tall upright box: the bird stands like the toucan, the body about as tall as it is long |
| head | one big box on the top front of the body, as big as the body is wide, with the crest or the colours of the brief |
| beak | a box (or two stepped boxes) on the head's front, as the species' beak: a thick bill, a hook, a dagger |
| wing_l | flat slabs folded along the flanks (spread out for a bird of prey in the pose), mirrored |
| tail | a block behind the body (long for a long-tailed bird) |
| leg_l, foot_l | thin 1 × 1 or 2 × 2 legs and a flat foot block, both on z = 0 |

## Recognisable features (in order of importance)

1. blue head
2. orange-red bill
3. green back and wings
4. orange-yellow chest
5. bright eyes

## Colour map

- `body`: the green back, wings and tail
- `chest`: the orange-yellow chest
- `head`: the blue head
- `bill`: the orange-red bill
