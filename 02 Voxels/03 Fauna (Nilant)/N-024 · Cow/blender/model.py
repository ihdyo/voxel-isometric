"""N-024 · Cow · voxel model for the Nilant videos: Nilant's Holstein (white with black patches, a pink muzzle, short
cream horns) on the shape of 000054 · Highland Cattle of Voxel Fauna: a long bulky body on stocky legs with knees,
the big head on the front of it, the broad muzzle, short horns and ears out to the sides, the tufted tail. Neutral:
standing square, the head straight ahead, plain black square eyes, no expression (the patches differ side to side).
Palette keys: white, patch, muzzle, horn, eye."""


def build(g):
    # body: one long bulky box
    g.box((0, -6, 9), (24, 6, 18), "white", part="body")
    # legs: stocky 4 x 4, an upper leg and a shin each, dark hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 20)):
        g.box((x, -6, 5), (x + 3, -3, 8), "white", part=leg)
        g.box((x, -6, 0), (x + 3, -3, 4), "white", part=shin)
        g.paint((x, -6, 0), (x + 3, -3, 0), "patch", of=shin)
        g.joint(leg, pivot=(x + 2, -4.5, 9), parent="body")
        g.joint(shin, pivot=(x + 2, -4.5, 5), parent=leg)
    # head: a big box on the front of the body, black over the top and down the sides, the white blaze down the middle
    g.box((24, -5, 10), (30, 5, 18), "white", part="head")
    g.paint((24, -5, 18), (30, -2, 18), "patch", of="head")
    g.paint((24, -5, 14), (28, -5, 18), "patch", of="head")
    g.joint("head", pivot=(25, 0.5, 14), parent="body")
    # face, painted flat on the white front: plain black square eyes
    g.box((30, -4, 15), (30, -3, 16), "eye", part="head")
    # muzzle: broad and pink, the two dark nostrils on its front
    g.box((31, -3, 10), (33, 3, 13), "muzzle", part="muzzle")
    g.set(33, -2, 12, "patch", part="muzzle")
    g.joint("muzzle", pivot=(31, 0.5, 12), parent="head")
    # horns: short and cream, out of the top corners and up
    g.box((26, -7, 18), (27, -6, 18), "horn", part="horn_l")
    g.box((26, -7, 19), (27, -7, 20), "horn", part="horn_l")
    g.joint("horn_l", pivot=(26.5, -5.5, 18), parent="head")
    # ears: out to the sides under the horns
    g.box((25, -7, 15), (26, -6, 16), "white", part="ear_l")
    g.set(26, -6, 15, "muzzle", part="ear_l")
    g.joint("ear_l", pivot=(25.5, -5.5, 15.5), parent="head")
    # tail: a thin column hanging from the rump, the dark tuft at its end
    g.box((-1, 0, 12), (-1, 0, 17), "white", part="tail")
    g.box((-1, -1, 9), (-1, 1, 11), "patch", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 17.5), rotate=(0, 10, 0), parent="body")
    g.mirror()
    # the black patches, different on each side, one over the back
    g.paint((3, -6, 12), (8, -6, 17), "patch", of="body")
    g.paint((14, -6, 9), (18, -6, 13), "patch", of="body")
    g.paint((5, -3, 18), (10, 2, 18), "patch", of="body")
    g.paint((16, 6, 11), (21, 6, 17), "patch", of="body")
    g.paint((2, 6, 9), (6, 6, 13), "patch", of="body")
    g.paint((24, 2, 18), (30, 5, 18), "patch", of="head")
    g.paint((24, 5, 14), (28, 5, 18), "patch", of="head")
    g.paint((1, -6, 5), (4, -3, 8), "patch", of="leg_hl")
