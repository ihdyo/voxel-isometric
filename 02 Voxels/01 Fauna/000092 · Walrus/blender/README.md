# 000092 · Walrus · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000092 · Walrus.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000092 · Walrus · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), waddle (48 f), yawn (48 f) at 24 fps, scene `ANIM 1x1` |
| `000092 · Walrus · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:36:17
- Animation rig: **current**, swimmer plan, 11 bones, rigged 2026-11-22T09:53:49
- Model: posed size 40.9 x 25.0 x 18.3 voxels (L x W x H), 6684 voxels, colours eye, fold, skin, tusk, whisker, parts body, flipper_hl, flipper_hr, flipper_l, flipper_r, head, jaw, muzzle, tusk_l, tusk_r; turned flipper_hl, flipper_hr, head
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
