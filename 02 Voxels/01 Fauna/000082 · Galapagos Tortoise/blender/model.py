"""000082 · Galapagos Tortoise (Chelonoidis niger) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: shell, scute, skin, nail, white, eye. Size: 31 x 17 x 18 voxels posed.
Personality: unhurried and venerable, a centenarian island wanderer. Pose: standing steady on four stumpy pillar legs,
the front left foot stepping forward, the high domed shell with its plates, the long wrinkled neck stretched forward
and up, the head turned to the camera. Expression: gentle dark eyes under heavy wise lids, a calm little smile on the
beak, painted flat."""


def build(g):
    # body: the high domed shell in three steps, the plates outlined in dark seams, a dark rim
    g.box((0, -8, 5), (18, 8, 12), "scute", part="body")
    g.box((2, -7, 13), (16, 7, 15), "scute", part="body")
    g.box((5, -5, 16), (13, 5, 17), "scute", part="body")
    g.paint((0, -8, 5), (18, 8, 5), "shell", of="body")
    for x in (4, 9, 14):
        g.paint((x, -8, 6), (x, -8, 12), "shell", of="body")
    for x in (6, 11):
        g.paint((x, -7, 13), (x, 7, 15), "shell", of="body")
    g.paint((2, -7, 15), (16, -7, 15), "shell", of="body")
    g.paint((9, -5, 17), (9, 5, 17), "shell", of="body")
    g.paint((5, 0, 17), (13, 0, 17), "shell", of="body")
    # legs: stumpy elephant-like pillars, pale nails in front
    for name, x in (("leg_hl", 1), ("leg_fl", 14)):
        g.box((x, -8, 0), (x + 3, -5, 4), "skin", part=name)
        for y in (-8, -6):
            g.set(x + 3, y, 0, "nail", part=name)
        g.joint(name, pivot=(x + 2, -6.5, 5), parent="body")
    # neck: long and wrinkled, stretched forward and up
    g.box((17, -2, 7), (23, 2, 10), "skin", part="neck")
    for x in (19, 21):
        g.paint((x, -2, 7), (x, 2, 10), "shell", of="neck")
    g.joint("neck", pivot=(17.5, 0.5, 8.5), rotate=(0, -24, 0), parent="body")
    # head: a blunt box on the end of the neck
    g.box((23, -2, 7), (27, 2, 11), "skin", part="head")
    g.joint("head", pivot=(23.5, 0.5, 9), rotate=(3, 10, -14), parent="neck")
    # face, painted flat: gentle eyes (white with the dark pupil to the inside) under heavy wise lids
    g.set(27, -2, 10, "white", part="head")
    g.set(27, -1, 10, "eye", part="head")
    g.box((27, -2, 11), (27, -1, 11), "shell", part="head")
    # beak: toothless, a calm little smile
    g.box((28, -1, 7), (28, 1, 9), "skin", part="beak")
    g.box((28, -1, 7), (28, 1, 7), "eye", part="beak")
    g.joint("beak", pivot=(28, 0.5, 8), parent="head")
    # the small blunt tail
    g.box((-2, 0, 6), (-1, 0, 7), "skin", part="tail")
    g.joint("tail", pivot=(0, 0.5, 6.5), rotate=(0, -14, 10), parent="body")
    g.mirror()
    # the step: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(16, -6.5, 5), rotate=(0, -14, 0), parent="body")
    g.joint("leg_fr", pivot=(16, 7.5, 5), rotate=(0, 8, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -6.5, 5), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 7.5, 5), rotate=(0, -8, 0), parent="body")
