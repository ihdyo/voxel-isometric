# 000294 · Sugarcane · voxel brief

*Saccharum officinarum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `stalk` | `#7AAA3A` | the thick green-purple jointed stalks |
| `leaf` | `#4F9A3A` | the long arching leaves |
| `node` | `#A84A6A` | the purple node rings |
| `plume` | `#F2EFE0` | the silky white plume |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the stalk colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 42–56 voxels (target 49) from the real size 4.0 m (height 2–6 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sweet, tall and breezy; no face: flora has none.
- Pose: Standing tall with the arching leaves swaying, tipped toward the camera.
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

1. thick jointed stalks
2. long arching sword-shaped leaves
3. purple node rings
4. feathery plume
5. tall straight shape

## Colour map

- `stalk`: the thick green-purple jointed stalks
- `leaf`: the long arching leaves
- `node`: the purple node rings
- `plume`: the silky white plume
