# N-010 · Polar Bear · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-010 · Polar Bear.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-010 · Polar Bear · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), walk (120 f), sniff (120 f) at 60 fps, scene `ANIM 1x1` |
| `N-010 · Polar Bear · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:19:39
- Animation rig: **current**, walker plan, 15 bones, rigged 2026-12-06T13:20:17
- Model: the pose moves the lowest point to z = -0.66: the engine sets the animal back on the ground; posed size 39.9 x 15.0 x 24.7 voxels (L x W x H), 7327 voxels, colours dark, fur, parts body, ear_l, ear_r, head, leg_fl, leg_fr, leg_hl, leg_hr, shin_fl, shin_fr, shin_hl, shin_hr, snout, torso; turned ear_l, ear_r, torso
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
