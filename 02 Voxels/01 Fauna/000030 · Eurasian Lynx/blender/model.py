"""000030 · Eurasian Lynx (Lynx lynx) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, tuft, ruff, spot, white, eye. Size: 29 x 14 x 28 voxels posed.
Personality: keen-eared and poised, silent watcher of the northern woods. Pose: a tall, long-legged stride on big
snowshoe paws, the front left paw forward with its knee folding, the head turned to the camera, the tall tufted ears
pricked, the short black-tipped bobtail lifted. Expression: sharp golden eyes with the pupils to the inside under
black brows slanting down to the middle, framed by the flared white cheek ruffs, painted flat."""


def build(g):
    # body: one box on long legs, the pale belly and chest, subtle dark spots on the flanks
    g.box((0, -4, 9), (16, 4, 15), "coat", part="body")
    g.paint((1, -3, 9), (15, 3, 9), "ruff", of="body")
    g.paint((16, -3, 9), (16, 3, 13), "ruff", of="body")
    for x, z in ((2, 13), (5, 11), (8, 13), (11, 11), (14, 13), (3, 10), (9, 10)):
        g.set(x, -4, z, "spot", part="body")
    # legs: an upper leg and a shin each, big snowshoe paws a voxel wider than the leg
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 13)):
        g.box((x, -4, 5), (x + 2, -2, 8), "coat", part=leg)
        g.set(x + 1, -4, 7, "spot", part=leg)
        g.box((x, -4, 2), (x + 2, -2, 4), "coat", part=shin)
        g.box((x, -5, 0), (x + 3, -2, 1), "coat", part=shin)
        g.paint((x, -5, 0), (x + 3, -2, 0), "ruff", of=shin)
        g.joint(leg, pivot=(x + 1.5, -2.5, 9), parent="body")
        g.joint(shin, pivot=(x + 1.5, -2.5, 5), parent=leg)
    # head: a box on the front of the body; the flared cheek ruffs stand out on both sides, tipped black
    g.box((16, -4, 13), (22, 4, 19), "coat", part="head")
    g.paint((20, -4, 13), (22, 4, 14), "ruff", of="head")
    g.box((19, -6, 12), (22, -5, 16), "ruff", part="head")
    g.paint((19, -6, 12), (22, -6, 12), "tuft", of="head")
    g.joint("head", pivot=(17, 0.5, 15), rotate=(3, -2, -14), parent="body")
    # face, painted flat: white eyes with the golden pupils to the inside, black brows slanting down to the middle
    g.box((22, -3, 16), (22, -3, 17), "white", part="head")
    g.box((22, -2, 16), (22, -2, 17), "eye", part="head")
    g.set(22, -4, 19, "tuft", part="head")
    g.box((22, -3, 18), (22, -2, 18), "tuft", part="head")
    # muzzle: pale, the dusky nose on its top front edge, a black mouth line
    g.box((23, -2, 13), (24, 2, 15), "ruff", part="muzzle")
    g.paint((24, -1, 15), (24, 1, 15), "spot", of="muzzle")
    g.box((24, -1, 13), (24, 1, 13), "tuft", part="muzzle")
    g.joint("muzzle", pivot=(23, 0.5, 14), parent="head")
    # ears: tall and triangular, black backs, narrowing to the long black tuft
    g.box((17, -4, 20), (18, -2, 22), "coat", part="ear_l")
    g.paint((17, -4, 20), (17, -2, 22), "tuft", of="ear_l")
    g.box((17, -3, 23), (18, -3, 24), "coat", part="ear_l")
    g.box((17, -3, 25), (17, -3, 26), "tuft", part="ear_l")
    g.joint("ear_l", pivot=(17.5, -3, 20), rotate=(6, -4, 0), parent="head")
    # the short bobtail, black at the tip, lifted
    g.box((-3, -1, 12), (-1, 1, 14), "coat", part="tail")
    g.paint((-3, -1, 12), (-3, 1, 14), "tuft", of="tail")
    g.joint("tail", pivot=(0, 0.5, 13), rotate=(0, 24, 8), parent="body")
    g.mirror()
    # a tall stride: the front left paw forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(14.5, -2.5, 9), rotate=(0, -18, 0), parent="body")
    g.joint("shin_fl", pivot=(14.5, -2.5, 5), rotate=(0, 26, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(14.5, 3.5, 9), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -2.5, 9), rotate=(0, 14, 0), parent="body")
    g.joint("shin_hl", pivot=(2.5, -2.5, 5), rotate=(0, -10, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(2.5, 3.5, 9), rotate=(0, -14, 0), parent="body")
    g.joint("ear_r", pivot=(17.5, 4, 20), rotate=(-10, -6, 0), parent="head")
