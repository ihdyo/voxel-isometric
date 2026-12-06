# 000154 · Blue-footed Booby · voxel brief

*Sula nebouxii* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#8A6B52` | the brown back and wings |
| `belly` | `#F7F3EA` | the white belly and head streaks |
| `feet` | `#2D8FE0` | the bright blue feet |
| `bill` | `#8DA0B5` | the blue-grey bill |

Background (not modelled): `#EBD19C` (honey gold): OKLCH lightness 0.87, chroma 0.075, hue 84.7: The honey gold of sunlit Galápagos sand; it sets off the blue feet and the brown back.

## Size and pose

- Size: the longest side is the length; budget 22–30 voxels (target 26) from the real size 0.8 m (length 76–84 cm; wingspan 1.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: goofy, proud and showy.
- Pose: Strutting with one big blue foot lifted high, the wings half open, the head turned to the camera.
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

1. bright blue feet
2. white belly, brown back and wings
3. long pointed bill and wings
4. streaked white head
5. yellow eyes with a dark mask

## Colour map

- `back`: the brown back and wings
- `belly`: the white belly and head streaks
- `feet`: the bright blue feet
- `bill`: the blue-grey bill
