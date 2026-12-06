# 000192 · Seven-spot Ladybird · voxel brief

*Coccinella septempunctata* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `shell` | `#D8312B` | the red wing cases |
| `black` | `#1A1A1D` | the seven spots, head and legs |
| `white` | `#F5F1E8` | the white patches by the head |
| `dome` | `#B52824` | the darker shading under the shell |

Background (not modelled): `#C8DEA8` (meadow lime): OKLCH lightness 0.871, chroma 0.076, hue 125.9: The lime of a spring meadow; it sets off the shell so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.008 m (length 7–8 mm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: tiny, round and cheerful.
- Pose: Crawling with the front legs lifted and the dome shell shiny, the head turned to the camera.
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

1. round red shell with seven black spots
2. black head with two white patches
3. short black legs
4. short antennae
5. domed back

## Colour map

- `shell`: the red wing cases
- `black`: the seven spots, head and legs
- `white`: the white patches by the head
- `dome`: the darker shading under the shell
