# 000057 · Platypus · voxel brief

*Ornithorhynchus anatinus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#7B3306` | dense waterproof dark-brown fur |
| `belly` | `#FEE685` | paler golden-buff underside |
| `bill` | `#45556C` | rubbery electroreceptive duck-like bill and webbed feet |
| `tail` | `#461901` | broad flat fat-storing beaver-like tail |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils |

Background (not modelled): `#9DE5D6` (soft mint).

## Size and pose

- Size: 23 × 14 × 7 voxels posed (L × W × H); longest side 23, budget 18–24 (target 21) from the real size 0.5 m (total length, 43–50 cm (males up to 60 cm)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, flipper_l, flipper_hl, head, beak, tail, tail_tip, flipper_r, flipper_hr.

## Personality, pose and expression

- Personality: quirky and inquisitive, nocturnal river detective.
- Pose: a sleek paddling glide, the webbed front feet spread and rowing (the left one forward), the hind feet trailing, the head turned to the camera with the wide duck bill tilted up, the broad paddle tail trailing and lifted a little.
- Expression: beady bright eyes with a white glint just behind the bill, a wide smile along the bill's edge, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, flipper_hl, head, beak, tail, tail_tip, flipper_r, flipper_hr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 8 | -3 to 3 | 1 to 5 |  |
| flipper_l | 6 to 8 | -6 to -4 | 0 to 1 | turned rz +22°; on body |
| flipper_hl | 0 to 2 | -6 to -4 | 0 to 1 | turned rz -16°; on body |
| head | 8 to 11 | -3 to 3 | 1 to 6 | turned rx +3°, ry -4°, rz -14°; on body |
| beak | 11 to 15 | -3 to 3 | 2 to 3 | turned ry -12°; on head |
| tail | -4 to 0 | -3 to 3 | 2 to 3 | turned ry +8°; on body |
| tail_tip | -6 to -4 | -2 to 2 | 2 to 3 | turned ry +6°; on tail |
| flipper_r | 6 to 8 | 4 to 6 | 0 to 1 | turned rz +8°; on body |
| flipper_hr | 0 to 2 | 4 to 6 | 0 to 1 | turned rz +16°; on body |

## Recognisable features (in order of importance)

1. the wide flat slate-grey duck bill
2. the broad flat paddle tail
3. the webbed front and hind feet
4. the sleek dark-brown waterproof body
5. the pale golden-buff belly

## Colour map

- `coat`: dense waterproof dark-brown fur
- `belly`: paler golden-buff underside
- `bill`: rubbery electroreceptive duck-like bill and webbed feet
- `tail`: broad flat fat-storing beaver-like tail
- `white`: the white of each eye
- `eye`: the pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
