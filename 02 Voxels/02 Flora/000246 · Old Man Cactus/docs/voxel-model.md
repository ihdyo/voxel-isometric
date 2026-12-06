# 000246 · Old Man Cactus · voxel brief

*Cephalocereus senilis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `hair` | `#F2EFE8` | the long shaggy white hairs |
| `body` | `#6A9A4A` | the green stem showing through |
| `spine` | `#E8C85A` | the short yellow spines |
| `bloom` | `#E8A0B8` | the pink flowers |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the hair colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 6.0 m (height 5–15 m; a potted plant about 1 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: old, fuzzy and wise; no face: flora has none.
- Pose: Standing tall with the white hair lit and the top tipped toward the camera.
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

1. shaggy white hairs
2. tall green column
3. short yellow spines
4. pink night flowers
5. ribbed stem

## Colour map

- `hair`: the long shaggy white hairs
- `body`: the green stem showing through
- `spine`: the short yellow spines
- `bloom`: the pink flowers
