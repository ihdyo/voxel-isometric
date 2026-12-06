"""N-001 · Niyu · voxel model for the Nilant videos: Nilant's own Niyu (`nilant_beasts.niyu`, forma/niyu.forma) in the
Voxel Fauna style: a white body on short thick legs, the big wide head, pointed ears (the left black, the right
orange, pink inside), a cream muzzle with the pink nose, cream front paws, the orange tail held up with its black
tip, and the calico patches where Nilant's model has them (black on the left, orange on the right). Neutral:
standing square, the head straight ahead, plain black square eyes, no expression.
Palette keys: white, cream, orange, orange2, black, eye, nose, inner."""


def build(g):
    # legs: short 3 x 3 pillars with a knee, cream front paws
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 11)):
        g.box((x, -4, 3), (x + 2, -2, 6), "white", part=leg)
        g.box((x, -4, 0), (x + 2, -2, 2), "white", part=shin)
        g.joint(leg, pivot=(x + 1.5, -3, 7), parent="body")
        g.joint(shin, pivot=(x + 1.5, -3, 3), parent=leg)
    g.paint((11, -4, 0), (13, -2, 1), "cream", of="shin_fl")
    # body: one white box
    g.box((0, -4, 7), (15, 4, 14), "white", part="body")
    # head: big and wide, wider than the body, sitting on its front
    g.box((14, -6, 13), (23, 6, 23), "white", part="head")
    g.joint("head", pivot=(15, 0.5, 16), parent="body")
    # face, painted flat on the front: plain black square eyes
    g.box((23, -4, 18), (23, -3, 19), "eye", part="head")
    # muzzle: the cream block low on the face, the pink nose on its top front edge
    g.box((24, -3, 14), (26, 3, 17), "cream", part="muzzle")
    g.box((26, -1, 16), (26, 1, 17), "nose", part="muzzle")
    g.joint("muzzle", pivot=(24, 0.5, 15.5), parent="head")
    # ears: stepped pyramids on the top corners of the head, pink inside on the front
    g.box((17, -6, 24), (20, -3, 25), "white", part="ear_l")
    g.box((18, -5, 26), (19, -4, 27), "white", part="ear_l")
    g.set(18, -5, 28, "white", part="ear_l")
    g.joint("ear_l", pivot=(18.5, -4.5, 24), rotate=(12, 0, 0), parent="head")
    # tail: orange, held up and leaning back, the black tip
    g.box((-2, -1, 12), (-1, 1, 23), "orange", part="tail")
    g.paint((-2, -1, 21), (-1, 1, 23), "black", of="tail")
    g.joint("tail", pivot=(-1, 0.5, 13), rotate=(0, -14, 0), parent="body")
    g.mirror()
    # the calico patches (one side differs from the other, so they go on after the mirror)
    # left: the black ear, the black cap over the top-left of the head and down its side, a black patch on the
    # shoulder, an orange patch on the rump, a black saddle patch on the back
    g.paint((17, -6, 24), (20, -3, 28), "black", of="ear_l")
    g.paint((16, -6, 23), (23, -1, 23), "black", of="head")
    g.paint((23, -6, 21), (23, -2, 22), "black", of="head")
    g.paint((15, -6, 16), (21, -6, 22), "black", of="head")
    g.paint((9, -4, 10), (12, -4, 13), "black", of="body")
    g.paint((1, -4, 8), (5, -4, 11), "orange2", of="body")
    g.paint((2, -2, 14), (6, 2, 14), "black", of="body")
    # right: the orange ear, the orange cap over the top-right of the head, an orange patch round the right eye,
    # a paler orange patch on the side of the head, a big orange patch on the flank
    g.paint((17, 3, 24), (20, 6, 28), "orange", of="ear_r")
    g.paint((16, 1, 23), (23, 6, 23), "orange", of="head")
    g.paint((23, 1, 17), (23, 5, 22), "orange", of="head")
    g.paint((17, 6, 15), (21, 6, 20), "orange2", of="head")
    g.paint((2, 4, 9), (8, 4, 13), "orange", of="body")
    # the eyes and the pink inside of the ears over the patches
    g.box((23, -4, 18), (23, -3, 19), "eye", part="head")
    g.box((23, 3, 18), (23, 4, 19), "eye", part="head")
    for p, y0, y1 in (("ear_l", -5, -4), ("ear_r", 4, 5)):
        g.paint((20, y0, 24), (20, y1, 25), "inner", of=p)
        g.paint((19, y0, 26), (19, y1, 26), "inner", of=p)
