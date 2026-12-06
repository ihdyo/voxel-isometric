# 000155 · Great Horned Owl · voxel brief

*Bubo virginianus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `feather` | `#8A6F4F` | the mottled brown body |
| `face` | `#D9B38A` | the tan facial disc |
| `breast` | `#EFE6D3` | the pale barred chest |
| `eye` | `#F2C230` | the yellow eyes |

Background (not modelled): `#D4CDFE` (dusk lavender): OKLCH lightness 0.87, chroma 0.068, hue 291.5: The lavender of the evening sky; it sets off the feather so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 20–26 voxels (target 23) from the real size 0.6 m (standing height 46–63 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: wise, still and a bit grumpy.
- Pose: Perched upright with the head turned to the camera, the wings slightly open, the feather tufts raised.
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

1. two feather horn tufts
2. big round yellow eyes
3. round face disc
4. barred chest
5. strong talons

## Colour map

- `feather`: the mottled brown body
- `face`: the tan facial disc
- `breast`: the pale barred chest
- `eye`: the yellow eyes
