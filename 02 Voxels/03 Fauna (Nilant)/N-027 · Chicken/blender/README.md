# N-027 · Chicken · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `N-027 · Chicken.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `N-027 · Chicken · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (120 f), peck (120 f), hop (120 f), flap (120 f) at 60 fps, scene `ANIM 1x1` |
| `N-027 · Chicken · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-12-06T13:38:15
- Animation rig: **current**, bird plan, 11 bones, rigged 2026-12-06T13:39:11
- Model: posed size 17.0 x 11.0 x 21.0 voxels (L x W x H), 1059 voxels, colours beak, comb, eye, shade, white, parts beak, body, foot_l, foot_r, head, leg_l, leg_r, tail, wing_l, wing_r
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
