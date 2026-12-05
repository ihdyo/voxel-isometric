"""000027 · Cheetah (Acinonyx jubatus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, spot, belly, tear, white, eye. Size: 38 x 10 x 25 voxels posed.
Personality: alert and aerodynamic, built for pure speed. Pose: a long, athletic stride on slender legs with knees,
the deep chest a step lower than the narrow waist, the front left paw reaching far, the small head lifted a little
and turned to the camera, the long ringed tail low and curling up to its white tip. Expression: focused amber eyes
with the pupils to the inside, brows slanting down to the middle, the black tear marks running from the eyes down to
the mouth, painted flat."""


def build(g):
    # body: long and slim, the deep chest a step lower and taller than the narrow waist, the pale belly
    g.box((0, -4, 11), (17, 4, 17), "coat", part="body")
    g.box((11, -4, 10), (17, 4, 18), "coat", part="body")
    g.paint((1, -3, 11), (10, 3, 11), "belly", of="body")
    g.paint((11, -3, 10), (17, 3, 10), "belly", of="body")
    g.paint((17, -3, 10), (17, 3, 14), "belly", of="body")
    # solid black spots, one voxel each, in staggered rows over the flanks and the back
    for z, xs in ((16, (1, 4, 7, 10, 13, 16)), (14, (2, 5, 8, 11, 14)), (12, (1, 4, 7, 13, 16))):
        for x in xs:
            g.set(x, -4, z, "spot", part="body")
    for x, y in ((2, -3), (5, -1), (8, -3), (12, -2), (15, -3)):
        g.set(x, y, 18 if x >= 11 else 17, "spot", part="body")
    # legs: slender 3 x 3 pillars, an upper leg and a long shin, a spot on each
    for leg, shin, x, top in (("leg_hl", "shin_hl", 1, 10), ("leg_fl", "shin_fl", 13, 9)):
        g.box((x, -4, 6), (x + 2, -2, top), "coat", part=leg)
        g.set(x + 1, -4, 8, "spot", part=leg)
        g.box((x, -4, 0), (x + 2, -2, 5), "coat", part=shin)
        g.set(x + 1, -4, 3, "spot", part=shin)
        g.joint(leg, pivot=(x + 1.5, -2.5, top + 1), parent="body")
        g.joint(shin, pivot=(x + 1.5, -2.5, 6), parent=leg)
    # head: small and round on the front of the chest
    g.box((17, -4, 15), (22, 4, 21), "coat", part="head")
    g.paint((20, -4, 15), (22, 4, 15), "belly", of="head")
    g.joint("head", pivot=(18, 0.5, 17), rotate=(3, -4, -14), parent="body")
    # face, painted flat: amber eyes on white with the pupils to the inside, brows slanting down to the middle,
    # the black tear marks from the eyes' inner corners down to the mouth
    g.box((22, -3, 18), (22, -3, 19), "white", part="head")
    g.box((22, -2, 18), (22, -2, 19), "eye", part="head")
    g.set(22, -4, 21, "tear", part="head")
    g.box((22, -3, 20), (22, -2, 20), "tear", part="head")
    g.box((22, -3, 15), (22, -3, 17), "tear", part="head")
    # muzzle: pale, the black nose on its top front edge, the tear marks joining the mouth line
    g.box((23, -2, 15), (24, 2, 17), "belly", part="muzzle")
    g.paint((24, -1, 17), (24, 1, 17), "tear", of="muzzle")
    g.box((24, -1, 15), (24, 1, 15), "tear", part="muzzle")
    g.box((23, -2, 15), (24, -2, 15), "tear", part="muzzle")
    g.joint("muzzle", pivot=(23, 0.5, 16), parent="head")
    # ears: small round blocks with black backs
    g.box((18, -4, 22), (19, -3, 23), "coat", part="ear_l")
    g.paint((18, -4, 22), (18, -3, 23), "spot", of="ear_l")
    g.joint("ear_l", pivot=(18.5, -3, 22), rotate=(8, 2, 0), parent="head")
    # the long tail: spotted, then black rings and a white tip
    g.box((-7, -1, 14), (-1, 1, 15), "coat", part="tail")
    for x in (-2, -5):
        g.set(x, -1, 15, "spot", part="tail")
    g.joint("tail", pivot=(0, 0.5, 15), rotate=(0, -18, 10), parent="body")
    g.box((-13, -1, 14), (-8, 1, 15), "coat", part="tail_tip")
    for x in (-9, -11):
        g.paint((x, -1, 14), (x, 1, 15), "spot", of="tail_tip")
    g.paint((-13, -1, 14), (-12, 1, 15), "white", of="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 14.5), rotate=(0, 30, 8), parent="tail")
    g.mirror()
    # a long athletic stride: the front left paw reaching far, the hind left driving back
    g.joint("leg_fl", pivot=(14.5, -2.5, 10), rotate=(0, -22, 0), parent="body")
    g.joint("shin_fl", pivot=(14.5, -2.5, 6), rotate=(0, 30, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(14.5, 3.5, 10), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -2.5, 11), rotate=(0, 18, 0), parent="body")
    g.joint("shin_hl", pivot=(2.5, -2.5, 6), rotate=(0, -12, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(2.5, 3.5, 11), rotate=(0, -16, 0), parent="body")
    g.joint("ear_r", pivot=(18.5, 4, 22), rotate=(-10, -4, 0), parent="head")
