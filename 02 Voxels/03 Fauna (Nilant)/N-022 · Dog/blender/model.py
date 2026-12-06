"""N-022 · Dog · voxel model for the Nilant videos: Nilant's farm dog (a tan coat with a white chest, belly, muzzle
and paws, darker floppy ears) on the shape of 000017 · Gray Wolf of Voxel Fauna: a long body on legs with knees, the
big head straight on the front of the shoulders, the snout block, the tail out behind. Neutral: standing square, the
head straight ahead, both sides alike, plain black square eyes, no expression.
Palette keys: coat, white, ear, nose."""


def build(g):
    # body: a long box, the white chest and belly
    g.box((0, -4, 7), (13, 4, 13), "coat", part="body")
    g.paint((1, -3, 7), (12, 3, 7), "white", of="body")
    g.paint((13, -3, 7), (13, 3, 11), "white", of="body")
    # legs: an upper leg and a shin each, white paws
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 10)):
        g.box((x, -4, 4), (x + 2, -2, 6), "coat", part=leg)
        g.box((x, -4, 0), (x + 2, -2, 3), "coat", part=shin)
        g.paint((x, -4, 0), (x + 2, -2, 0), "white", of=shin)
        g.joint(leg, pivot=(x + 1.5, -3, 7), parent="body")
        g.joint(shin, pivot=(x + 1.5, -3, 4), parent=leg)
    # head: straight on the front of the shoulders (no neck)
    g.box((13, -4, 10), (18, 4, 16), "coat", part="head")
    g.joint("head", pivot=(14, 0.5, 12), parent="body")
    # face, painted flat on the front: plain black square eyes
    g.box((18, -3, 14), (18, -2, 15), "nose", part="head")
    # snout: white, the black nose on its top front edge
    g.box((19, -2, 10), (21, 2, 12), "white", part="snout")
    g.paint((21, -1, 12), (21, 1, 12), "nose", of="snout")
    g.joint("snout", pivot=(19, 0.5, 11), parent="head")
    # ears: dark flaps hanging down the sides of the head
    g.box((14, -5, 12), (15, -5, 16), "ear", part="ear_l")
    g.joint("ear_l", pivot=(14.5, -4.5, 16), parent="head")
    # tail: out behind and up, the white tip
    g.box((-3, -1, 11), (-1, 1, 12), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 11.5), rotate=(0, 20, 0), parent="body")
    g.box((-5, -1, 11), (-4, 1, 12), "white", part="tail_tip")
    g.joint("tail_tip", pivot=(-3.5, 0.5, 11.5), rotate=(0, 10, 0), parent="tail")
    g.mirror()
