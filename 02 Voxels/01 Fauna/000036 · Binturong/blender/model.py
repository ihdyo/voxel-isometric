"""000036 · Binturong (Arctictis binturong) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, frost, ear, muzzle, white, eye. Size: 37 x 13 x 21 voxels posed.
Personality: unhurried and mellow, ambling along high rainforest boughs. Pose: a low, heavy-footed amble on short
sturdy legs, the front left paw forward, the frosted head turned to the camera, the long thick prehensile tail trailing
behind and curling down at the tip. Expression: warm reddish-brown eyes with the pupils to the inside under bushy
pale brows, a mellow half smile on the grizzled muzzle, painted flat."""


def build(g):
    # body: a long shaggy black box, frosted silver over the shoulders and along the back
    g.box((0, -5, 5), (14, 5, 12), "coat", part="body")
    g.paint((8, -5, 10), (14, 5, 12), "frost", of="body")
    g.paint((1, -2, 12), (7, 2, 12), "frost", of="body")
    # legs: short sturdy 4 x 3 pillars, broad dark paws
    for name, x in (("leg_hl", 1), ("leg_fl", 10)):
        g.box((x, -5, 0), (x + 3, -3, 4), "coat", part=name)
        g.joint(name, pivot=(x + 2, -3.5, 5), parent="body")
    # head: a big box, frosted on the crown and cheeks
    g.box((14, -5, 8), (20, 5, 15), "coat", part="head")
    g.paint((14, -5, 14), (20, 5, 15), "frost", of="head")
    g.paint((17, -5, 8), (20, -5, 11), "frost", of="head")
    g.joint("head", pivot=(15, 0.5, 11), rotate=(3, 6, -14), parent="body")
    # face, painted flat: white eyes with the reddish-brown pupils to the inside, bushy pale brows (mellow, level)
    g.box((20, -4, 11), (20, -4, 12), "white", part="head")
    g.box((20, -3, 11), (20, -3, 12), "eye", part="head")
    g.box((20, -5, 13), (20, -3, 13), "frost", part="head")
    # muzzle: grizzled, the black nose on its top front edge, a mellow half smile, long white whiskers on the sides
    g.box((21, -2, 8), (23, 2, 11), "muzzle", part="muzzle")
    g.paint((23, -1, 11), (23, 1, 11), "coat", of="muzzle")
    g.box((23, -1, 9), (23, 0, 9), "coat", part="muzzle")
    g.paint((21, -2, 9), (22, -2, 9), "white", of="muzzle")
    g.joint("muzzle", pivot=(21, 0.5, 9.5), parent="head")
    # ears: rounded, rimmed in white, a long black tuft on top
    g.box((15, -5, 16), (16, -4, 17), "coat", part="ear_l")
    g.paint((15, -5, 16), (16, -5, 17), "ear", of="ear_l")
    g.box((15, -4, 18), (15, -4, 19), "coat", part="ear_l")
    g.joint("ear_l", pivot=(15.5, -4, 16), rotate=(12, 0, 0), parent="head")
    # the long prehensile tail: thick at the base, narrowing, the tip curling down
    g.box((-7, -2, 6), (-1, 2, 10), "coat", part="tail")
    g.paint((-7, -1, 10), (-1, 1, 10), "frost", of="tail")
    g.joint("tail", pivot=(0, 0.5, 8), rotate=(0, 4, 12), parent="body")
    g.box((-12, -1, 6), (-8, 1, 8), "coat", part="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 7), rotate=(0, -32, 14), parent="tail")
    g.mirror()
    # the other end of the half smile, a voxel higher
    g.set(23, 1, 10, "coat", part="muzzle")
    # an unhurried amble: the front left paw forward, the hind left back
    g.joint("leg_fl", pivot=(12, -3.5, 5), rotate=(0, -16, 0), parent="body")
    g.joint("leg_fr", pivot=(12, 4.5, 5), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -3.5, 5), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 4.5, 5), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(15.5, 5, 16), rotate=(-16, 6, 0), parent="head")
