# 000082 · Galapagos Tortoise · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000082 · Galapagos Tortoise.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000082 · Galapagos Tortoise · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), walk (48 f), sniff (48 f) at 24 fps, scene `ANIM 1x1` |
| `000082 · Galapagos Tortoise · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:34:02
- Animation rig: **current**, walker plan, 10 bones, rigged 2026-11-22T09:47:30
- Model: the pose moves the lowest point to z = -0.34: the engine sets the animal back on the ground; posed size 31.2 x 17.0 x 18.3 voxels (L x W x H), 3995 voxels, colours eye, nail, scute, shell, skin, white, parts beak, body, head, leg_fl, leg_fr, leg_hl, leg_hr, neck, tail; turned head, leg_fl, leg_fr, leg_hl, leg_hr, neck, tail
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
