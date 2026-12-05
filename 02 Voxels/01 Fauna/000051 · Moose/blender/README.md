# 000051 · Moose · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000051 · Moose.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000051 · Moose · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), walk (48 f) at 24 fps, scene `ANIM 1x1` |
| `000051 · Moose · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:25:10
- Animation rig: **current**, walker plan, 17 bones, rigged 2026-11-22T09:26:33
- Model: the pose moves the lowest point to z = -0.07: the engine sets the animal back on the ground; posed size 39.1 x 25.8 x 36.7 voxels (L x W x H), 6176 voxels, colours antler, coat, eye, leg, muzzle, white, parts body, ear_l, ear_r, head, horn_l, horn_r, leg_fl, leg_fr, leg_hl, leg_hr, muzzle, shin_fl, shin_fr, shin_hl, shin_hr, tail; turned ear_l, ear_r, head, horn_l, horn_r, leg_fl, leg_fr, leg_hl, leg_hr, muzzle, shin_fl, shin_hl, tail
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
