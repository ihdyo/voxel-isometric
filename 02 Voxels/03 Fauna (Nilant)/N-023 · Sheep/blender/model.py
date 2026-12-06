"""N-023 · Sheep · voxel model for the Nilant videos: Nilant's sheep (a white fleece, the dark face and legs) on the
shape of 000022 · Mountain Goat of Voxel Fauna: a deep, bulky body of wool on legs with knees, the head on the front
of it with a woolly cap, the ears out to the sides. Neutral: standing square, the head straight ahead, both sides
alike, plain black square eyes, no expression. Palette keys: wool, face, shade, hoof, eye."""


def build(g):
    # legs: dark pillars with a knee, darker hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 2), ("leg_fl", "shin_fl", 15)):
        g.box((x, -5, 5), (x + 2, -3, 8), "face", part=leg)
        g.box((x, -5, 0), (x + 2, -3, 4), "face", part=shin)
        g.paint((x, -5, 0), (x + 2, -3, 0), "hoof", of=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 9), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 5), parent=leg)
    # body: one deep box of fleece, a soft step on top, shaded underneath, tufts dotted over the flanks; a stub
    # of a tail
    g.box((0, -6, 9), (19, 6, 18), "wool", part="body")
    g.box((2, -5, 19), (17, 5, 19), "wool", part="body")
    g.paint((1, -5, 9), (18, 5, 9), "shade", of="body")
    for x, z in ((3, 12), (7, 15), (11, 12), (15, 15), (5, 17), (13, 17), (9, 10)):
        g.set(x, -6, z, "shade", part="body")
    for x, y in ((5, -2), (10, 1), (14, -3)):
        g.set(x, y, 19, "shade", part="body")
    g.box((-1, -1, 15), (-1, 1, 17), "wool", part="body")
    # head: the dark face on the front of the fleece, the woolly cap on top
    g.box((19, -3, 12), (24, 3, 18), "face", part="head")
    g.box((19, -3, 19), (22, 3, 20), "wool", part="head")
    g.joint("head", pivot=(20, 0.5, 15), parent="body")
    # face, painted flat on the front: plain black square eyes
    g.box((24, -3, 16), (24, -2, 17), "eye", part="head")
    # muzzle: a short dark block
    g.box((25, -2, 12), (26, 2, 14), "face", part="muzzle")
    g.joint("muzzle", pivot=(25, 0.5, 13), parent="head")
    # ears: dark, out to the sides
    g.box((20, -5, 17), (21, -4, 17), "face", part="ear_l")
    g.joint("ear_l", pivot=(20.5, -3.5, 17), parent="head")
    g.mirror()
