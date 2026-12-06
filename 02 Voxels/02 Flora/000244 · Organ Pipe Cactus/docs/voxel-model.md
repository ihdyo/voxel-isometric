# 000244 · Organ Pipe Cactus · voxel brief

*Stenocereus thurberi* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#4F8A5A` | the green ribbed columns |
| `dark` | `#2E5E3E` | the shaded rib grooves |
| `spine` | `#3A3A30` | the short dark spines |
| `bloom` | `#F2E0EE` | the pale pink night flowers |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the body colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 45–56 voxels (target 53) from the real size 5.0 m (height 3–7 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: tall, steady and spiky; no face: flora has none.
- Pose: Standing tall with the columns upright and the crown tipped toward the camera.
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

1. many upright ribbed columns
2. one wide base
3. short dark spines
4. pale night flowers
5. tall shape

## Colour map

- `body`: the green ribbed columns
- `dark`: the shaded rib grooves
- `spine`: the short dark spines
- `bloom`: the pale pink night flowers
