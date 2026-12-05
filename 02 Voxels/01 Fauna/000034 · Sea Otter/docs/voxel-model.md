# 000034 · Sea Otter · voxel brief

*Enhydra lutris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#7B3306` | thick water-repellent dark brown body and flattened tail |
| `head` | `#E7E5E4` | characteristic pale silver-cream head, neck and whiskers |
| `paw` | `#171717` | mitten-like front paws and webbed hind flippers |
| `nose` | `#171717` | broad diamond-shaped black nose |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | dark round eyes |

Background (not modelled): `#9DE5D6` (soft mint).

## Size and pose

- Size: 34 × 12 × 15 voxels posed (L × W × H); longest side 34, budget 26–36 (target 31) from the real size 1.3 m (nose to tail tip, about 1.3 m (total length 1–1.5 m including 25–35 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_fl, leg_hl, head, muzzle, ear_l, tail, tail_tip, leg_fr, leg_hr, ear_r.

## Personality, pose and expression

- Personality: playful and resourceful, cozy in the kelp beds.
- Pose: a low, sleek waddle along the shore, the black mitten front paw lifted, the wide webbed hind feet splayed, the pale head turned to the camera and lifted, the flat rudder tail a little up.
- Expression: round dark eyes with a white glint, the broad black nose and a wide happy smile on the pale whisker cheeks, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_fl, leg_hl, head, muzzle, ear_l, tail, tail_tip, leg_fr, leg_hr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 15 | -4 to 4 | 3 to 9 |  |
| leg_fl | 12 to 14 | -4 to -2 | 0 to 2 | turned ry -30°; on body |
| leg_hl | 0 to 4 | -5 to -2 | 0 to 2 | turned ry +16°, rz -14°; on body |
| head | 15 to 21 | -4 to 4 | 6 to 12 | turned rx +3°, ry -8°, rz -14°; on body |
| muzzle | 21 to 23 | -3 to 3 | 6 to 9 | on head |
| ear_l | 17 to 17 | -5 to -4 | 11 to 11 | on head |
| tail | -6 to 0 | -2 to 2 | 4 to 5 | turned ry +10°, rz +8°; on body |
| tail_tip | -9 to -6 | -1 to 1 | 4 to 5 | turned ry +8°, rz +6°; on tail |
| leg_fr | 12 to 14 | 2 to 4 | 0 to 2 | turned ry +10°; on body |
| leg_hr | 0 to 4 | 2 to 5 | 0 to 2 | turned ry -8°, rz +14°; on body |
| ear_r | 17 to 17 | 4 to 5 | 11 to 11 | on head |

## Recognisable features (in order of importance)

1. pale silver-cream head contrasting with dark brown body
2. broad diamond-shaped black nose and thick whisker pads
3. short mitten-like front paws for holding rocks and prey
4. wide webbed hind flippers and flattened rudder tail
5. plush, dense fur coat

## Colour map

- `coat`: thick water-repellent dark brown body and flattened tail
- `head`: characteristic pale silver-cream head, neck and whiskers
- `paw`: mitten-like front paws and webbed hind flippers
- `nose`: broad diamond-shaped black nose
- `white`: eye sclera highlight
- `eye`: dark round eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult sea otter profile reference (CC BY 2.0)
