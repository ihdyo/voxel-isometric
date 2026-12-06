# N-001 · Niyu · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-001 · Niyu.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-001 · Niyu · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), walk (120 f), trot (60 f), look (180 f), sniff (120 f) at 60 fps, scene `ANIM 1x1` |
| `N-001 · Niyu · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:08:32
- Animation rig: **current**, walker plan, 15 bones, rigged 2026-12-06T13:10:13
- Model: 448 voxels are not mirrored across y = 0 (fine for a pose or a marking; check it is meant); posed size 31.6 x 13.8 x 29.0 voxels (L x W x H), 3036 voxels, colours black, cream, eye, inner, nose, orange, orange2, white, parts body, ear_l, ear_r, head, leg_fl, leg_fr, leg_hl, leg_hr, muzzle, shin_fl, shin_fr, shin_hl, shin_hr, tail; turned ear_l, ear_r, tail
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
