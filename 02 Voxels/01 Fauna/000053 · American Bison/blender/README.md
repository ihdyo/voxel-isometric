# 000053 · American Bison · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000053 · American Bison.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000053 · American Bison · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), walk (64 f), shake (24 f) at 24 fps, scene `ANIM 1x1` |
| `000053 · American Bison · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T02:25:47
- Animation rig: **current**, walker plan, 17 bones, rigged 2026-11-22T09:28:09
- Model: the pose moves the lowest point to z = -0.18: the engine sets the animal back on the ground; posed size 41.2 x 17.2 x 30.8 voxels (L x W x H), 8101 voxels, colours coat, eye, hoof, horn, shag, white, parts body, head, horn_l, horn_r, leg_fl, leg_fr, leg_hl, leg_hr, muzzle, shin_fl, shin_fr, shin_hl, shin_hr, tail, tail_tip, torso; turned head, horn_l, horn_r, leg_fl, leg_fr, leg_hl, leg_hr, shin_fl, shin_hl, tail, tail_tip, torso
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
