"""N-008 · Camel · voxel model for the Nilant videos: Nilant's dromedary (a tawny coat, the rose saddle cloth with a
pale band over its one hump) on the shape of 000050 · Bactrian Camel of Voxel Fauna: the long body on thick legs
with knees and broad padded feet, one tall stepped hump, the neck reaching forward from the chest and the big head
raised on its end. Neutral: standing square, the head straight ahead, both sides alike, plain black square eyes,
no expression. Palette keys: coat, shade, light, pack, band, hoof, eye."""


def build(g):
    # body: one long box, the pale belly, the single hump in two rounded steps
    g.box((0, -6, 15), (22, 6, 24), "coat", part="body")
    g.paint((1, -5, 15), (21, 5, 15), "light", of="body")
    g.box((6, -5, 25), (15, 5, 27), "coat", part="body")
    g.box((7, -4, 28), (14, 4, 30), "coat", part="body")
    # the saddle cloth: rose over the foot of the hump and down both flanks, a pale band along its hem
    g.paint((6, -6, 24), (15, 6, 25), "pack", of="body")
    g.paint((6, -6, 18), (15, -6, 24), "pack", of="body")
    g.paint((6, -6, 18), (15, -6, 18), "band", of="body")
    g.paint((6, -5, 26), (15, 5, 26), "band", of="body")
    # legs: an upper leg and a shin each, broad padded feet
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 17)):
        g.box((x, -6, 7), (x + 3, -3, 14), "coat", part=leg)
        g.box((x, -6, 0), (x + 3, -3, 6), "coat", part=shin)
        g.box((x, -7, 0), (x + 4, -3, 1), "coat", part=shin)
        g.paint((x, -7, 0), (x + 4, -3, 0), "hoof", of=shin)
        g.joint(leg, pivot=(x + 2, -4.5, 15), parent="body")
        g.joint(shin, pivot=(x + 2, -4.5, 7), parent=leg)
    # neck: reaching forward and a little up from the chest
    g.box((21, -3, 17), (27, 3, 23), "coat", part="neck")
    g.joint("neck", pivot=(21, 0.5, 20), parent="body")
    # head: a big box raised on the end of the neck
    g.box((26, -4, 22), (32, 4, 28), "coat", part="head")
    g.joint("head", pivot=(27, 0.5, 24), parent="neck")
    # face, painted flat on the front: plain black square eyes
    g.box((32, -3, 26), (32, -2, 27), "eye", part="head")
    # muzzle: the pale split lip, two dark nostrils on its top front edge
    g.box((33, -3, 22), (35, 3, 25), "light", part="muzzle")
    g.box((35, -2, 25), (35, -2, 25), "hoof", part="muzzle")
    g.joint("muzzle", pivot=(33, 0.5, 23.5), parent="head")
    # ears: small, pale inside
    g.box((27, -4, 29), (28, -4, 30), "coat", part="ear_l")
    g.set(28, -4, 29, "light", part="ear_l")
    g.joint("ear_l", pivot=(27.5, -3.5, 29), rotate=(10, 0, 0), parent="head")
    # tail: hanging, the dark tuft at its end
    g.box((-4, 0, 21), (-1, 0, 22), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 22), rotate=(0, -36, 0), parent="body")
    g.box((-6, -1, 20), (-5, 1, 22), "shade", part="tail_tip")
    g.joint("tail_tip", pivot=(-4.5, 0.5, 21), rotate=(0, -8, 0), parent="tail")
    g.mirror()
