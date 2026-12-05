"""000041 · Japanese Macaque (Macaca fuscata) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, face, belly, shade, white, eye. Size: 22 x 12 x 18 voxels posed.
Personality: serene and sociable, cozy in a thick winter coat. Pose: a compact walk on all four stocky legs, the fluffy
shoulders forward, the front left hand lifted, the bright red face turned to the camera, the stubby tail up.
Expression: warm brown eyes with the pupils to the inside under brows lifting to the middle, a small content smile on
the rosy-red face, framed by pale cheek whiskers, painted flat."""


def build(g):
    # body: a woolly box, the fluffy shoulder ruff a voxel bigger all round, the pale belly, the red rump (a dark
    # saddle on top read as a hole in the back, so the darker shade stays on the hands and feet)
    g.box((0, -4, 5), (12, 4, 11), "coat", part="body")
    g.box((8, -5, 5), (12, 5, 12), "coat", part="body")
    g.paint((1, -3, 5), (11, 3, 5), "belly", of="body")
    g.paint((8, -5, 5), (12, -5, 6), "belly", of="body")
    g.paint((0, -1, 7), (0, 1, 8), "face", of="body")
    # legs: stocky 3 x 3 pillars, dark hands and feet
    for name, x in (("leg_hl", 1), ("leg_fl", 9)):
        g.box((x, -4, 0), (x + 2, -2, 4), "coat", part=name)
        g.paint((x, -4, 0), (x + 2, -2, 0), "shade", of=name)
        g.joint(name, pivot=(x + 1.5, -3, 5), parent="body")
    # head: a woolly box, the bare rosy-red face plate on the front, pale cheek whiskers beside it
    g.box((12, -4, 9), (17, 4, 16), "coat", part="head")
    g.paint((17, -3, 10), (17, 3, 14), "face", of="head")
    g.paint((17, -4, 10), (17, -4, 13), "belly", of="head")
    g.joint("head", pivot=(13, 0.5, 12), rotate=(3, 4, -14), parent="body")
    # face, painted flat: white eyes with the brown pupils to the inside, brows lifting to the middle (warm)
    g.set(17, -3, 13, "white", part="head")
    g.set(17, -2, 13, "eye", part="head")
    g.set(17, -3, 14, "shade", part="head")
    g.set(17, -2, 15, "shade", part="head")
    # muzzle: red, a small content smile
    g.box((18, -2, 10), (18, 2, 12), "face", part="muzzle")
    g.box((18, -1, 10), (18, 1, 10), "shade", part="muzzle")
    g.set(18, -2, 11, "shade", part="muzzle")
    g.set(18, 0, 12, "shade", part="muzzle")
    g.joint("muzzle", pivot=(18, 0.5, 11), parent="head")
    # ears: small red ears on the sides
    g.box((14, -5, 13), (15, -5, 14), "face", part="ear_l")
    g.joint("ear_l", pivot=(14.5, -4, 13), parent="head")
    # the stubby tail, up
    g.box((-2, -1, 9), (-1, 1, 10), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 9.5), rotate=(0, 24, 0), parent="body")
    g.mirror()
    # the other corner of the smile
    g.set(18, 2, 11, "shade", part="muzzle")
    # a walk: the front left hand lifted, the hind left pushing back
    g.joint("leg_fl", pivot=(10.5, -3, 5), rotate=(0, -24, 0), parent="body")
    g.joint("leg_fr", pivot=(10.5, 4, 5), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 5), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 5), rotate=(0, -12, 0), parent="body")
