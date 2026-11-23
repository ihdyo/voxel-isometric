"""000045 · Javan Rhinoceros (Rhinoceros sondaicus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, fold, horn, nail, white, eye. Size: 45 x 17 x 22 voxels posed.
Personality: quiet and elusive, ancient forest wanderer of Ujung Kulon. Pose: a steady rainforest stride on pillar legs,
the front left foot forward with its knee folding, the big head turned to the camera and reaching a little up to
browse, the single short horn on the nose, the pointed upper lip out, the ears up. Expression: calm dark eyes on the
sides of the head under a heavy fold, painted flat."""


def build(g):
    # body: the barrel in its armour: deep folds right round it at the shoulders and the hips, the plate edges along
    # the flanks (the saddle)
    g.box((0, -8, 8), (26, 8, 19), "skin", part="body")
    for x in (8, 19):
        g.paint((x, -8, 9), (x, -8, 19), "fold", of="body")
        g.paint((x, -7, 19), (x, 7, 19), "fold", of="body")
    g.paint((19, -8, 12), (26, -8, 12), "fold", of="body")
    g.paint((0, -8, 12), (8, -8, 12), "fold", of="body")
    # legs: thick 5 x 5 pillars, an upper leg and a shin each, three pale toenails in front
    for leg, shin, x in (("leg_hl", "shin_hl", 2), ("leg_fl", "shin_fl", 20)):
        g.box((x, -8, 4), (x + 4, -4, 7), "skin", part=leg)
        g.paint((x, -8, 6), (x + 4, -8, 6), "fold", of=leg)
        g.box((x, -8, 0), (x + 4, -4, 3), "skin", part=shin)
        for y in (-8, -6, -4):
            g.set(x + 4, y, 0, "nail", part=shin)
        g.joint(leg, pivot=(x + 2.5, -5.5, 8), parent="body")
        g.joint(shin, pivot=(x + 2.5, -5.5, 4), parent=leg)
    # head: big, on the front of the body, a fold across the neck behind it
    g.box((26, -6, 8), (34, 6, 17), "skin", part="head")
    g.paint((26, -6, 9), (27, -6, 16), "fold", of="head")
    g.joint("head", pivot=(27, 0.5, 12), rotate=(3, -4, -14), parent="body")
    # eyes painted flat on the sides of the head: white with the dark pupil towards the nose, a heavy fold above
    g.box((31, -6, 13), (31, -6, 14), "white", part="head")
    g.box((32, -6, 13), (32, -6, 14), "eye", part="head")
    g.box((31, -6, 15), (32, -6, 15), "fold", part="head")
    # muzzle: the pointed prehensile upper lip, dark nostrils, the single short horn on the nose
    g.box((35, -4, 7), (37, 4, 12), "skin", part="muzzle")
    g.box((38, -1, 9), (38, 1, 11), "skin", part="muzzle")
    g.set(39, 0, 9, "skin", part="muzzle")
    g.box((37, -4, 8), (37, -3, 8), "fold", part="muzzle")
    g.set(37, -2, 11, "fold", part="muzzle")
    g.joint("muzzle", pivot=(35, 0.5, 9.5), parent="head")
    g.box((35, -1, 13), (37, 1, 14), "horn", part="horn")
    g.box((36, 0, 15), (37, 0, 16), "horn", part="horn")
    g.joint("horn", pivot=(36, 0.5, 13), rotate=(0, -8, 0), parent="muzzle")
    # ears: erect and rounded, a dark rim
    g.box((28, -6, 18), (29, -5, 20), "skin", part="ear_l")
    g.paint((28, -6, 20), (29, -5, 20), "fold", of="ear_l")
    g.joint("ear_l", pivot=(28.5, -5, 18), rotate=(8, -4, 0), parent="head")
    # the short tail with its dark tip
    g.box((-3, 0, 15), (-1, 0, 17), "skin", part="tail")
    g.joint("tail", pivot=(0, 0.5, 17), rotate=(0, -32, 10), parent="body")
    g.box((-5, 0, 15), (-4, 0, 17), "fold", part="tail_tip")
    g.joint("tail_tip", pivot=(-3.5, 0.5, 16), rotate=(0, -6, 0), parent="tail")
    g.mirror()
    g.set(37, 2, 11, "fold", part="muzzle")
    # the stride: the front left foot forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(22.5, -5.5, 8), rotate=(0, -16, 0), parent="body")
    g.joint("shin_fl", pivot=(22.5, -5.5, 4), rotate=(0, 22, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(22.5, 6.5, 8), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(4.5, -5.5, 8), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(4.5, -5.5, 4), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(4.5, 6.5, 8), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(28.5, 6, 18), rotate=(-12, 6, 0), parent="head")
