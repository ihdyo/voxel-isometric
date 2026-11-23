"""000029 · Clouded Leopard (Neofelis nebulosa) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, cloud, belly, muzzle, white, eye. Size: 39 x 11 x 19 voxels posed.
Personality: acrobatic and secretive, master of the forest canopy. Pose: a low, agile crouch on short stout legs, the
front left paw reaching, the long head low and turned to the camera, the very long thick tail trailing low for
balance and curving up at the end. Expression: wide amber eyes with the pupils to the inside under brows lifting to
the middle (curious), dark cheek stripes, painted flat."""


def build(g):
    # body: a long low box, the pale belly, the big irregular clouds on the flanks and the back: each blotch a darker
    # inside edged in near-black, like the real coat (square rings read as windows)
    g.box((0, -4, 6), (15, 4, 12), "coat", part="body")
    g.paint((1, -3, 6), (14, 3, 6), "belly", of="body")
    g.paint((15, -3, 6), (15, 3, 9), "belly", of="body")

    def cloud(cells, put):
        """Fill a blotch with the mid tone and edge it: a cell is edge where a neighbour is outside the blotch."""
        cells = set(cells)
        for a, b in cells:
            edge = any((a + da, b + db) not in cells for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            put(a, b, "cloud" if edge else "cloud_in")

    def rows(spec):
        return [(a, b) for b, a0, a1 in spec for a in range(a0, a1 + 1)]

    flank = lambda x, z, c: g.set(x, -4, z, c, part="body")
    top = lambda x, y, c: g.set(x, y, 12, c, part="body")
    cloud(rows([(8, 1, 3), (9, 0, 5), (10, 1, 5), (11, 2, 4)]), flank)              # over the hip
    cloud(rows([(7, 8, 10), (8, 7, 11), (9, 7, 12), (10, 8, 11), (11, 9, 10)]), flank)   # mid flank
    cloud(rows([(9, 13, 14), (10, 13, 15), (11, 12, 14)]), flank)                   # the shoulder
    cloud(rows([(-4, 3, 5), (-3, 2, 6), (-2, 3, 6)]), top)                          # along the back
    cloud(rows([(-4, 10, 12), (-3, 9, 13), (-2, 10, 12)]), top)
    # legs: short stout 4 x 4 pillars, big pale paws, a dark spot on each
    for name, x in (("leg_hl", 1), ("leg_fl", 11)):
        g.box((x, -4, 0), (x + 3, -1, 5), "coat", part=name)
        g.paint((x, -4, 0), (x + 3, -1, 0), "belly", of=name)
        g.paint((x + 1, -4, 3), (x + 2, -4, 3), "cloud", of=name)
        g.joint(name, pivot=(x + 2, -2, 6), parent="body")
    # head: a long box on the front of the body, two dark cheek stripes
    g.box((15, -4, 9), (22, 4, 16), "coat", part="head")
    g.paint((19, -4, 9), (22, 4, 9), "belly", of="head")
    g.paint((18, -4, 11), (21, -4, 11), "cloud", of="head")
    g.paint((18, -4, 13), (20, -4, 13), "cloud", of="head")
    g.paint((17, -1, 16), (20, -1, 16), "cloud", of="head")
    g.joint("head", pivot=(16, 0.5, 12), rotate=(3, 8, -14), parent="body")
    # face, painted flat: white eyes with the amber pupils to the inside, brows lifting to the middle (curious)
    g.box((22, -3, 13), (22, -3, 14), "white", part="head")
    g.box((22, -2, 13), (22, -2, 14), "eye", part="head")
    g.set(22, -4, 15, "cloud", part="head")
    g.box((22, -3, 16), (22, -2, 16), "cloud", part="head")
    # muzzle: pale, the dark nose on its top front edge, a small smile
    g.box((23, -2, 9), (24, 2, 12), "muzzle", part="muzzle")
    g.paint((23, -2, 9), (24, 2, 9), "belly", of="muzzle")
    g.paint((24, -1, 12), (24, 1, 12), "cloud", of="muzzle")
    g.box((24, -1, 10), (24, 1, 10), "cloud", part="muzzle")
    g.set(24, -2, 11, "cloud", part="muzzle")
    g.joint("muzzle", pivot=(23, 0.5, 10.5), parent="head")
    # ears: small rounded blocks with dark backs
    g.box((17, -4, 17), (18, -3, 18), "coat", part="ear_l")
    g.paint((17, -4, 17), (17, -3, 18), "cloud", of="ear_l")
    g.joint("ear_l", pivot=(17.5, -3, 17), rotate=(10, 0, 0), parent="head")
    # the very long thick tail in two blocks, dark rings, a dark tip
    g.box((-7, -2, 8), (-1, 2, 11), "coat", part="tail")
    for x in (-2, -5):
        g.paint((x, -2, 8), (x, 2, 11), "cloud", of="tail")
    g.joint("tail", pivot=(0, 0.5, 9.5), rotate=(0, -8, 12), parent="body")
    g.box((-13, -2, 8), (-8, 2, 11), "coat", part="tail_tip")
    for x in (-9, -12, -13):
        g.paint((x, -2, 8), (x, 2, 11), "cloud", of="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 9.5), rotate=(0, 22, 12), parent="tail")
    g.mirror()
    # the other corner of the smile (the mirror copies y < 0 only)
    g.set(24, 2, 11, "cloud", part="muzzle")
    # a low crouching step: the front left paw reaching, the hind left back
    g.joint("leg_fl", pivot=(13, -2, 6), rotate=(0, -18, 0), parent="body")
    g.joint("leg_fr", pivot=(13, 3, 6), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -2, 6), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 3, 6), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(17.5, 4, 17), rotate=(-14, 8, 0), parent="head")
