"""N-004 · Zebra · voxel model for the Nilant videos: 000025 · Plains Zebra of Voxel Fauna, its neck set straight
upright (owner 2026-12-06: the copied neck leaned) and its mane kept as the fauna builds it (owner 2026-12-06: "the
horse and zebra hair is ugly formatted"): the short upright striped brush, three voxels wide, over the top of the neck
and down its back to the withers, the head held level in front of the top of the neck. Neutral: standing square, the
head straight ahead, both sides alike, plain black square eyes and no expression; the motions come from the rig.
Palette keys: white, stripe, muzzle, eye."""


def build(g):
    # legs: tall 3 x 3 pillars with a knee, horizontal stripes down to black hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 2), ("leg_fl", "shin_fl", 18)):
        g.box((x, -5, 8), (x + 2, -3, 14), "white", part=leg)
        g.box((x, -5, 0), (x + 2, -3, 7), "white", part=shin)
        g.box((x, -5, 0), (x + 2, -3, 1), "stripe", part=shin)
        for z in (10, 13):
            g.paint((x, -5, z), (x + 2, -3, z), "stripe", of=leg)
        for z in (4, 7):
            g.paint((x, -5, z), (x + 2, -3, z), "stripe", of=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 15), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 8), parent=leg)
    # body: one long box; stripes vertical over the shoulders and middle, horizontal on the rump
    g.box((0, -5, 15), (21, 5, 24), "white", part="body")
    for x in (7, 10, 13, 16, 19):
        g.paint((x, -5, 15), (x, 5, 24), "stripe", of="body")
    for z in (16, 19, 22):
        g.paint((0, -5, z), (4, 5, z), "stripe", of="body")
    # neck: straight up out of the front of the shoulders, a little narrower than the head, vertical stripes
    g.box((18, -2, 25), (22, 2, 32), "white", part="neck")
    for x in (19, 21):
        g.paint((x, -2, 25), (x, 2, 32), "stripe", of="neck")
    # the mane: a short upright brush three voxels wide, striped, along the top of the neck and down its back
    for x in range(17, 23):
        g.box((x, -1, 33), (x, 1, 34), "stripe" if x % 2 else "white", part="neck")
    for z in range(25, 35):
        g.box((15, -1, z), (17, 1, z), "stripe" if z % 2 else "white", part="neck")
    g.joint("neck", pivot=(20, 0.5, 24.5), parent="body")
    # head: a long box held level in front of the top of the neck, stripes across the forehead
    g.box((22, -3, 30), (29, 3, 35), "white", part="head")
    for x in (23, 25):
        g.paint((x, -3, 33), (x, 3, 35), "stripe", of="head")
    g.joint("head", pivot=(22, 0.5, 32), parent="neck")
    # face, painted flat on the front above the muzzle: plain black square eyes
    g.box((29, -3, 33), (29, -2, 34), "eye", part="head")
    # muzzle: the dark nose block on the lower front of the head
    g.box((30, -2, 30), (32, 2, 32), "muzzle", part="muzzle")
    g.joint("muzzle", pivot=(30, 0.5, 31), parent="head")
    # ears: upright, white with a black tip
    g.box((24, -3, 36), (25, -2, 38), "white", part="ear_l")
    g.paint((24, -3, 38), (25, -2, 38), "stripe", of="ear_l")
    g.joint("ear_l", pivot=(24.5, -2.5, 36), rotate=(10, 0, 0), parent="head")
    # tail: a striped column hanging from the rump, a black tuft at the end
    g.box((-1, 0, 17), (-1, 0, 23), "white", part="tail")
    for z in (18, 21):
        g.set(-1, 0, z, "stripe", part="tail")
    g.box((-1, -1, 13), (-1, 1, 16), "stripe", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 23.5), rotate=(0, 20, 0), parent="body")
    g.mirror()
