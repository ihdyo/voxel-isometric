# 000280 · Corpse Flower · voxel brief

*Amorphophallus titanum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `spathe` | `#8A2A4A` | the deep red-purple frilly cup |
| `spike` | `#E8D8A0` | the tall pale spike |
| `leaf` | `#4A8A4A` | the giant umbrella leaf |
| `stalk` | `#7A8A5A` | the mottled green stalk |

Background (not modelled): `#B6E2B6` (leaf green): OKLCH lightness 0.87, chroma 0.076, hue 144.9: The leaf green is the complement of the spathe colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 34–46 voxels (target 40) from the real size 2.5 m (height 2–3 m when in bloom). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: giant, stinky and rare; no face: flora has none.
- Pose: Standing tall with the frilly cup open around the pale spike, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stem: a thick block on z = 0 (thicker than real, like a toy) |
| neck | the upper stem under the flower, so the flower can nod |
| head | the flower: a flat disc of petals as one or two blocks, with a centre colour painted flat, turned to the camera |
| wing_l | the leaves: one or two flat slabs from the stem (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. giant frilly red-purple cup
2. tall pale spike
3. huge umbrella-like leaf
4. mottled green stalk
5. towering shape

## Colour map

- `spathe`: the deep red-purple frilly cup
- `spike`: the tall pale spike
- `leaf`: the giant umbrella leaf
- `stalk`: the mottled green stalk
