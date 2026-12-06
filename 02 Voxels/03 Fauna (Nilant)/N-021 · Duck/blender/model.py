"""N-021 · Duck · voxel model for the Nilant videos: Nilant's white farm duck (a white body, a broad yellow bill and
webbed feet, a little upturned tail), built like the Voxel Fauna birds, standing square with the head ahead. On a
pond it paddles (the paddle act); on land it waddles. Plain black square eyes, no expression.
Palette keys: white, bill, eye, shade."""


def build(g):
    # legs and feet: short yellow legs, broad webbed feet
    g.box((5, -2, 1), (5, -2, 2), "bill", part="leg_l")
    g.joint("leg_l", pivot=(5.5, -1.5, 3), parent="body")
    g.box((4, -3, 0), (7, -1, 0), "bill", part="foot_l")
    g.joint("foot_l", pivot=(5.5, -1.5, 1), parent="leg_l")
    # body: a long boat-shaped box, the shaded underside
    g.box((0, -4, 3), (11, 4, 9), "white", part="body")
    g.paint((1, -3, 3), (10, 3, 3), "shade", of="body")
    # wings: slabs along the flanks, the feather lines shaded
    g.box((2, -5, 5), (9, -5, 8), "white", part="wing_l")
    g.paint((2, -5, 5), (2, -5, 8), "shade", of="wing_l")
    g.paint((3, -5, 5), (9, -5, 5), "shade", of="wing_l")
    g.joint("wing_l", pivot=(7, -4.5, 8), parent="body")
    # tail: a short point turned up
    g.box((-2, -2, 7), (-1, 2, 9), "white", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 8), rotate=(0, 14, 0), parent="body")
    # neck and head: up from the front of the body
    g.box((9, -2, 10), (11, 2, 12), "white", part="neck")
    g.joint("neck", pivot=(10, 0.5, 9.5), parent="body")
    g.box((9, -3, 13), (14, 3, 17), "white", part="head")
    g.joint("head", pivot=(10, 0.5, 13), parent="neck")
    # face, painted flat on the sides: plain black square eyes
    g.box((12, -3, 15), (13, -3, 16), "eye", part="head")
    # the broad flat bill
    g.box((15, -2, 13), (18, 2, 14), "bill", part="beak")
    g.joint("beak", pivot=(15, 0.5, 14), parent="head")
    g.mirror()
