# 000245 · Golden Barrel Cactus · voxel brief

*Echinocactus grusonii* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#6AA03A` | the green ribbed body |
| `spine` | `#F2C230` | the golden-yellow spines |
| `wool` | `#F5ECC8` | the woolly crown |
| `dark` | `#3E6A2E` | the dark rib grooves |

Background (not modelled): `#B5D8FE` (cornflower): OKLCH lightness 0.87, chroma 0.065, hue 250.7: The cornflower is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 22–30 voxels (target 26) from the real size 0.8 m (height 0.5–1 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: round, golden and prickly; no face: flora has none.
- Pose: Sitting round with the golden spines catching the light, tipped toward the camera.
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
2. golden-yellow spines along the ribs
3. woolly crown
4. yellow flowers
5. big squat shape

## Colour map

- `body`: the green ribbed body
- `spine`: the golden-yellow spines
- `wool`: the woolly crown
- `dark`: the dark rib grooves
