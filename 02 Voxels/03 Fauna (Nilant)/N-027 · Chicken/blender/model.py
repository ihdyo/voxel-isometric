"""N-027 · Chicken · voxel model for the Nilant videos: Nilant's farm hen (white, a red comb and wattle, a yellow
beak and feet, the tail feathers up), built like the Voxel Fauna birds, standing square with the head ahead.
Palette keys: white, comb, beak, shade, eye."""


def build(g):
    # legs and feet: yellow, three toes forward and one back
    g.box((4, -2, 1), (4, -2, 3), "beak", part="leg_l")
    g.joint("leg_l", pivot=(4.5, -1.5, 4), parent="body")
    g.box((4, -2, 0), (5, -2, 0), "beak", part="foot_l")
    for x, y in ((6, -3), (6, -2), (6, -1), (3, -2)):
        g.set(x, y, 0, "beak", part="foot_l")
    g.joint("foot_l", pivot=(4.5, -1.5, 1), parent="leg_l")
    # body: one round white box, a shaded underside
    g.box((0, -4, 4), (9, 4, 11), "white", part="body")
    g.paint((1, -3, 4), (8, 3, 4), "shade", of="body")
    # wings: slabs along the flanks, the feather lines shaded
    g.box((1, -5, 6), (7, -5, 10), "white", part="wing_l")
    g.paint((1, -5, 6), (1, -5, 10), "shade", of="wing_l")
    g.paint((2, -5, 6), (7, -5, 6), "shade", of="wing_l")
    g.joint("wing_l", pivot=(5, -4.5, 10), parent="body")
    # tail: the feathers held up at the back
    g.box((-3, -2, 9), (-1, 2, 14), "white", part="tail")
    g.paint((-3, -2, 9), (-3, 2, 14), "shade", of="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 10), parent="body")
    # head: a block on top of the front of the body, the red comb on top, the wattle under the beak
    g.box((7, -2, 12), (11, 2, 17), "white", part="head")
    g.box((8, 0, 18), (10, 0, 19), "comb", part="head")
    g.set(9, 0, 20, "comb", part="head")
    g.box((12, 0, 13), (12, 0, 14), "comb", part="head")
    g.joint("head", pivot=(8, 0.5, 12), parent="body")
    # face, painted flat: plain dark eyes
    g.set(11, -2, 16, "eye", part="head")
    # beak: short and yellow
    g.box((12, 0, 15), (13, 0, 15), "beak", part="beak")
    g.joint("beak", pivot=(12, 0.5, 15.5), parent="head")
    g.mirror()
