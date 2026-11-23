"""000031 · Fennec Fox (Vulpes zerda) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, ear_in, belly, tip, white, eye. Size: 25 x 14 x 21 voxels posed.
Personality: curious and bright-eyed, listening to every rustle in the dunes. Pose: a light, nimble trot, the front
left paw lifted, the head turned to the camera and tilted up a little, the enormous ears angled outwards, the bushy
black-tipped tail held up. Expression: big dark eyes with a bright glint, brows lifting to the middle (curious), a
small open smile under the tiny black nose, painted flat on the cream face mask."""


def build(g):
    # body: a small sandy box, the pale belly and chest
    g.box((0, -3, 4), (9, 3, 8), "coat", part="body")
    g.paint((1, -2, 4), (8, 2, 4), "belly", of="body")
    g.paint((9, -2, 4), (9, 2, 6), "belly", of="body")
    # legs: slim 2 x 2 pillars, pale socks
    for name, x in (("leg_hl", 1), ("leg_fl", 7)):
        g.box((x, -3, 0), (x + 1, -2, 3), "coat", part=name)
        g.paint((x, -3, 0), (x + 1, -2, 0), "belly", of=name)
        g.joint(name, pivot=(x + 1, -2, 4), parent="body")
    # head: a big box, wider than the body, the cream face mask on the cheeks and chin
    g.box((9, -4, 6), (14, 4, 12), "coat", part="head")
    g.paint((13, -4, 6), (14, 4, 8), "belly", of="head")
    g.paint((14, -4, 9), (14, -4, 9), "belly", of="head")
    g.joint("head", pivot=(10, 0.5, 9), rotate=(3, -6, -14), parent="body")
    # face, painted flat: big dark eyes with a white glint on the top inner corner, brows lifting to the middle
    g.box((14, -3, 9), (14, -2, 10), "eye", part="head")
    g.set(14, -2, 10, "white", part="head")
    g.set(14, -4, 11, "tip", part="head")
    g.box((14, -3, 12), (14, -2, 12), "tip", part="head")
    # muzzle: pointed and pale, the tiny black nose on its top front edge, a small open smile
    g.box((15, -1, 6), (16, 1, 8), "belly", part="muzzle")
    g.paint((16, -1, 8), (16, 1, 8), "tip", of="muzzle")
    g.set(16, 0, 6, "tip", part="muzzle")
    g.joint("muzzle", pivot=(15, 0.5, 7), parent="head")
    # the enormous ears: tall slabs, the warm pink inside facing forward, angled outwards
    g.box((10, -4, 13), (11, -2, 19), "coat", part="ear_l")
    g.paint((11, -3, 14), (11, -3, 18), "ear_in", of="ear_l")
    g.joint("ear_l", pivot=(10.5, -3, 13), rotate=(18, 4, 0), parent="head")
    # the bushy tail in two blocks, held up, the black tip
    g.box((-4, -2, 5), (-1, 2, 8), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 7), rotate=(0, 28, 10), parent="body")
    g.box((-7, -2, 5), (-5, 2, 8), "coat", part="tail_tip")
    g.paint((-7, -2, 5), (-7, 2, 8), "tip", of="tail_tip")
    g.joint("tail_tip", pivot=(-4.5, 0.5, 6.5), rotate=(0, 12, 0), parent="tail")
    g.mirror()
    # a nimble trot: the front left paw lifted, the hind left pushing back
    g.joint("leg_fl", pivot=(8, -2, 4), rotate=(0, 30, 0), parent="body")
    g.joint("leg_fr", pivot=(8, 3, 4), rotate=(0, -12, 0), parent="body")
    g.joint("leg_hl", pivot=(2, -2, 4), rotate=(0, -14, 0), parent="body")
    g.joint("leg_hr", pivot=(2, 3, 4), rotate=(0, 12, 0), parent="body")
    g.joint("ear_r", pivot=(10.5, 4, 13), rotate=(-22, -2, 0), parent="head")
