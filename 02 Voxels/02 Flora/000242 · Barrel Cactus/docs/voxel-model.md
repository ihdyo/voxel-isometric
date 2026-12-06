# 000242 · Barrel Cactus · voxel brief

*Ferocactus wislizeni* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#5E9A4A` | the ribbed green body |
| `spine` | `#C9503A` | the red hooked spines |
| `bloom` | `#F2B82A` | the yellow-orange flower ring |
| `dark` | `#3A6A3A` | the dark rib grooves |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 28–38 voxels (target 33) from the real size 1.5 m (height 1–2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: round, tough and sunny; no face: flora has none.
- Pose: Standing round with the flower ring on the top, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the body: a thick block on z = 0, with ribs or spines painted in flat stripes |
| head | the flower or the top: a block on the top of the body |
| arm_l | pads, arms or pups: blocks from the body (mirror to `arm_r`), optional |

## Recognisable features (in order of importance)

1. round ribbed body
2. long reddish hooked spines
3. ring of yellow flowers on top
4. deep pleats
5. squat shape

## Colour map

- `body`: the ribbed green body
- `spine`: the red hooked spines
- `bloom`: the yellow-orange flower ring
- `dark`: the dark rib grooves
