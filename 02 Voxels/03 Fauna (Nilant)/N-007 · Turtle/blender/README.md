# N-007 · Turtle · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-007 · Turtle.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-007 · Turtle · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), walk (120 f), look (180 f) at 60 fps, scene `ANIM 1x1` |
| `N-007 · Turtle · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:16:22
- Animation rig: **current**, walker plan, 9 bones, rigged 2026-12-06T13:17:16
- Model: posed size 20.0 x 11.0 x 10.0 voxels (L x W x H), 1101 voxels, colours dark, eye, plate, shell, skin, parts body, head, leg_fl, leg_fr, leg_hl, leg_hr, neck, tail
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
