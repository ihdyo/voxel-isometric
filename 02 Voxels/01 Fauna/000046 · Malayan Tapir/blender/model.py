"""000046 · Malayan Tapir (Tapirus indicus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: dark, saddle, ear, nail, white, eye. Size: 39 x 16 x 22 voxels posed.
Personality: gentle and shy, nocturnal browser of misty jungle trails. Pose: a steady forest walk, the plump body
sloping forward from the high rump, the front left foot forward, the head turned to the camera and the short flexible
proboscis curling down to probe the ground, the white-tipped ears perked. Expression: gentle dark eyes with the
pupils to the inside under soft pale brows lifting to the middle, painted flat."""


def build(g):
    # body: plump, the rump a voxel higher (the back slopes forward), the crisp white saddle wrapped round the middle
    g.box((0, -7, 7), (22, 7, 17), "dark", part="body")
    g.box((0, -6, 18), (9, 6, 18), "dark", part="body")
    g.paint((6, -7, 7), (15, 7, 18), "saddle", of="body")
    # legs: sturdy black 4 x 4 pillars, pale hoof nails in front
    for name, x in (("leg_hl", 1), ("leg_fl", 17)):
        g.box((x, -7, 0), (x + 3, -4, 6), "dark", part=name)
        for y in (-7, -5):
            g.set(x + 3, y, 0, "nail", part=name)
        g.joint(name, pivot=(x + 2, -5, 7), parent="body")
    # head: a big black box on the front of the body, nearly as wide as it
    g.box((22, -6, 8), (29, 6, 17), "dark", part="head")
    g.joint("head", pivot=(23, 0.5, 13), rotate=(3, 6, -14), parent="body")
    # face, painted flat: white eyes with the dark pupils to the inside, soft pale brows lifting to the middle
    g.box((29, -5, 14), (29, -5, 15), "white", part="head")
    g.box((29, -4, 14), (29, -4, 15), "eye", part="head")
    g.set(29, -6, 16, "nail", part="head")
    g.box((29, -5, 17), (29, -4, 17), "nail", part="head")
    # the short flexible proboscis in two blocks, curling down
    g.box((30, -3, 8), (32, 3, 12), "dark", part="trunk_1")
    g.joint("trunk_1", pivot=(30, 0.5, 10), rotate=(0, 14, 0), parent="head")
    g.box((33, -2, 8), (35, 2, 11), "dark", part="trunk_2")
    g.paint((35, -2, 8), (35, 2, 8), "nail", of="trunk_2")
    g.joint("trunk_2", pivot=(33, 0.5, 9.5), rotate=(0, 18, 0), parent="trunk_1")
    # ears: rounded black ears with bright white tips and rims
    g.box((24, -6, 18), (25, -4, 20), "dark", part="ear_l")
    g.paint((24, -6, 20), (25, -4, 20), "ear", of="ear_l")
    g.paint((25, -6, 18), (25, -6, 20), "ear", of="ear_l")
    g.joint("ear_l", pivot=(24.5, -5, 18), rotate=(10, -6, 0), parent="head")
    # the stubby tail
    g.box((-2, 0, 15), (-1, 0, 16), "dark", part="tail")
    g.joint("tail", pivot=(0, 0.5, 16), rotate=(0, -20, 0), parent="body")
    g.mirror()
    # the walk: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(19, -5, 7), rotate=(0, -16, 0), parent="body")
    g.joint("leg_fr", pivot=(19, 6, 7), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -5, 7), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 6, 7), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(24.5, 6, 18), rotate=(-14, 4, 0), parent="head")
