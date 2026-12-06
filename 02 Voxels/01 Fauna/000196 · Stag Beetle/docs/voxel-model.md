# 000196 · Stag Beetle · voxel brief

*Lucanus cervus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#4A2E22` | the dark brown wing cases and body |
| `jaw` | `#7A3E22` | the reddish-brown antler-like jaws |
| `leg` | `#3A2418` | the dark legs |
| `shine` | `#8A5A3C` | the lighter shine on the shell |

Background (not modelled): `#BDE1B1` (woodland leaf green): OKLCH lightness 0.871, chroma 0.075, hue 137.9: The leaf green of woodland shade; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.07 m (male length about 7 cm with the jaws). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: proud, slow and strong.
- Pose: Rearing up on the hind legs with the big jaws wide open, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, torso, head, jaw, horn_l, leg_fl, leg_hl, arm_l, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the abdomen or wing cases: a big dome-shaped box |
| torso | the thorax (pronotum) as a box at the front of the body |
| head, jaw | a head block with the mandibles or horns of the brief as `jaw` (opens like a pincer) or `horn_l` |
| leg_fl, leg_hl, arm_l | six legs (B5): the front, the middle (`arm_l`) and the hind pair, thin blocks on z = 0 |
| wing_l | folded wing covers as flat slabs on the body's top, optional |

## Recognisable features (in order of importance)

1. huge antler-like jaws
2. glossy dark brown wing cases
3. broad head
4. strong legs
5. short elbowed antennae

## Colour map

- `body`: the dark brown wing cases and body
- `jaw`: the reddish-brown antler-like jaws
- `leg`: the dark legs
- `shine`: the lighter shine on the shell
