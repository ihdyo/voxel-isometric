# 000292 · Moso Bamboo · voxel brief

*Phyllostachys edulis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `stalk` | `#5AAA4A` | the green jointed stalks |
| `leaf` | `#6AB04A` | the narrow pointed leaves |
| `node` | `#C9B060` | the pale node rings |
| `dark` | `#2E6A3A` | the shaded stalk sides |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the stalk colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 14.0 m (height 10–20 m; posed shorter, as a stand about 14 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: straight, fast and calm; no face: flora has none.
- Pose: Standing as a few tall stalks with the leaf branches drooping, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stalk: a slim tall block on z = 0 with node rings painted |
| trunk_1 | the upper stalk, so it can lean |
| head | the ear, the plume, the flower head or the fruit |
| wing_l | long leaves as flat slabs arching out from the stalk (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. tall straight jointed stalks
2. pale node rings
3. narrow pointed leaves
4. drooping leafy branches
5. hollow stalks

## Colour map

- `stalk`: the green jointed stalks
- `leaf`: the narrow pointed leaves
- `node`: the pale node rings
- `dark`: the shaded stalk sides
