# 000035 · Meerkat · voxel brief

*Suricata suricatta* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FEE685` | slender upright torso, head, limbs and tail |
| `stripe` | `#57534D` | dark horizontal bands across the lower back and tail tip |
| `mask` | `#171717` | dark eye patches, small rounded ears and nose |
| `belly` | `#FFFBEB` | lightly furred pale chest and belly |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | dark alert sentry eyes |

Background (not modelled): `#F8CAA1` (soft sand).

## Size and pose

- Size: 20 × 9 × 22 voxels posed (L × W × H); longest side 22, budget 18–24 (target 21) from the real size 0.5 m (nose to tail tip, about 0.5 m (body 25–35 cm plus 17–25 cm slender tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, arm_l, head, snout, ear_l, tail, tail_tip, leg_hr, shin_hr, arm_r, ear_r.

## Personality, pose and expression

- Personality: vigilant and loyal, ever on lookout for the clan.
- Pose: the classic upright sentry (owner, 2026-11-22: "it should be standing like the previous pose"): standing on the hind feet with the slender tail as the third leg of the tripod, the body a single upright block (owner, 2026-11-22: "meerkat body should just single block") with the thighs on its flanks, the short arms tucked against the belly, the head up on top and turned to the camera scanning the sky.
- Expression: wide alert eyes in their dark sun-glare patches, brows lifting to the middle, a small round mouth under the dark nose at the tip of the long snout, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`, `hop`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, arm_l, head, snout, ear_l, tail, tail_tip, leg_hr, shin_hr, arm_r, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 6 | -3 to 3 | 3 to 15 |  |
| leg_hl | 1 to 4 | -4 to -3 | 2 to 6 | on body |
| shin_hl | 1 to 6 | -4 to -3 | 0 to 1 | on leg_hl |
| arm_l | 6 to 7 | -2 to -1 | 9 to 12 | turned ry -10°; on body |
| head | 1 to 6 | -3 to 3 | 15 to 20 | turned rx +3°, ry -8°, rz -14°; on body |
| snout | 6 to 11 | -2 to 2 | 16 to 18 | on head |
| ear_l | 2 to 3 | -3 to -3 | 20 to 21 | turned rx +10°; on head |
| tail | -5 to 0 | 0 to 0 | 3 to 4 | turned ry -22°, rz +8°; on body |
| tail_tip | -8 to -5 | 0 to 0 | 3 to 4 | turned ry -6°; on tail |
| leg_hr | 1 to 4 | 3 to 4 | 2 to 6 | on body |
| shin_hr | 1 to 6 | 3 to 4 | 0 to 1 | on leg_hr |
| arm_r | 6 to 7 | 1 to 2 | 9 to 12 | turned ry +4°; on body |
| ear_r | 2 to 3 | 3 to 3 | 20 to 21 | turned rx -14°, ry +10°; on head |

## Recognisable features (in order of importance)

1. classic upright bipedal sentry posture using tail as a third leg
2. dark eye patches around bright alert eyes
3. pointed snout and small dark crescent ears set low on the sides
4. dark transverse stripes across the lower back
5. slender black-tipped tail

## Colour map

- `coat`: slender upright torso, head, limbs and tail
- `stripe`: dark horizontal bands across the lower back and tail tip
- `mask`: dark eye patches, small rounded ears and nose
- `belly`: lightly furred pale chest and belly
- `white`: the white of each eye
- `eye`: dark alert sentry eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult meerkat profile reference (CC BY-SA 3.0)
