# 000061 · Sunda Pangolin · voxel brief

*Manis javanica* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `scale` | `#57534D` | overlapping olive-brown keratin scales across back, sides and tail |
| `shade` | `#44403B` | darker scale edges and shading |
| `skin` | `#FEE685` | soft pale-tan belly, inner legs and tapered face |
| `claw` | `#D6D3D1` | curved digging claws |
| `eye` | `#171717` | small dark eyes and nostrils |

Background (not modelled): `#A6E4C7` (soft mint).

## Size and pose

- Size: 32 × 10 × 11 voxels posed (L × W × H); longest side 32, budget 25–33 (target 29) from the real size 1.1 m (total length, 0.9–1.2 m including prehensile tail).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, snout, tail, tail_tip, leg_hr, leg_fr.

## Personality, pose and expression

- Personality: humble and armored, quiet guardian of the Sunda rainforest.
- Pose: a cautious amble on all four short legs with big digging claws, the front left foot forward, the small head angled down and turned to the camera with the narrow pale snout, the long thick scaly tail held low behind for balance.
- Expression: gentle dark eyes under a soft brow, a tiny smile at the snout tip, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 11 | -4 to 4 | 4 to 10 |  |
| leg_hl | 1 to 4 | -4 to -2 | 0 to 3 | turned ry +14°; on body |
| leg_fl | 8 to 11 | -4 to -2 | 0 to 3 | turned ry -18°; on body |
| head | 11 to 14 | -3 to 3 | 5 to 9 | turned rx +3°, ry +10°, rz -14°; on body |
| snout | 14 to 17 | -1 to 1 | 5 to 7 | on head |
| tail | -7 to 0 | -3 to 3 | 4 to 8 | turned ry -6°, rz +10°; on body |
| tail_tip | -13 to -7 | -2 to 2 | 4 to 7 | turned ry -10°, rz +8°; on tail |
| leg_hr | 1 to 4 | 2 to 4 | 0 to 3 | turned ry -12°; on body |
| leg_fr | 8 to 11 | 2 to 4 | 0 to 3 | turned ry +12°; on body |

## Recognisable features (in order of importance)

1. the coat of overlapping olive-brown keratin scales
2. the long thick prehensile scaly tail
3. the narrow tapered pale-tan snout
4. the strong curved digging claws
5. the soft pale underside

## Colour map

- `scale`: overlapping olive-brown keratin scales across back, sides and tail
- `shade`: darker scale edges and shading
- `skin`: soft pale-tan belly, inner legs and tapered face
- `claw`: curved digging claws
- `eye`: small dark eyes and nostrils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
