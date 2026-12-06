# 000248 · Bunny Ear Cactus · voxel brief

*Opuntia microdasys* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pad` | `#6AA04A` | the flat oval green pads |
| `dot` | `#F2E8C0` | the fuzzy pale dots |
| `bloom` | `#F2C82A` | the yellow flowers |
| `dark` | `#3E6E3A` | the shaded pad edges |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the pad colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 18–24 voxels (target 21) from the real size 0.5 m (height 40–60 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: soft-looking, cute and sneaky; no face: flora has none.
- Pose: Standing with pairs of pads like ears and the yellow flowers open, tipped toward the camera.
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

1. pairs of flat oval pads like bunny ears
2. rows of fuzzy dots
3. small yellow flowers
4. bushy low shape
5. green and pale colours

## Colour map

- `pad`: the flat oval green pads
- `dot`: the fuzzy pale dots
- `bloom`: the yellow flowers
- `dark`: the shaded pad edges
