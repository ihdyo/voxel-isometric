# 000039 · Western Gorilla · voxel brief

*Gorilla gorilla* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#535761` | massive muscular torso, thick arms, legs and domed head (a cool dark grey: pure black hid the shape, owner 2026-11-22, and a warm grey rendered brown under the warm key light) |
| `silver` | `#D1D5DB` | characteristic silver-grey saddle across the back and hips |
| `skin` | `#1E2025` | the face plate, brow ridge, nostrils and knuckles |
| `chest` | `#33363D` | broad bare charcoal chest |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#7B3306` | deep warm brown eyes |

Background (not modelled): `#A6E4C7` (soft mint).

## Size and pose

- Size: 27 × 25 × 35 voxels posed (L × W × H); longest side 35, budget 30–40 (target 35) from the real size 1.7 m (standing height about 1.6–1.75 m for an adult silverback (1.4–1.8 m per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, torso, leg_hl, leg_fl, shin_fl, head, muzzle, leg_hr, leg_fr, shin_fr.

## Personality, pose and expression

- Personality: dignified and protective, calm guardian of the forest family.
- Pose: a powerful knuckle walk: the massive shoulders hunched forward over the thick arms (the front legs, an elbow each), the left hand stepping forward, the short sturdy legs under the silver saddle, the crested head turned to the camera.
- Expression: calm dark eyes with the pupils to the inside under the heavy brow ridge, wide nostrils, a firm closed mouth, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `shake`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): torso, leg_hl, leg_fl, shin_fl, head, muzzle, leg_hr, leg_fr, shin_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 10 | -7 to 7 | 8 to 18 |  |
| torso | 9 to 19 | -8 to 8 | 10 to 25 | turned ry -6°; on body |
| leg_hl | 1 to 5 | -7 to -3 | 0 to 7 | turned ry +12°; on body |
| leg_fl | 14 to 18 | -12 to -9 | 12 to 22 | turned ry -16°; on torso |
| shin_fl | 14 to 18 | -12 to -9 | 0 to 11 | turned ry +12°; on leg_fl |
| head | 17 to 25 | -6 to 6 | 22 to 33 | turned rx +3°, ry +6°, rz -14°; on torso |
| muzzle | 24 to 26 | -3 to 3 | 22 to 24 | on head |
| leg_hr | 1 to 5 | 3 to 7 | 0 to 7 | turned ry -10°; on body |
| leg_fr | 14 to 18 | 9 to 12 | 12 to 22 | turned ry +10°; on torso |
| shin_fr | 14 to 18 | 9 to 12 | 0 to 11 | on leg_fr |

## Recognisable features (in order of importance)

1. broad silver-grey saddle across the back and flanks
2. massive muscular chest and thick knuckle-walking arms
3. domed sagittal-crest head with heavy brow ridge
4. short sturdy legs planted wide
5. charcoal-black coat contrasting with slate-grey skin

## Colour map

- `coat`: massive muscular torso, thick arms, legs and domed head (a cool dark grey: pure black hid the shape, owner 2026-11-22, and a warm grey rendered brown under the warm key light)
- `silver`: characteristic silver-grey saddle across the back and hips
- `skin`: the face plate, brow ridge, nostrils and knuckles
- `chest`: broad bare charcoal chest
- `white`: eye sclera highlight
- `eye`: deep warm brown eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult western gorilla profile reference (CC BY 4.0)
