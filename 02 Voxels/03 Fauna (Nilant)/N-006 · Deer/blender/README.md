# N-006 · Deer · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-006 · Deer.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-006 · Deer · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), walk (120 f), trot (60 f), graze (240 f), look (180 f) at 60 fps, scene `ANIM 1x1` |
| `N-006 · Deer · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:14:47
- Animation rig: **current**, walker plan, 18 bones, rigged 2026-12-06T13:16:14
- Model: posed size 29.6 x 13.8 x 35.9 voxels (L x W x H), 2963 voxels, colours antler, back, belly, coat, dark, eye, white, parts body, ear_l, ear_r, head, horn_l, horn_r, leg_fl, leg_fr, leg_hl, leg_hr, muzzle, neck, shin_fl, shin_fr, shin_hl, shin_hr, tail; turned ear_l, ear_r, horn_l, horn_r, tail
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
