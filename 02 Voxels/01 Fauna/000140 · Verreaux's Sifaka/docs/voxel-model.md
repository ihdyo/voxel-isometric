# 000140 · Verreaux's Sifaka · voxel brief

*Propithecus verreauxi* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fur` | `#F5F0E6` | the white body and tail |
| `cap` | `#6A4A32` | the chocolate-brown cap |
| `face` | `#2A2420` | the black bare face |
| `eye` | `#D9A81E` | the big orange eyes |

Background (not modelled): `#BDE1B1` (woodland leaf green): OKLCH lightness 0.871, chroma 0.075, hue 137.9: The leaf green of woodland shade; it sets off the fur so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 24–32 voxels (target 28) from the real size 1.0 m (head-and-body 40–45 cm plus a 0.55 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `hopper` (pose, idle, hop).

## Personality, pose and expression

- Personality: light, springy and graceful.
- Pose: Caught mid-bound with the arms held up and the long tail curled behind, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, torso, head, muzzle, ear_l, leg_fl, leg_hl, shin_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the lower body: a big box with the hind legs on its flanks and the tail to the ground |
| torso | a smaller upper body on `body`, hinged at the waist, carrying the forepaws and the head |
| head | one big box on the torso, with a muzzle block |
| ear_l | upright blocks on the head's top, mirrored |
| leg_fl | small forepaws on the chest |
| leg_hl, shin_hl | the clapperboard hind leg (B4): a thigh slab on the flank and a long lower board at an angle |
| tail, tail_tip | a thick tail reaching the ground behind |
| this animal | sideways hop on the hind legs: build the hind legs as a clapperboard |

## Recognisable features (in order of importance)

1. snow-white fur
2. chocolate cap
3. black face with big orange eyes
4. long white tail
5. long legs for leaping

## Colour map

- `fur`: the white body and tail
- `cap`: the chocolate-brown cap
- `face`: the black bare face
- `eye`: the big orange eyes
