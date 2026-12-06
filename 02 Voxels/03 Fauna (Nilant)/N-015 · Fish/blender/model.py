"""N-015 · Fish · voxel model for the Nilant videos: Nilant's fish (an orange goldfish with pale fins), built like
the Voxel Fauna clownfish, level with the head straight ahead; the tail sweeps from side to side when it swims
(motion.options.tail_side). Plain black square eyes, no expression.
Palette keys: body, fin, eye."""


def build(g):
    # body: a deep orange box, the dorsal fin on top and a small fin underneath
    g.box((0, -2, 1), (5, 2, 8), "body", part="body")
    g.box((1, 0, 9), (4, 0, 10), "fin", part="body")
    g.box((2, 0, 0), (3, 0, 0), "fin", part="body")
    # pectoral fins: small pale paddles on the sides
    g.box((4, -4, 3), (5, -3, 4), "fin", part="flipper_l")
    g.joint("flipper_l", pivot=(4.5, -2.5, 4), rotate=(0, 0, 20), parent="body")
    # head: the front block
    g.box((6, -2, 2), (10, 2, 7), "body", part="head")
    g.joint("head", pivot=(6, 0.5, 5), parent="body")
    # face, painted flat on the side: a plain black square eye
    g.box((9, -2, 5), (10, -2, 6), "eye", part="head")
    # tail: the narrow stem and the big pale tail fin
    g.box((-2, -1, 2), (-1, 1, 7), "body", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4.5), parent="body")
    g.box((-5, 0, 1), (-3, 0, 8), "fin", part="tail_tip")
    g.joint("tail_tip", pivot=(-2.5, 0.5, 4.5), parent="tail")
    g.mirror()
