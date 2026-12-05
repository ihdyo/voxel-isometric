"""000044 · White Rhinoceros (Ceratotherium simum) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, shade, horn, nail, white, eye. Size: 48 x 20 x 25 voxels posed.
Personality: stoic and peaceful, gentle giant of the short-grass plains. Pose: a heavy, unhurried grazing stride on
thick pillar legs, the front left foot forward with its knee folding, the big long head low and turned to the camera,
the long front horn and the shorter rear horn sweeping up, the nuchal hump high behind the head, the tail swishing.
Expression: calm dark eyes on the sides of the head under a heavy lid, a contented wide square lip, painted flat."""


def build(g):
    # body: a massive barrel, the darker skin folds round the shoulders and thighs, the nuchal hump over the shoulders
    g.box((0, -9, 9), (28, 9, 21), "skin", part="body")
    g.box((21, -6, 22), (28, 6, 24), "skin", part="body")
    for x in (7, 20):
        g.paint((x, -9, 10), (x, -9, 20), "shade", of="body")
        g.paint((x, -8, 21), (x, 8, 21), "shade", of="body")
    g.paint((1, -8, 9), (27, 8, 9), "shade", of="body")
    # legs: thick 5 x 5 pillars, an upper leg and a shin each, three pale toenails in front
    for leg, shin, x in (("leg_hl", "shin_hl", 2), ("leg_fl", "shin_fl", 21)):
        g.box((x, -9, 5), (x + 4, -5, 8), "skin", part=leg)
        g.box((x, -9, 0), (x + 4, -5, 4), "skin", part=shin)
        for y in (-9, -7, -5):
            g.set(x + 4, y, 0, "nail", part=shin)
        g.joint(leg, pivot=(x + 2.5, -6.5, 9), parent="body")
        g.joint(shin, pivot=(x + 2.5, -6.5, 5), parent=leg)
    # head: big, long and rectangular (as wide as most of the body), carried low; the rear horn on top
    g.box((28, -7, 9), (37, 7, 19), "skin", part="head")
    g.paint((28, -7, 13), (29, -7, 18), "shade", of="head")
    g.joint("head", pivot=(29, 0.5, 15), rotate=(3, 10, -14), parent="body")
    g.box((34, -1, 20), (36, 1, 22), "horn", part="horn_2")
    g.joint("horn_2", pivot=(35, 0.5, 20), rotate=(0, -8, 0), parent="head")
    # eyes painted flat on the sides of the head: white with the dark pupil towards the nose, a calm heavy lid
    g.box((33, -7, 15), (33, -7, 16), "white", part="head")
    g.box((34, -7, 15), (34, -7, 16), "eye", part="head")
    g.box((33, -7, 17), (34, -7, 17), "shade", part="head")
    # muzzle: the wide, flat, square grazing lip (as wide as the head), dark nostrils, a contented mouth line
    g.box((38, -7, 8), (41, 7, 14), "skin", part="muzzle")
    g.box((41, -6, 9), (41, 6, 9), "shade", part="muzzle")
    g.set(41, -3, 13, "shade", part="muzzle")
    g.joint("muzzle", pivot=(38, 0.5, 11), parent="head")
    # the long front horn on the nose, tapering up
    g.box((39, -1, 15), (41, 1, 17), "horn", part="horn")
    g.box((40, -1, 18), (41, 0, 20), "horn", part="horn")
    g.box((41, 0, 21), (41, 0, 22), "horn", part="horn")
    g.joint("horn", pivot=(40, 0.5, 15), rotate=(0, -10, 0), parent="muzzle")
    # ears: tubular, turned forward
    g.box((30, -7, 20), (31, -6, 22), "skin", part="ear_l")
    g.paint((31, -7, 20), (31, -6, 21), "shade", of="ear_l")
    g.joint("ear_l", pivot=(30.5, -6, 20), rotate=(10, -6, 0), parent="head")
    # the short tail with its dark tuft
    g.box((-3, 0, 17), (-1, 0, 19), "skin", part="tail")
    g.joint("tail", pivot=(0, 0.5, 19), rotate=(0, -34, 10), parent="body")
    g.box((-5, 0, 17), (-4, 0, 19), "shade", part="tail_tip")
    g.joint("tail_tip", pivot=(-3.5, 0.5, 18), rotate=(0, -6, 0), parent="tail")
    g.mirror()
    # the nostril on the other side
    g.set(41, 3, 13, "shade", part="muzzle")
    # the grazing stride: the front left foot forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(23.5, -6.5, 9), rotate=(0, -14, 0), parent="body")
    g.joint("shin_fl", pivot=(23.5, -6.5, 5), rotate=(0, 20, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(23.5, 7.5, 9), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(4.5, -6.5, 9), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(4.5, -6.5, 5), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(4.5, 7.5, 9), rotate=(0, -10, 0), parent="body")
    g.joint("ear_r", pivot=(30.5, 7, 20), rotate=(-14, 4, 0), parent="head")
