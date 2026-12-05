# 000074 · N. Island Brown Kiwi · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000074 · N. Island Brown Kiwi.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000074 · N. Island Brown Kiwi · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), walk (48 f), sniff (48 f) at 24 fps, scene `ANIM 1x1` |
| `000074 · N. Island Brown Kiwi · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:31:59
- Animation rig: **current**, walker plan, 8 bones, rigged 2026-11-22T09:42:10
- Model: the pose moves the lowest point to z = -0.44: the engine sets the animal back on the ground; posed size 19.8 x 9.0 x 13.4 voxels (L x W x H), 951 voxels, colours beak, eye, leg, plumage, shade, parts beak, body, foot_l, foot_r, head, leg_l, leg_r; turned beak, head, leg_l, leg_r
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
