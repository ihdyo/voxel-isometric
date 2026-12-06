# 000297 · Rice · voxel brief

*Oryza sativa* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#6AAA3A` | the thin arching green leaves |
| `grain` | `#E8C84A` | the drooping golden panicle |
| `stem` | `#8AC25A` | the pale green stems |
| `water` | `#8AB8C8` | the flooded paddy water |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 26–34 voxels (target 30) from the real size 1.2 m (height 0.8–1.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: soft, bowed and golden; no face: flora has none.
- Pose: Standing as a few stems with the golden panicle drooping toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, tail, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the clump: a wide low block, or a stack of stems as blocks on z = 0 |
| wing_l | blades or leaves as flat slabs, leaning out (mirror to `wing_r`) |
| head, tail | the plume or the seed head on the top; a drooping blade as `tail` |

## Recognisable features (in order of importance)

1. drooping panicle of golden grains
2. thin arching green leaves
3. slim stems
4. flooded paddy base
5. low and bowing shape

## Colour map

- `leaf`: the thin arching green leaves
- `grain`: the drooping golden panicle
- `stem`: the pale green stems
- `water`: the flooded paddy water
