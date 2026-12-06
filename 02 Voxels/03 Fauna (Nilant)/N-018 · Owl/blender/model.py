"""N-018 · Owl · voxel model for the Nilant videos: Nilant's brown owl (a tawny coat, darker wing bars and streaks,
a pale facial disc with a dark rim), built like the Voxel Fauna barn owl, standing upright with the
head straight ahead. Plain black square eyes, no expression.
Palette keys: coat, dark, face, light, eye."""


def build(g):
    # legs and feet: short feathered legs, dark talons
    g.box((3, -2, 1), (3, -2, 4), "light", part="leg_l")
    g.joint("leg_l", pivot=(3.5, -1.5, 5), parent="body")
    g.box((2, -3, 0), (4, -1, 0), "light", part="foot_l")
    g.set(5, -2, 0, "dark", part="foot_l")
    g.joint("foot_l", pivot=(3.5, -1.5, 1), parent="leg_l")
    # body: an upright box, the pale streaked breast
    g.box((0, -4, 5), (6, 4, 13), "coat", part="body")
    g.paint((6, -3, 5), (6, 3, 12), "light", of="body")
    for x, y, z in ((6, -2, 10), (6, 1, 8), (6, -1, 6), (6, -3, 11)):
        g.set(x, y, z, "dark", part="body")
    # wings: slabs folded along the flanks, dark bars and pale spots
    g.box((-1, -5, 6), (5, -5, 13), "coat", part="wing_l")
    g.paint((-1, -5, 6), (0, -5, 13), "dark", of="wing_l")
    for x, z in ((2, 11), (4, 9), (2, 8)):
        g.set(x, -5, z, "light", part="wing_l")
    g.joint("wing_l", pivot=(4, -4.5, 13), parent="body")
    # tail: a short block behind, a dark tip
    g.box((-2, -2, 6), (-1, 2, 7), "coat", part="tail")
    g.paint((-2, -2, 6), (-2, 2, 7), "dark", of="tail")
    g.joint("tail", pivot=(0, 0.5, 6.5), rotate=(0, -14, 0), parent="body")
    # head: a big round block, the pale facial disc with a dark rim
    g.box((2, -4, 13), (8, 4, 18), "coat", part="head")
    g.paint((8, -3, 13), (8, 3, 17), "face", of="head")
    g.paint((8, -4, 13), (8, -4, 17), "dark", of="head")
    g.joint("head", pivot=(3, 0.5, 14), parent="body")
    # face, painted flat on the disc: plain black square eyes
    g.box((8, -3, 15), (8, -2, 16), "eye", part="head")
    # beak: small and pale
    g.box((9, 0, 13), (9, 0, 14), "light", part="beak")
    g.joint("beak", pivot=(9, 0.5, 14), parent="head")
    g.mirror()
