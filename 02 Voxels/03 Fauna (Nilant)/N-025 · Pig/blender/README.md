# N-025 · Pig · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-025 · Pig.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-025 · Pig · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), walk (120 f), graze (240 f), sniff (120 f) at 60 fps, scene `ANIM 1x1` |
| `N-025 · Pig · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:35:50
- Animation rig: **current**, walker plan, 11 bones, rigged 2026-12-06T13:36:53
- Model: posed size 29.0 x 13.0 x 17.0 voxels (L x W x H), 3396 voxels, colours dark, eye, pink, snout, parts body, ear_l, ear_r, head, leg_fl, leg_fr, leg_hl, leg_hr, snout, tail; turned ear_l, ear_r
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
