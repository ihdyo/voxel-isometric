# 000101 · Saguaro · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000101 · Saguaro.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000101 · Saguaro · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f) at 24 fps, scene `ANIM 1x1` |
| `000101 · Saguaro · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-05T16:59:57
- Animation rig: **current**, sitter plan, 6 bones, rigged 2026-12-05T17:00:07
- Model: posed size 9.7 x 26.5 x 54.1 voxels (L x W x H), 5222 voxels, colours bloom, dark, gold, green, parts arm_l, arm_r, body, head, trunk_1; turned arm_l, arm_r, head, trunk_1
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
