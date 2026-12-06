"""N-002 · Lion · voxel model for the Nilant videos: 000008 · Lion of Voxel Fauna in a neutral pose (standing square, the
head straight ahead, both sides alike, plain black square eyes, no expression) so a set can turn it any way; the motions come from the rig.
Palette keys: coat, mane, muzzle, nose, eye."""


def build(g):
    # body: one long bulky box
    g.box((0, -6, 9), (19, 6, 18), "coat", part="body")
    # legs: thick 4 x 4 pillars, an upper leg and a shin hinged at the knee
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 14)):
        g.box((x, -6, 4), (x + 3, -3, 8), "coat", part=leg)
        g.box((x, -6, 0), (x + 3, -3, 3), "coat", part=shin)
        g.joint(leg, pivot=(x + 2, -4.5, 9), parent="body")
        g.joint(shin, pivot=(x + 2, -4.5, 4), parent=leg)
    # the mane: a big heavy block around the neck and head, wider and taller than the body, the hair a little shorter
    # (owner 2026-11-21: "the lion face is not sink on its hair when animated"): the front four voxels of the head
    # stand out of it (was two), and it is one voxel slimmer all round
    g.box((18, -8, 9), (25, 8, 24), "mane", part="mane")
    g.joint("mane", pivot=(19, 0.5, 14), rotate=(0, -4, 0), parent="body")
    # head: a box set into the mane, its face two voxels proud of it, so the mane frames the face on every side
    g.box((24, -6, 11), (29, 6, 21), "coat", part="head")
    g.joint("head", pivot=(25, 0.5, 15), parent="mane")
    # face, painted flat on the front: plain black square eyes
    g.box((29, -4, 17), (29, -3, 18), "eye", part="head")
    # pale muzzle, the T-shaped nose on its top front edge
    g.box((30, -3, 11), (32, 3, 15), "muzzle", part="muzzle")
    g.paint((32, -1, 15), (32, 1, 15), "nose", of="muzzle")
    g.set(32, 0, 14, "nose", part="muzzle")
    g.joint("muzzle", pivot=(30, 0.5, 13), parent="head")
    # small round ears on top of the head, just in front of the mane
    g.box((28, -6, 22), (28, -5, 23), "coat", part="ear_l")
    g.joint("ear_l", pivot=(28.5, -5, 22), rotate=(10, 0, 0), parent="head")
    # tail: drops from the rump, then curls up to the dark tuft
    g.box((-6, -1, 15), (-1, 1, 16), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 16), rotate=(0, -20, 0), parent="body")
    g.box((-11, -1, 15), (-7, 1, 16), "coat", part="tail_tip")
    g.box((-14, -2, 14), (-11, 2, 17), "mane", part="tail_tip")
    g.joint("tail_tip", pivot=(-6, 0.5, 15.5), rotate=(0, 38, 0), parent="tail")
    g.mirror()
