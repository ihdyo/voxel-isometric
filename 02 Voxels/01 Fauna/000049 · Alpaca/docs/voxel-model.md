# 000049 · Alpaca · voxel brief

*Vicugna pacos* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fleece` | `#FAFAF9` | plush, cloud-like wool covering body, neck, legs and topknot |
| `shade` | `#FEF3C6` | warm cream shading under belly and neck |
| `face` | `#FEE685` | short-fleeced warm beige muzzle and inner ears |
| `nose` | `#44403B` | small dark cleft nose and padded toes |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | large round dark gentle eyes |

Background (not modelled): `#F7C1E3` (soft orchid).

## Size and pose

- Size: 24 × 13 × 35 voxels posed (L × W × H); longest side 35, budget 27–37 (target 32) from the real size 1.45 m (standing height at head about 1.4–1.5 m (body 1.2–1.5 m plus 15–20 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: sweet-natured and fluffy, bouncing gently across Andean meadows.
- Pose: a light, bouncy step on fluffy legs with knees, the front left foot forward, the cloud-like body and the thick woolly neck, the head turned to the camera with its topknot puff, the short spear ears up, the fluffy stub tail up.
- Expression: big soulful dark eyes with a white glint peeking out of the wool, a sweet little smile under the dark nose on the beige muzzle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `hop`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 13 | -6 to 6 | 9 to 18 |  |
| leg_hl | 1 to 4 | -6 to -3 | 5 to 8 | turned ry +12°; on body |
| shin_hl | 1 to 4 | -6 to -3 | 0 to 4 | turned ry -8°; on leg_hl |
| leg_fl | 9 to 12 | -6 to -3 | 5 to 8 | turned ry -16°; on body |
| shin_fl | 9 to 12 | -6 to -3 | 0 to 4 | turned ry +22°; on leg_fl |
| neck | 10 to 15 | -4 to 4 | 17 to 25 | turned ry -4°; on body |
| head | 12 to 18 | -4 to 4 | 24 to 32 | turned rx +3°, ry +4°, rz -14°; on neck |
| muzzle | 18 to 21 | -2 to 2 | 24 to 26 | on head |
| ear_l | 14 to 15 | -4 to -3 | 29 to 33 | turned rx +8°; on head |
| tail | -2 to 0 | -1 to 1 | 15 to 17 | turned ry +24°; on body |
| leg_hr | 1 to 4 | 3 to 6 | 5 to 8 | turned ry -12°; on body |
| shin_hr | 1 to 4 | 3 to 6 | 0 to 4 | on leg_hr |
| leg_fr | 9 to 12 | 3 to 6 | 5 to 8 | turned ry +10°; on body |
| shin_fr | 9 to 12 | 3 to 6 | 0 to 4 | on leg_fr |
| ear_r | 14 to 15 | 3 to 4 | 29 to 33 | turned rx -14°, ry +4°; on head |

## Recognisable features (in order of importance)

1. ultra-fluffy, cloud-like fleece covering body, legs and crown topknot
2. shorter, straight spear-shaped ears (distinct from llama's banana ears)
3. smaller, more compact frame than a llama
4. soft beige short-haired muzzle
5. fluffy stub tail

## Colour map

- `fleece`: plush, cloud-like wool covering body, neck, legs and topknot
- `shade`: warm cream shading under belly and neck
- `face`: short-fleeced warm beige muzzle and inner ears
- `nose`: small dark cleft nose and padded toes
- `white`: eye sclera highlight
- `eye`: large round dark gentle eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult alpaca profile reference (CC0)
