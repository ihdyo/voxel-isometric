# N-018 · Owl · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-018 · Owl.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-018 · Owl · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), flap (120 f), look (180 f) at 60 fps, scene `ANIM 1x1` |
| `N-018 · Owl · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:28:28
- Animation rig: **current**, bird plan, 11 bones, rigged 2026-12-06T13:29:25
- Model: posed size 12.3 x 11.0 x 19.0 voxels (L x W x H), 1062 voxels, colours coat, dark, eye, face, light, parts beak, body, foot_l, foot_r, head, leg_l, leg_r, tail, wing_l, wing_r; turned tail
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
