"""000094 · Giant Manta Ray (Mobula birostris) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: back, shoulder, belly, spot, eye. Size: 38 x 51 x 6 voxels posed.
Personality: graceful and curious, a flying wing of the reef. Pose: soaring with the wide triangular wings spread and
arched gently up, the two cephalic fins curled forward beside the mouth, the head turned to the camera, the long
whip tail trailing. Expression: wide-set eyes with a white rim on the sides of the head, the broad dark mouth,
painted flat."""


def build(g):
    # body: the central disc, jet-black on top with the white shoulder patches, the white underside spotted grey
    g.box((0, -5, 0), (12, 5, 3), "back", part="body")
    g.paint((0, -5, 0), (12, 5, 0), "belly", of="body")
    g.paint((8, -4, 3), (11, -2, 3), "shoulder", of="body")
    g.set(4, -3, 0, "spot", part="body")
    g.set(7, -1, 0, "spot", part="body")
    # wings: broad triangles, swept back, black above, white below, thinning to the tip
    for n in range(0, 20):
        y = -6 - n
        x0, x1 = n // 4, 12 - (n * 2) // 5
        g.box((x0, y, 1), (x1, y, 1 if n > 9 else 2), "back", part="wing_l")
        g.set(x0, y, 1, "belly", part="wing_l")
    g.joint("wing_l", pivot=(6, -5.5, 1.5), rotate=(-10, 0, 0), parent="body")
    # head: the front of the disc, the broad mouth across it
    g.box((12, -4, 0), (15, 4, 3), "back", part="head")
    g.paint((12, -4, 0), (15, 4, 0), "belly", of="head")
    g.box((15, -3, 1), (15, 3, 1), "eye", part="head")
    g.joint("head", pivot=(12, 0.5, 1.5), rotate=(2, 0, -12), parent="body")
    # face, painted flat: wide-set eyes on the sides with a white rim
    g.set(14, -4, 2, "eye", part="head")
    g.set(14, -4, 3, "shoulder", part="head")
    # the two cephalic fins, curled forward beside the mouth
    g.box((15, -5, 0), (17, -4, 2), "back", part="horn_l")
    g.set(17, -4, 2, "belly", part="horn_l")
    g.joint("horn_l", pivot=(15, -4, 1), rotate=(0, 0, 10), parent="head")
    # the long slender whip tail
    g.box((-9, 0, 1), (-1, 0, 1), "back", part="tail")
    g.joint("tail", pivot=(0, 0.5, 1.5), rotate=(0, 0, 6), parent="body")
    g.box((-19, 0, 1), (-10, 0, 1), "back", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 1.5), rotate=(0, 0, 10), parent="tail")
    g.mirror()
