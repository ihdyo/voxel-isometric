# 000096 · Common Octopus · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000096 · Common Octopus.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000096 · Common Octopus · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), walk (48 f) at 24 fps, scene `ANIM 1x1` |
| `000096 · Common Octopus · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:37:16
- Animation rig: **current**, walker plan, 11 bones, rigged 2026-11-22T09:55:28
- Model: 4 voxels are not mirrored across y = 0 (fine for a pose or a marking; check it is meant); posed size 25.0 x 23.0 x 17.0 voxels (L x W x H), 2311 voxels, colours eye, iris, shade, skin, sucker, parts arm_l, arm_r, body, foot_l, foot_r, head, leg_fl, leg_fr, leg_hl, leg_hr; turned arm_l, arm_r, foot_r, head, leg_fr
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
