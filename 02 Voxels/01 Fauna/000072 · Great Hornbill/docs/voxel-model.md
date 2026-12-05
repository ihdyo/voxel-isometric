# 000072 · Great Hornbill · voxel brief

*Buceros bicornis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#171717` | glossy black body, wings and face mask |
| `neck` | `#FEE685` | creamy golden-yellow neck, wing bars and banded tail |
| `casque` | `#FFB900` | huge curved yellow-and-orange bill and hollow U-shaped casque |
| `trim` | `#171717` | black front edge on the casque and black tail band |
| `eye` | `#FB2C36` | ruby-red eyes in males (white in females) |

Background (not modelled): `#DED69D` (soft straw).

## Size and pose

- Size: 27 × 10 × 22 voxels posed (L × W × H); longest side 27, budget 26–34 (target 30) from the real size 1.15 m (body length 95–130 cm; wingspan 1.5–1.8 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, body, wing_l, tail, head, beak, leg_r, foot_r, wing_r.

## Personality, pose and expression

- Personality: majestic and resonant, trumpet-voiced guardian of the rainforest canopy.
- Pose: perched upright and proud on its sturdy grey-black feet (like the toucan), the black wings folded with their golden bars, the golden neck, the head turned to the camera, the huge curved yellow bill and its casque held high, the long pale tail with its black band hanging down.
- Expression: a striking ruby-red eye in the black face, a proud golden brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `hop`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 4 to 4 | -2 to -2 | 1 to 4 | on body |
| foot_l | 3 to 6 | -3 to -1 | 0 to 0 | on leg_l |
| body | 0 to 7 | -3 to 3 | 5 to 14 |  |
| wing_l | 0 to 6 | -4 to -4 | 6 to 13 | turned rx -12°; on body |
| tail | -9 to 0 | -2 to 2 | 5 to 6 | turned ry -34°; on body |
| head | 3 to 9 | -3 to 3 | 14 to 20 | turned rx +3°, ry -4°, rz -14°; on body |
| beak | 9 to 18 | -2 to 2 | 14 to 19 | turned ry +6°; on head |
| leg_r | 4 to 4 | 2 to 2 | 1 to 4 | on body |
| foot_r | 3 to 6 | 1 to 3 | 0 to 0 | on leg_r |
| wing_r | 0 to 6 | 4 to 4 | 6 to 13 | on body |

## Recognisable features (in order of importance)

1. the huge curved yellow bill with its U-shaped casque
2. the golden-yellow neck and wing bars
3. the glossy black body and wings
4. the long white tail with a bold black band
5. the sturdy grey-black feet

## Colour map

- `plumage`: glossy black body, wings and face mask
- `neck`: creamy golden-yellow neck, wing bars and banded tail
- `casque`: huge curved yellow-and-orange bill and hollow U-shaped casque
- `trim`: black front edge on the casque and black tail band
- `eye`: ruby-red eyes in males (white in females)

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
