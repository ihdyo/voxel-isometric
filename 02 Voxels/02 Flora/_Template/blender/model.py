"""{{CODE}} · {{COMMON}} ({{SCIENTIFIC}}) · voxel model, bulky blocky-toy style.

The source of truth for this item's Blender project: `python _system/studio/scripts/vf.py preview {{CODE}}` builds
`{{CODE}} · {{COMMON}}.blend` from it. Follow `_for human_/key-prompt.md` (Part A, and Part C for a plant):

  - the front towards +X, the base on z = 0, the left side at -Y; model the left side, then g.mirror()
  - the longest side inside the budget from the real size (vf.py check prints it); at most 56 voxels
  - colours are keys of animal.json -> look.palette (never raw colours); parts name the Blender objects and use the
    section names of _for human_/key-prompt.md Part C (body, trunk_1, neck, head, arm_l, wing_l, tail, mane)
  - build from the reference photos in assets/photos/: proportions first, then the 3-5 features that make the plant
    recognisable, then colour; nothing smaller than a voxel, no noise
Check without Blender: python _system/studio/scripts/vf.py check {{CODE}}
"""


def build(g):
    # Replace this placeholder block with the plant (it only proves the folder works).
    g.box((0, -3, 0), (6, 3, 19), "main", part="body")
