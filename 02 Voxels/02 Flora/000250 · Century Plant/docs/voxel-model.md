# 000250 · Century Plant · voxel brief

*Agave americana* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#6A9A8A` | the thick blue-green leaves |
| `edge` | `#E8D8A0` | the pale spiny edges |
| `tip` | `#5A4A3A` | the dark terminal spine |
| `stalk` | `#9AB060` | the tall flower stalk |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 31–43 voxels (target 37) from the real size 2.0 m (height 1.5–2 m; the flower spike up to 8 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: big, patient and sharp; no face: flora has none.
- Pose: Standing as a wide rosette with the long tip spines out, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stem or the heart: a short thick block on z = 0 |
| wing_l | the leaves: a ring of broad flat slabs out and up from the body (mirror to `wing_r`; two pairs, one higher), the tips and edges painted flat |
| head | the flower spike, the bud or the heart on the top, optional |

## Recognisable features (in order of importance)

1. wide rosette of thick leaves
2. blue-green colour
3. sharp teeth along the edges
4. dark tip spine
5. tall flower stalk

## Colour map

- `leaf`: the thick blue-green leaves
- `edge`: the pale spiny edges
- `tip`: the dark terminal spine
- `stalk`: the tall flower stalk
