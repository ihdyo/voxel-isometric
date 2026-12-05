# 000075 · Ruby-throat Hummer · voxel brief

*Archilochus colubris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#009966` | iridescent metallic emerald-green crown, back and wings |
| `throat` | `#EC003F` | iridescent ruby-red gorget on the male's throat |
| `belly` | `#F5F5F4` | soft off-white breast and belly |
| `beak` | `#171717` | needle-thin straight black nectar bill and forked tail |
| `eye` | `#171717` | tiny dark eyes and minuscule feet |

Background (not modelled): `#F9C1E0` (soft orchid).

## Size and pose

- Size: 17 × 18 × 12 voxels posed (L × W × H); longest side 18, budget 16–18 (target 16) from the real size 0.09 m (body length 7–9 cm; wingspan 8–11 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, body, wing_l, tail, head, beak, leg_r, wing_r.

## Personality, pose and expression

- Personality: dazzling and fearless, a pocket-sized emerald rocket.
- Pose: hovering with the wings spread and swept back, the forked tail fanned a little, the head turned to the camera with the needle bill poised forward, the tiny feet tucked.
- Expression: bright dark bead eyes with a white glint above the shimmering ruby-red throat, a brave little brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, wing_l, tail, head, beak, leg_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 3 to 3 | -1 to -1 | 0 to 1 | on body |
| body | 0 to 6 | -3 to 3 | 2 to 8 |  |
| wing_l | 1 to 4 | -8 to -4 | 7 to 7 | turned rx -14°, rz -20°; on body |
| tail | -3 to 0 | -1 to 1 | 3 to 4 | turned ry +10°; on body |
| head | 5 to 9 | -3 to 3 | 7 to 11 | turned rx +3°, ry -4°, rz -14°; on body |
| beak | 9 to 13 | 0 to 0 | 9 to 9 | on head |
| leg_r | 3 to 3 | 1 to 1 | 0 to 1 | on body |
| wing_r | 1 to 4 | 4 to 8 | 7 to 7 | turned rx +14°, rz +20°; on body |

## Recognisable features (in order of importance)

1. the iridescent emerald-green back and crown
2. the glowing ruby-red throat patch
3. the long needle-thin black bill
4. the crisp off-white belly
5. the swept-back wings and forked tail

## Colour map

- `back`: iridescent metallic emerald-green crown, back and wings
- `throat`: iridescent ruby-red gorget on the male's throat
- `belly`: soft off-white breast and belly
- `beak`: needle-thin straight black nectar bill and forked tail
- `eye`: tiny dark eyes and minuscule feet

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
