"""N-011 · Seal · voxel model for the Nilant videos: Nilant's harbour seal (a blue-grey coat with darker spots, a
pale belly), in the Voxel Fauna style, lying on its belly with the head up and straight ahead; the hind flippers
are the flukes at the end of the tail, so it swims with side-to-side strokes (motion.options.tail_side).
Palette keys: coat, belly, spots, eye."""


def build(g):
    # body: a long rounded block lying on its belly, spotted, the pale belly underneath
    g.box((0, -5, 0), (18, 5, 7), "coat", part="body")
    g.box((2, -4, 8), (16, 4, 8), "coat", part="body")
    g.paint((1, -4, 0), (17, 4, 0), "belly", of="body")
    g.paint((1, -5, 1), (17, -5, 1), "belly", of="body")
    for x, y, z in ((3, -5, 5), (6, -5, 3), (9, -5, 6), (12, -5, 4), (15, -5, 6), (4, -2, 8), (8, -3, 8),
                    (11, -1, 8), (14, -3, 8), (17, -5, 3)):
        g.set(x, y, z, "spots", part="body")
    # head: round, raised a little on the front of the body
    g.box((18, -4, 4), (23, 4, 10), "coat", part="head")
    g.set(20, -4, 9, "spots", part="head")
    g.joint("head", pivot=(18, 0.5, 6), parent="body")
    # face, painted flat: big dark eyes
    g.box((23, -3, 7), (23, -2, 8), "eye", part="head")
    # muzzle: the pale whiskered snout, a dark nose
    g.box((24, -2, 4), (25, 2, 7), "belly", part="muzzle")
    g.paint((25, 0, 6), (25, 0, 7), "eye", of="muzzle")
    g.set(25, -2, 5, "spots", part="muzzle")
    g.joint("muzzle", pivot=(24, 0.5, 5.5), parent="head")
    # front flippers: short paddles at the sides
    g.box((15, -7, 0), (18, -6, 1), "coat", part="flipper_l")
    g.paint((18, -7, 0), (18, -6, 0), "spots", of="flipper_l")
    g.joint("flipper_l", pivot=(16.5, -5.5, 1.5), parent="body")
    # tail: the tapering hind end of the body, and the hind flippers held together at its end
    g.box((-5, -3, 0), (-1, 3, 5), "coat", part="tail")
    g.paint((-5, -2, 0), (-1, 2, 0), "belly", of="tail")
    g.set(-3, -3, 3, "spots", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 2.5), parent="body")
    g.box((-9, -2, 0), (-6, 0, 2), "coat", part="flukes")
    g.paint((-9, -2, 0), (-9, 0, 2), "spots", of="flukes")
    g.joint("flukes", pivot=(-5.5, 0.5, 1.5), parent="tail")
    g.mirror()
