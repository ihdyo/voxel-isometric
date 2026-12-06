"""N-012 · Pigeon · voxel model for the Nilant videos: Nilant's rock pigeon (a grey body, the teal-green sheen on the
neck and breast, two dark bars on the folded wing, a dark tail band, pink feet) on the shape of the Voxel Fauna
puffin and owls: a plump upright body, the head on top of its front, short legs. Neutral: standing square, the head
straight ahead, both sides alike, plain black square eyes, no expression.
Palette keys: grey, dark, neck, bar, feet, eye."""


def build(g):
    # legs: short and pink, the toes spread
    g.box((3, -2, 1), (3, -2, 1), "feet", part="leg_l")
    g.joint("leg_l", pivot=(3.5, -1.5, 2), parent="body")
    g.box((2, -3, 0), (5, -1, 0), "feet", part="foot_l")
    g.joint("foot_l", pivot=(3.5, -1.5, 1), parent="leg_l")
    # body: plump and grey, the teal sheen over the breast and the front of the shoulders
    g.box((0, -4, 2), (9, 4, 10), "grey", part="body")
    g.paint((1, -3, 2), (8, 3, 2), "bar", of="body")
    g.paint((9, -3, 7), (9, 3, 10), "neck", of="body")
    g.paint((7, -4, 8), (9, 4, 10), "neck", of="body")
    # wings: folded slabs along the flanks, two dark bars across them, the darker flight feathers behind
    g.box((0, -5, 4), (7, -5, 9), "grey", part="wing_l")
    g.paint((0, -5, 4), (1, -5, 9), "bar", of="wing_l")
    for x in (3, 5):
        g.paint((x, -5, 5), (x, -5, 8), "dark", of="wing_l")
    g.joint("wing_l", pivot=(6, -4.5, 9), parent="body")
    # tail: a short fan behind, the dark band across its end
    g.box((-3, -2, 4), (-1, 2, 5), "grey", part="tail")
    g.paint((-3, -2, 4), (-3, 2, 5), "dark", of="tail")
    g.joint("tail", pivot=(0, 0.5, 4.5), rotate=(0, 10, 0), parent="body")
    # head: small and round on the front of the body, the sheen round its lower edge
    g.box((5, -3, 10), (10, 3, 14), "grey", part="head")
    g.paint((5, -3, 10), (10, 3, 10), "neck", of="head")
    g.joint("head", pivot=(6, 0.5, 11), parent="body")
    # face, painted flat on the front: plain black square eyes
    g.box((10, -3, 12), (10, -2, 13), "eye", part="head")
    # beak: short and dark
    g.box((11, 0, 11), (12, 0, 12), "dark", part="beak")
    g.joint("beak", pivot=(11, 0.5, 11.5), parent="head")
    g.mirror()
