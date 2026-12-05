# 000035 · Meerkat · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000035 · Meerkat.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000035 · Meerkat · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), hop (48 f), sniff (48 f) at 24 fps, scene `ANIM 1x1` |
| `000035 · Meerkat · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T08:31:15
- Animation rig: **current**, sitter plan, 14 bones, rigged 2026-11-22T09:14:04
- Model: the pose moves the lowest point to z = -0.14: the engine sets the animal back on the ground; posed size 19.8 x 9.0 x 22.3 voxels (L x W x H), 1036 voxels, colours belly, coat, eye, mask, stripe, white, parts arm_l, arm_r, body, ear_l, ear_r, head, leg_hl, leg_hr, shin_hl, shin_hr, snout, tail, tail_tip; turned arm_l, arm_r, ear_l, ear_r, head, tail, tail_tip
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
