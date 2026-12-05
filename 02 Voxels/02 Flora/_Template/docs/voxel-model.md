# {{CODE}} · {{COMMON}} · voxel brief

*{{SCIENTIFIC}}* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `main` | `#3F8F4F` | the trunk or stem, the main mass |
| `dark` | `#2A6A3B` | ribs, stripes, shadows |
| `light` | `#F5F5F4` | flowers |
| `accent` | `#FACC15` | flower centres, fruit |

Background (not modelled): `#ACDCF5` (its name, e.g. sky blue): OKLCH lightness 0.87, chroma 0.075, the hue chosen for
the plant (its habitat, or the complement of its main colour); `vf_color.background(hue, 0.87, 0.075)`.

## Size and pose

- Size: the posed longest side inside the budget from the real size (`vf.py check` prints it): target 28 × L^0.4 voxels
  for a real height of L metres (`animal.json → look.size`), at most 56. Width odd, centred on y = 0.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled
  symmetric where it is symmetric, mirrored, then posed at the joints.

## Personality and pose

- Personality: two or three words (cheerful, patient, proud, shy …). Flora has no face.
- Pose: what the joints do (a lean in the upper trunk, one branch higher, the flower turned to the camera); every turn
  under 40°, most under 15°.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: `sitter`, actions `pose` and `idle` (a gentle sway) until flora has its own motion plan.
- Sections, named as in `_for human_/key-prompt.md` Part C: `body` (trunk or main stem), `trunk_1` … (stacked stem
  segments), `neck` (a thin stem), `head` (the flower, fruit or crown), `arm_l` (branches, pads, big leaves; `arm_r` by the
  mirror), `wing_l` (spread leaves), `tail` (a hanging vine), `mane` (a tuft of foliage). Only the stems in
  `vf_standards.SECTION_STEMS` (`vf.py check` rejects others).

## Proportions (from the photos, in voxels)

| Part | x from–to | y half-width | z from–to | Notes |
|---|---|---|---|---|
| body | | | | |
| trunk_1 | | | | |
| head | | | | |
| arm_l | | | | |

## Recognisable features (3–5, in order of importance)

1. …
2. …
3. …

## Colour map

- `main`: …
- `dark`: …
- `light`: …
- `accent`: …

## Photos used

- `assets/photos/01-….jpg`: …
