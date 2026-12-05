"""000058 · Short-beaked Echidna (Tachyglossus aculeatus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, spine, snout, white, eye. Size: 21 x 11 x 9 voxels posed.
Personality: shy and tenacious, a walking pincushion with a curious nose. Pose: a low waddle on stout clawed feet, the
front left foot forward, the dome of spines bristling in neat rows, the small head turned to the camera with the long
tubular snout angled down to sniff out an anthill, the spiky tail tuft up. Expression: tiny bright eyes with a white
glint at the base of the snout, a determined little brow, painted flat."""


def build(g):
    # body: low and round, dark fur below, the dome of cream spines over the back and sides
    g.box((0, -4, 2), (11, 4, 7), "coat", part="body")
    g.paint((0, -4, 5), (11, 4, 7), "spine", of="body")
    for x in range(0, 12, 2):
        for y in (-4, -2, 0):
            g.set(x + (1 if y == -2 else 0), y, 8, "spine", part="body")
        g.set(x + 1, -5, 6, "spine", part="body")
        g.set(x, -5, 4, "spine", part="body")
    # legs: stout stubs with strong claws
    for name, x in (("leg_hl", 1), ("leg_fl", 8)):
        g.box((x, -4, 0), (x + 2, -3, 1), "coat", part=name)
        g.paint((x + 2, -4, 0), (x + 2, -3, 0), "snout", of=name)
        g.joint(name, pivot=(x + 1.5, -3, 2), parent="body")
    # head: small, dark, on the front of the body
    g.box((11, -2, 2), (13, 2, 6), "coat", part="head")
    g.joint("head", pivot=(11.5, 0.5, 4), rotate=(3, 6, -14), parent="body")
    # face, painted flat: tiny eyes with a white glint, a short determined brow
    g.set(13, -2, 5, "eye", part="head")
    g.set(13, -1, 5, "white", part="head")
    g.set(13, -2, 6, "snout", part="head")
    # snout: long and tubular, angled down
    g.box((14, -1, 2), (18, 1, 3), "snout", part="snout")
    g.set(18, 0, 3, "eye", part="snout")
    g.joint("snout", pivot=(14, 0.5, 2.5), rotate=(0, 12, 0), parent="head")
    # the spiky tail tuft
    g.box((-2, -1, 5), (-1, 1, 6), "spine", part="tail")
    g.joint("tail", pivot=(0, 0.5, 5.5), rotate=(0, 24, 0), parent="body")
    g.mirror()
    # the waddle: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(9.5, -3, 2), rotate=(0, -18, 0), parent="body")
    g.joint("leg_fr", pivot=(9.5, 4, 2), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 2), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 2), rotate=(0, -12, 0), parent="body")
