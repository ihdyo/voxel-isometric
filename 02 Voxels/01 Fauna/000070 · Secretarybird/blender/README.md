# 000070 · Secretarybird · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000070 · Secretarybird.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000070 · Secretarybird · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), walk (48 f) at 24 fps, scene `ANIM 1x1` |
| `000070 · Secretarybird · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:31:07
- Animation rig: **current**, walker plan, 15 bones, rigged 2026-11-22T09:39:19
- Model: the pose moves the lowest point to z = -0.18: the engine sets the animal back on the ground; 2 voxels are not mirrored across y = 0 (fine for a pose or a marking; check it is meant); posed size 28.2 x 11.0 x 35.9 voxels (L x W x H), 1276 voxels, colours crest, face, leg, legging, plumage, parts beak, body, foot_l, foot_r, head, leg_l, leg_r, neck, shin_l, shin_r, tail, tail_tip, wing_l, wing_r; turned foot_l, head, leg_l, leg_r, neck, shin_l, tail, tail_tip
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
