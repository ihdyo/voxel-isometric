"""000097 · Blue-ringed Octopus (Hapalochlaena lunulata) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, patch, ring, ring_dark, sucker, eye. Size: 16 x 15 x 10 voxels posed.
Personality: tiny yet formidable, a neon-ringed reef jewel. Pose: poised alertly, the eight short arms splayed out
radially on the reef (the front pair lifted a little), the golden mantle up behind the head, the glowing cyan rings on
show, the head turned to the camera. Expression: sharp dark eyes with a pale glint under a stern brow, painted flat."""


def build(g):
    # body: the golden mantle, the glowing cyan rings outlined in black, ochre patches between them
    g.box((0, -3, 4), (5, 3, 9), "skin", part="body")
    g.box((0, -3, 0), (6, 3, 3), "skin", part="body")           # the crown of the arms
    g.paint((0, -3, 6), (2, -3, 8), "ring_dark", of="body")         # the rings on the back of the mantle, away
    g.set(1, -3, 7, "ring", part="body")                            # from the face
    g.paint((1, -1, 9), (3, 1, 9), "ring_dark", of="body")
    g.set(2, 0, 9, "ring", part="body")
    g.set(4, -2, 9, "patch", part="body")
    g.set(0, -2, 9, "patch", part="body")
    g.set(4, -3, 8, "patch", part="body")
    # head: below the front of the mantle
    g.box((3, -3, 1), (7, 3, 5), "skin", part="head")
    g.set(5, -3, 2, "ring", part="head")
    g.joint("head", pivot=(4, 0.5, 3), rotate=(3, -4, -14), parent="body")
    # face, painted flat: sharp dark eyes with a pale glint, a stern brow
    g.set(7, -3, 4, "sucker", part="head")
    g.set(7, -2, 4, "eye", part="head")
    g.set(7, -3, 5, "ring_dark", part="head")
    g.set(7, -2, 5, "skin", part="head")
    # eight short arms splayed radially, a cyan ring and pale suckers on each
    g.box((7, -2, 0), (11, -2, 0), "skin", part="leg_fl")
    g.set(9, -2, 0, "ring", part="leg_fl")
    g.joint("leg_fl", pivot=(7, -1.5, 0.5), rotate=(0, -10, 0), parent="body")
    g.box((6, -7, 0), (6, -4, 0), "skin", part="arm_l")
    g.set(6, -6, 0, "ring", part="arm_l")
    g.joint("arm_l", pivot=(6, -3.5, 0.5), parent="body")
    g.box((2, -7, 0), (2, -4, 0), "skin", part="foot_l")
    g.set(2, -5, 0, "sucker", part="foot_l")
    g.joint("foot_l", pivot=(2, -3.5, 0.5), parent="body")
    g.box((-4, -2, 0), (-1, -2, 0), "skin", part="leg_hl")
    g.set(-3, -2, 0, "ring", part="leg_hl")
    g.joint("leg_hl", pivot=(-0.5, -1.5, 0.5), parent="body")
    g.mirror()
