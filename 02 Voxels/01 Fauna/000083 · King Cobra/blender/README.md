# 000083 · King Cobra · Blender

> Written by `vf.py build`. The model is code: change `model.py` (or the palette in `animal.json`) and build again; never edit the .blend by hand.

| File | What |
|---|---|
| `model.py` | the voxel model: `build(g)` on the grid of `_system/studio/blender/vf_voxel.py` (source of truth) |
| `000083 · King Cobra.blend` | the editable project, built from `model.py`: collections Animal / Stage / Lights, six scenes (ILL and INF × 1x1, 9x16, 16x9) with framed orthographic cameras |
| `build.json` | the stamp: when, which Blender, the model, look and standards hashes, framing, render times |
| `000083 · King Cobra · Rig.blend` | the animation rig (`vf.py rig`, approved motion): armature `VF · armature` from the joints, mesh `VF · animal` skinned with rigid weights, actions pose (1 f), idle (48 f), sniff (48 f) at 24 fps, scene `ANIM 1x1` |
| `000083 · King Cobra · Rig.glb` | the same rig and actions as glTF binary (Y up, one animation per action) |
| `rig.json` | the rig's stamp: plan, bones, actions, the still and motion hashes |

- Build: **current**, built 2026-11-22T09:46:02
- Animation rig: **current**, sitter plan, 7 bones, rigged 2026-11-22T10:24:51
- Model: 100 voxels are not mirrored across y = 0 (fine for a pose or a marking; check it is meant); posed size 43.6 x 16.2 x 32.2 voxels (L x W x H), 1754 voxels, colours band, belly, eye, hood, scales, tongue, parts body, head, neck, tail, tail_tip, tongue; turned head, neck, tail, tail_tip, tongue
- Standards 2.3, rig `iso_top`, geometry `mob`, Blender 5.3.0
