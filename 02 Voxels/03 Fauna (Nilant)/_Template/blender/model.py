"""{{CODE}} · {{COMMON}} · voxel model for the Nilant videos, in the Voxel Fauna style.

The source of truth for this asset: `python _system/studio/scripts/vf.py preview {{CODE}}` builds the .blend from it,
then the rig (`· Rig.blend`, the deliverable) and the LOW loops. The same modelling standards as Voxel Fauna (skill
voxel-animal-production), with one difference: the pose is NEUTRAL, because a Nilant set turns and moves the animal
itself: standing square, legs straight, the head straight ahead (no turn to the camera), both sides alike. The face is
NEUTRAL too (owner 2026-12-06): plain black square eyes as Nilant draws them (2 x 2 voxels, 1 x 1 on a head five
voxels wide or less; white on a black head), and nothing else: no whites, glints, pupils, brows, lashes, lids, mouth
lines, smiles or blush (the nose, beak, muzzle and the coat's markings stay). Build the body on the nearest Voxel Fauna
animal's shape (a big head, thick legs with knees, big sections; a long neck straight and upright, never leaning).
Use Nilant's own colours for the animal (its builder in nilant_beasts / nilant_props / nilant_world / the sets, or its
forma/*.forma), as #RRGGBB hexes in animal.json -> look.palette.

  - head towards +X, back up (+Z), feet on z = 0, the left flank at -Y; model the left side, then g.mirror()
  - the longest side from look.size.real_m (vf.py check prints the budget); the smallest feature is one whole voxel
  - sections named from vf_standards.SECTION_STEMS only (body, head, neck, snout, muzzle, ear_l, leg_fl, shin_fl,
    leg_l, foot_l, wing_l, tail, tail_tip, flukes, flipper_l, ...): the rig's motions go by the names

Grid API (_system/studio/blender/vf_voxel.py):
  g.box(a, b, colour, part)            inclusive box between corners a and b
  g.paint(a, b, colour, of=part)       recolour what is there
  g.set(x, y, z, colour, part)         one voxel
  g.mirror()                           copy the left side to the right
  g.joint(part, pivot, rotate, parent)  a section's hinge (rotate only for its shape: a raised tail, splayed ears)
Check without Blender: python _system/studio/scripts/vf.py check {{CODE}}
"""


def build(g):
    # Replace this placeholder block with the animal (it only proves the folder works).
    g.box((0, -3, 0), (19, 3, 9), "main", part="body")
