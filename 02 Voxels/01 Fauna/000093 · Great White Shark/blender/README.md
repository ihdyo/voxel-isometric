# 000093 · Great White Shark · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000093 · Great White Shark.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000093 · Great White Shark · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), swim (32 f), yawn (48 f) at 24 fps, scene `ANIM 1x1` |
| `000093 · Great White Shark · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:36:32
- Animation rig: **current**, swimmer plan, 10 bones, rigged 2026-11-22T09:53:51
- Model: the pose moves the lowest point to z = -0.74: the engine sets the animal back on the ground; posed size 53.5 x 28.3 x 19.7 voxels (L x W x H), 4753 voxels, colours back, belly, eye, gill, tooth, parts body, flipper_l, flipper_r, flukes, head, jaw, snout, tail, tail_tip; turned flipper_l, flipper_r, head, jaw, tail, tail_tip
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
