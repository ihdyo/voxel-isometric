# 000089 · Narwhal · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000089 · Narwhal.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000089 · Narwhal · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), swim (32 f) at 24 fps, scene `ANIM 1x1` |
| `000089 · Narwhal · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:35:35
- Animation rig: **current**, swimmer plan, 9 bones, rigged 2026-11-22T09:50:56
- Model: the pose moves the lowest point to z = -0.28: the engine sets the animal back on the ground; 13 voxels are not mirrored across y = 0 (fine for a pose or a marking; check it is meant); posed size 53.5 x 17.7 x 10.3 voxels (L x W x H), 3050 voxels, colours belly, eye, mottle, skin, tusk, parts body, flipper_l, flipper_r, flukes, head, tail, tail_tip, tusk; turned flipper_l, flipper_r, flukes, head, tail, tail_tip, tusk
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
