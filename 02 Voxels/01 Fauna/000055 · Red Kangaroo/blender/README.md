# 000055 · Red Kangaroo · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000055 · Red Kangaroo.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000055 · Red Kangaroo · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), hop (48 f) at 24 fps, scene `ANIM 1x1` |
| `000055 · Red Kangaroo · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T06:10:50
- Animation rig: **current**, hopper plan, 15 bones, rigged 2026-11-22T09:28:27
- Model: posed size 28.0 x 15.0 x 37.1 voxels (L x W x H), 3015 voxels, colours belly, claw, coat, eye, muzzle, white, parts body, ear_l, ear_r, head, leg_fl, leg_fr, leg_hl, leg_hr, muzzle, shin_hl, shin_hr, tail, tail_tip, torso; turned ear_l, ear_r, head, leg_fl, leg_fr, tail, tail_tip, torso
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
