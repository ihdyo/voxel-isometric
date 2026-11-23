"""000040 · Ring-tailed Lemur (Lemur catta) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, black, white, belly, muzzle, eye. Size: 29 x 10 x 23 voxels posed.
Personality: lively and theatrical, waving its striped banner tail. Pose: a strut on long hind legs, the front left
paw lifted, the head turned to the camera, the extra-long black-and-white ringed tail raised high and curling over
like a question mark. Expression: golden-amber eyes in black triangular masks on the white face, brows lifting to the
middle (bright and showy), a small smile on the dark snout, painted flat."""


def build(g):
    # body: a slender grey box, the white chest and belly
    g.box((0, -3, 6), (10, 3, 11), "coat", part="body")
    g.paint((1, -2, 6), (9, 2, 6), "belly", of="body")
    g.paint((10, -2, 6), (10, 2, 9), "belly", of="body")
    # legs: the hind legs longer and thicker (leapers), the front legs slim; white paws
    g.box((1, -3, 0), (3, -1, 5), "coat", part="leg_hl")
    g.paint((1, -3, 0), (3, -1, 0), "belly", of="leg_hl")
    g.joint("leg_hl", pivot=(2.5, -2, 6), parent="body")
    g.box((8, -3, 0), (9, -2, 5), "coat", part="leg_fl")
    g.paint((8, -3, 0), (9, -2, 0), "belly", of="leg_fl")
    g.joint("leg_fl", pivot=(9, -2, 6), parent="body")
    # head: a white face on a grey crown
    g.box((10, -4, 9), (15, 4, 15), "white", part="head")
    g.paint((10, -4, 14), (15, 4, 15), "coat", of="head")
    g.paint((10, -4, 9), (12, 4, 15), "coat", of="head")
    g.joint("head", pivot=(11, 0.5, 11), rotate=(3, -4, -14), parent="body")
    # face, painted flat: black triangular masks with the amber eyes in them, brows lifting to the middle
    g.box((15, -4, 11), (15, -1, 13), "black", part="head")
    g.box((15, -4, 10), (15, -3, 10), "black", part="head")
    g.box((15, -3, 12), (15, -3, 13), "eye", part="head")
    g.set(15, -4, 14, "black", part="head")
    g.box((15, -3, 15), (15, -2, 15), "black", part="head")
    # snout: long and dark, a little smile
    g.box((16, -1, 9), (18, 1, 11), "muzzle", part="snout")
    g.paint((18, -1, 11), (18, 1, 11), "black", of="snout")
    g.paint((16, -1, 9), (18, 1, 9), "belly", of="snout")
    g.set(18, 0, 9, "black", part="snout")
    g.joint("snout", pivot=(16, 0.5, 10), parent="head")
    # ears: white triangular blocks
    g.box((11, -4, 16), (12, -3, 17), "white", part="ear_l")
    g.joint("ear_l", pivot=(11.5, -3, 16), rotate=(12, 0, 0), parent="head")
    # the extra-long tail in two blocks, thirteen black and white rings, raised high and curling over
    g.box((-8, -1, 9), (-1, 1, 10), "white", part="tail")
    for x in range(-8, 0, 2):
        g.paint((x, -1, 9), (x, 1, 10), "black", of="tail")
    g.joint("tail", pivot=(0, 0.5, 10), rotate=(0, 38, 8), parent="body")
    g.box((-16, -1, 9), (-9, 1, 10), "white", part="tail_tip")
    for x in range(-16, -8, 2):
        g.paint((x, -1, 9), (x, 1, 10), "black", of="tail_tip")
    g.joint("tail_tip", pivot=(-8.5, 0.5, 9.5), rotate=(0, 36, 0), parent="tail")
    g.mirror()
    # the strut: the front left paw lifted, the hind left back, the right ear turned out
    g.joint("leg_fl", pivot=(9, -2, 6), rotate=(0, 32, 0), parent="body")
    g.joint("leg_fr", pivot=(9, 3, 6), rotate=(0, -10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -2, 6), rotate=(0, -14, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 3, 6), rotate=(0, 12, 0), parent="body")
    g.joint("ear_r", pivot=(11.5, 4, 16), rotate=(-16, 6, 0), parent="head")
