"""000078 · Veiled Chameleon (Chamaeleo calyptratus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, stripe, band, casque, eye_cone, eye. Size: 21 x 10 x 16 voxels posed.
Personality: deliberate and observant, a master of disguise. Pose: stepping carefully forward, the front left grasping
foot raised, the tall narrow body with its yellow and turquoise bars and a ridged back, the head under its tall casque
crest turned to the camera, the turret eyes swivelled forward, the tail curled down into a tight spiral. Expression:
the conical turret eyes with their pupils to the front, intensely curious, a small knowing smile, painted flat."""


def build(g):
    # body: tall and narrow, the vertical yellow and turquoise bars on the flanks, the ridge stepping up the back
    g.box((0, -3, 5), (9, 3, 11), "skin", part="body")
    g.box((2, -2, 12), (8, 2, 12), "skin", part="body")
    g.box((3, 0, 13), (7, 0, 13), "casque", part="body")
    for x, c in ((2, "stripe"), (5, "band"), (8, "stripe")):
        g.paint((x, -3, 6), (x, -3, 10), c, of="body")
    # legs: thin, the pincer feet gripping
    for name, x in (("leg_hl", 1), ("leg_fl", 7)):
        g.box((x, -3, 1), (x + 1, -2, 4), "skin", part=name)
        g.box((x - 1, -4, 0), (x + 2, -2, 0), "casque", part=name)
        g.joint(name, pivot=(x + 1, -2, 5), parent="body")
    # head: smaller than the body, under the tall narrow casque crest rising up and back from it
    g.box((9, -2, 6), (13, 2, 10), "skin", part="head")
    g.box((8, -1, 11), (11, 1, 13), "casque", part="head")
    g.box((7, -1, 14), (9, 1, 15), "casque", part="head")
    g.joint("head", pivot=(10, 0.5, 8), rotate=(3, -4, -14), parent="body")
    # the conical turret eyes standing out on both sides, the pupils swivelled to the front
    g.box((11, -4, 8), (12, -3, 10), "eye_cone", part="head")
    g.set(12, -4, 9, "eye", part="head")
    # face, painted flat: a small knowing smile, one corner up
    g.box((13, -1, 7), (13, 1, 7), "eye", part="head")
    g.set(13, -2, 8, "eye", part="head")
    # the tail, curled down into a tight spiral
    g.box((-4, -1, 6), (-1, 1, 8), "skin", part="tail")
    g.paint((-3, -1, 6), (-3, 1, 8), "band", of="tail")
    g.joint("tail", pivot=(0, 0.5, 7), rotate=(0, -30, 0), parent="body")
    g.box((-7, -1, 6), (-5, 1, 7), "skin", part="tail_tip")
    g.joint("tail_tip", pivot=(-4.5, 0.5, 6.5), rotate=(0, -40, 0), parent="tail")
    g.mirror()
    # a careful step: the front left foot raised, reaching
    g.joint("leg_fl", pivot=(8, -2, 5), rotate=(0, -30, 0), parent="body")
    g.joint("leg_fr", pivot=(8, 3, 5), rotate=(0, 8, 0), parent="body")
    g.joint("leg_hl", pivot=(2, -2, 5), rotate=(0, 10, 0), parent="body")
