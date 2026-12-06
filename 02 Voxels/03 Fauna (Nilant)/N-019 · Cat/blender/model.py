"""N-019 · Cat · voxel model for the Nilant videos: Nilant's orange tabby (a light orange coat with darker orange
stripes, a cream belly, chin and paws, pink nose and ear linings) on the shape of the Voxel Fauna big cats and fox:
a stocky body on thick legs, the big wide head on its front, pointed ears, the tail out behind and turning up.
Neutral: standing square, the head straight ahead, both sides alike, plain black square eyes, no expression.
Palette keys: coat, stripe, belly, nose, inner, eye."""


def build(g):
    # body: one stocky box, the cream belly, stripes across the back and down the flanks
    g.box((0, -3, 5), (11, 3, 10), "coat", part="body")
    g.paint((1, -2, 5), (10, 2, 5), "belly", of="body")
    g.paint((11, -2, 5), (11, 2, 7), "belly", of="body")
    for x in (2, 5, 8):
        g.paint((x, -3, 7), (x, 3, 10), "stripe", of="body")
    # legs: thick pillars under the corners of the body, cream paws
    for name, x in (("leg_hl", 1), ("leg_fl", 8)):
        g.box((x, -3, 0), (x + 2, -2, 4), "coat", part=name)
        g.paint((x, -3, 0), (x + 2, -2, 0), "belly", of=name)
        g.joint(name, pivot=(x + 1.5, -2, 5), parent="body")
    # head: big and wide on the front of the body, two stripes over the top, the cream cheeks below
    g.box((11, -4, 7), (16, 4, 13), "coat", part="head")
    g.paint((14, -4, 7), (16, 4, 8), "belly", of="head")
    for x in (12, 14):
        g.paint((x, -2, 13), (x, 2, 13), "stripe", of="head")
    g.joint("head", pivot=(12, 0.5, 9), parent="body")
    # face, painted flat on the front: plain black square eyes
    g.box((16, -3, 10), (16, -2, 11), "eye", part="head")
    # muzzle: a small cream block, the pink nose on its top front edge
    g.box((17, -2, 7), (18, 2, 9), "belly", part="muzzle")
    g.set(18, 0, 9, "nose", part="muzzle")
    g.joint("muzzle", pivot=(17, 0.5, 8), parent="head")
    # ears: pointed, two steps, pink inside on the front
    g.box((12, -4, 14), (13, -2, 14), "coat", part="ear_l")
    g.box((12, -4, 15), (13, -3, 15), "coat", part="ear_l")
    g.set(12, -4, 16, "coat", part="ear_l")
    g.paint((13, -3, 14), (13, -3, 15), "inner", of="ear_l")
    g.joint("ear_l", pivot=(12.5, -3, 14), rotate=(8, 0, 0), parent="head")
    # tail: out behind at the height of the back, then turning up, ringed, the darker tip
    g.box((-4, -1, 8), (-1, 1, 9), "coat", part="tail")
    g.paint((-3, -1, 8), (-3, 1, 9), "stripe", of="tail")
    g.joint("tail", pivot=(0, 0.5, 8.5), rotate=(0, 10, 0), parent="body")
    g.box((-6, -1, 8), (-5, 1, 14), "coat", part="tail_tip")
    g.paint((-6, -1, 11), (-5, 1, 11), "stripe", of="tail_tip")
    g.paint((-6, -1, 14), (-5, 1, 14), "stripe", of="tail_tip")
    g.joint("tail_tip", pivot=(-4.5, 0.5, 8.5), parent="tail")
    g.mirror()
