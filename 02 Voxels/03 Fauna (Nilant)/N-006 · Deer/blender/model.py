"""N-006 · Deer · voxel model for the Nilant videos: Nilant's deer (a tawny coat, darker along the back, a cream
belly and throat, small antlers, the tail white underneath) on the shape of 000052 · Reindeer of Voxel Fauna: the
body on legs with knees, the upright neck out of the shoulders, the head on top with its muzzle, ears out to the
sides. Neutral: standing square, the head straight ahead, both sides alike, plain black square eyes, no expression.
Palette keys: coat, back, belly, antler, dark, white, eye."""


def build(g):
    # body: tawny, darker along the top of the back, the cream belly
    g.box((0, -5, 12), (18, 5, 20), "coat", part="body")
    g.paint((0, -5, 20), (18, 5, 20), "back", of="body")
    g.paint((1, -4, 12), (17, 4, 12), "belly", of="body")
    # legs: an upper leg and a shin each, dark hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 15)):
        g.box((x, -5, 7), (x + 2, -3, 11), "coat", part=leg)
        g.box((x, -5, 0), (x + 2, -3, 6), "coat", part=shin)
        g.paint((x, -5, 0), (x + 2, -3, 0), "dark", of=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 12), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 7), parent=leg)
    # neck: upright out of the shoulders, the cream throat on its front
    g.box((15, -3, 18), (19, 3, 24), "coat", part="neck")
    g.paint((19, -2, 18), (19, 2, 22), "belly", of="neck")
    g.joint("neck", pivot=(16, 0.5, 19), parent="body")
    # head: on top of the neck
    g.box((17, -4, 23), (23, 4, 28), "coat", part="head")
    g.joint("head", pivot=(18, 0.5, 24), parent="neck")
    # face, painted flat on the front: plain black square eyes
    g.box((23, -3, 26), (23, -2, 27), "eye", part="head")
    # muzzle: tawny, the cream chin, the dark nose on its top front edge
    g.box((24, -2, 23), (26, 2, 25), "coat", part="muzzle")
    g.paint((24, -2, 23), (26, 2, 23), "belly", of="muzzle")
    g.paint((26, -1, 25), (26, 1, 25), "dark", of="muzzle")
    g.joint("muzzle", pivot=(24, 0.5, 24), parent="head")
    # ears: big, out to the sides, cream inside
    g.box((19, -6, 27), (20, -5, 29), "coat", part="ear_l")
    g.paint((20, -6, 27), (20, -5, 28), "belly", of="ear_l")
    g.joint("ear_l", pivot=(19.5, -4.5, 28), rotate=(12, 0, 0), parent="head")
    # small antlers: a short beam up and a little out, a tine forward, the tip turning back
    g.box((19, -3, 29), (20, -2, 30), "antler", part="horn_l")
    g.box((19, -4, 31), (20, -3, 33), "antler", part="horn_l")
    g.box((18, -5, 34), (19, -4, 35), "antler", part="horn_l")
    g.box((21, -3, 32), (22, -3, 32), "antler", part="horn_l")
    g.joint("horn_l", pivot=(19.5, -2.5, 29), rotate=(8, 0, 0), parent="head")
    # tail: a short flag, white underneath
    g.box((-2, -1, 16), (-1, 1, 19), "coat", part="tail")
    g.paint((-2, -1, 16), (-2, 1, 18), "white", of="tail")
    g.joint("tail", pivot=(0, 0.5, 18), rotate=(0, 20, 0), parent="body")
    g.mirror()
