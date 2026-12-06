"""N-013 · Rabbit · voxel model for the Nilant videos: 000023 · European Rabbit of Voxel Fauna in a neutral pose
(standing square, the head straight ahead, both sides alike, plain black square eyes, no expression) and in the colours of Nilant's own rabbit.
Palette keys: coat, eye, inner, nose, white."""


def build(g):
    # body: one block, the pale belly underneath, the cotton tail at the back
    g.box((0, -3, 3), (10, 3, 8), "coat", part="body")
    g.paint((1, -2, 3), (9, 2, 3), "white", of="body")
    g.box((-1, -1, 6), (-1, 1, 8), "white", part="body")
    # hind legs: the thigh a slab two voxels wide on each flank, one voxel inside the body and one showing on its
    # side, hinged inside (the upper part); the long foot flat on the ground under it, one voxel high, running
    # forward from the heel (the lower part)
    g.box((0, -4, 2), (4, -3, 6), "coat", part="leg_hl")
    g.joint("leg_hl", pivot=(2.5, -2.5, 5), parent="body")
    g.box((-1, -4, 0), (5, -3, 0), "coat", part="shin_hl")
    g.box((-1, -4, 1), (0, -3, 1), "coat", part="shin_hl")
    g.paint((5, -4, 0), (5, -3, 0), "white", of="shin_hl")
    g.joint("shin_hl", pivot=(0, -3.5, 1.5), parent="leg_hl")
    # front legs: thin, starting beside the chest (on the flank, not under it), pale paws
    g.box((8, -4, 0), (9, -4, 6), "coat", part="leg_fl")
    g.paint((8, -4, 0), (9, -4, 0), "white", of="leg_fl")
    g.joint("leg_fl", pivot=(8.5, -3.5, 6), parent="body")
    # head: a box on the front of the body, above the chest
    g.box((10, -3, 6), (14, 3, 11), "coat", part="head")
    g.joint("head", pivot=(10.5, 0.5, 8), parent="body")
    # face, painted flat on the front: plain black square eyes on the corners, a pale muzzle, the pink nose
    g.box((14, -3, 9), (14, -2, 10), "eye", part="head")
    g.paint((14, -2, 6), (14, 0, 7), "white", of="head")
    g.paint((14, -1, 8), (14, 0, 8), "nose", of="head")
    # ears: two tall ears side by side on top of the head, the pink inside on the front
    g.box((11, -2, 12), (12, -1, 18), "coat", part="ear_l")
    g.paint((12, -2, 13), (12, -1, 18), "inner", of="ear_l")
    g.joint("ear_l", pivot=(12, -1, 12), rotate=(6, -4, 0), parent="head")
    g.mirror()
