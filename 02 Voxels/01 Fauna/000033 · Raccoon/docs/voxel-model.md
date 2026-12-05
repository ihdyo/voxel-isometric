# 000033 · Raccoon · voxel brief

*Procyon lotor* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A6A09B` | arched furry body, head, legs and tail base |
| `mask` | `#171717` | iconic black bandit eye mask, tail rings and nose |
| `trim` | `#FAFAF9` | white muzzle, eyebrows, ear edges and tail rings |
| `dark` | `#57534D` | charcoal back shading and nimble paws |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | dark mischievous eyes |

Background (not modelled): `#D5CDFE` (soft lilac).

## Size and pose

- Size: 30 × 13 × 16 voxels posed (L × W × H); longest side 30, budget 22–30 (target 26) from the real size 0.8 m (nose to tail tip, about 0.8 m (body 40–70 cm plus 20–40 cm ringed tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: clever and inquisitive, always inspecting things with nimble paws.
- Pose: a humped woodland amble, the hips higher than the shoulders, the front left paw lifted to feel ahead, the masked head low and turned to the camera, the ringed bushy tail held out behind.
- Expression: bright eyes set in the black bandit mask with white brows above, one brow raised (sly), a crooked smirk on the white muzzle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 11 | -4 to 4 | 4 to 11 |  |
| leg_hl | 1 to 3 | -4 to -2 | 0 to 3 | turned ry +14°; on body |
| leg_fl | 8 to 10 | -4 to -2 | 0 to 3 | turned ry -26°; on body |
| head | 11 to 17 | -5 to 5 | 6 to 12 | turned rx +3°, ry +6°, rz -14°; on body |
| muzzle | 17 to 19 | -2 to 2 | 6 to 8 | on head |
| ear_l | 12 to 13 | -5 to -4 | 12 to 14 | turned rx +10°; on head |
| tail | -5 to 0 | -2 to 2 | 6 to 9 | turned ry +6°, rz +12°; on body |
| tail_tip | -9 to -5 | -2 to 2 | 6 to 9 | turned ry +10°, rz +8°; on tail |
| leg_hr | 1 to 3 | 2 to 4 | 0 to 3 | turned ry -12°; on body |
| leg_fr | 8 to 10 | 2 to 4 | 0 to 3 | turned ry +10°; on body |
| ear_r | 12 to 13 | 4 to 5 | 12 to 14 | turned rx -14°, ry +8°; on head |

## Recognisable features (in order of importance)

1. distinctive black bandit mask outlined in white fur
2. bushy tail with alternating dark and pale rings
3. hunched, rounded back with grizzled grey fur
4. dexterous dark five-toed front paws
5. white-rimmed rounded ears

## Colour map

- `coat`: arched furry body, head, legs and tail base
- `mask`: iconic black bandit eye mask, tail rings and nose
- `trim`: white muzzle, eyebrows, ear edges and tail rings
- `dark`: charcoal back shading and nimble paws
- `white`: eye sclera highlight
- `eye`: dark mischievous eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult raccoon profile reference (CC BY-SA 3.0)
