# 000299 · Papyrus · voxel brief

*Cyperus papyrus* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `stem` | `#5AAA4A` | the thick triangular green stems |
| `mop` | `#7AB84A` | the mops of thin green threads |
| `base` | `#9A8A5A` | the brown base sheaths |
| `water` | `#8AB8C8` | the swamp water |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the stem colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 37–49 voxels (target 43) from the real size 3.0 m (height 2–5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: graceful, tall and ancient; no face: flora has none.
- Pose: Standing as a clump of tall stems with the mops swaying, tipped toward the camera.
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

1. tall triangular green stems
2. round mops of thin threads
3. dense clump
4. swamp base
5. graceful shape

## Colour map

- `stem`: the thick triangular green stems
- `mop`: the mops of thin green threads
- `base`: the brown base sheaths
- `water`: the swamp water
