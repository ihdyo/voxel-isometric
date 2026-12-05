"""000047 · Okapi (Okapia johnstoni) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, stripe, sock, face, horn, eye. Size: 32 x 15 x 37 voxels posed.
Personality: elusive and gentle, secret forest cousin of the giraffe. Pose: a quiet, graceful step on long legs with
knees, the front left hoof forward with its knee folding, the back sloping down from the shoulders, the tall neck
upright, the pale-faced head turned to the camera, the big ears out, the tufted tail hanging. Expression: large dark
eyes with a pale glint on the pale grey face, a gentle closed smile, painted flat."""


def build(g):
    # body: chocolate, the shoulders a step higher than the rump, white zebra stripes across the hindquarters
    g.box((0, -5, 13), (18, 5, 21), "coat", part="body")
    g.box((12, -5, 22), (18, 5, 23), "coat", part="body")
    for z in (14, 16, 18):
        g.paint((0, -5, z), (6, -5, z), "stripe", of="body")
    # legs: an upper leg and a shin each, striped upper legs, white stockings, dark fetlocks and hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 15)):
        g.box((x, -5, 7), (x + 2, -3, 12), "coat", part=leg)
        for z in (8, 10):
            g.paint((x, -5, z), (x + 2, -3, z), "stripe", of=leg)
        g.box((x, -5, 0), (x + 2, -3, 6), "sock", part=shin)
        g.paint((x, -5, 0), (x + 2, -3, 1), "coat", of=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 13), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 7), parent=leg)
    # neck: tall and upright, growing out of the shoulders
    g.box((15, -3, 21), (18, 3, 29), "coat", part="neck")
    g.joint("neck", pivot=(16.5, 0.5, 22), rotate=(0, -4, 0), parent="body")
    # head: dark crown, the pale grey cheeks and face
    g.box((15, -4, 29), (22, 4, 34), "coat", part="head")
    g.paint((20, -4, 29), (22, 4, 33), "face", of="head")
    g.paint((18, -4, 29), (19, -4, 31), "face", of="head")
    g.joint("head", pivot=(16.5, 0.5, 30), rotate=(3, 4, -14), parent="neck")
    # face, painted flat: large dark eyes with a pale glint on the top inner corner
    g.box((22, -3, 32), (22, -2, 33), "eye", part="head")
    g.set(22, -2, 33, "face", part="head")
    # muzzle: tapering, pale, the dark nose on its top front edge, a gentle smile
    g.box((23, -2, 29), (24, 2, 31), "face", part="muzzle")
    g.paint((24, -1, 31), (24, 1, 31), "coat", of="muzzle")
    g.box((24, -1, 29), (24, 1, 29), "coat", part="muzzle")
    g.joint("muzzle", pivot=(23, 0.5, 30), parent="head")
    # ears: big and mobile, out to the sides
    g.box((18, -6, 33), (19, -4, 35), "coat", part="ear_l")
    g.paint((19, -5, 33), (19, -5, 34), "face", of="ear_l")
    g.joint("ear_l", pivot=(18.5, -4, 33), rotate=(22, -4, 0), parent="head")
    # ossicones: short skin-covered horns, dark
    g.box((18, -2, 35), (18, -2, 36), "horn", part="horn_l")
    g.joint("horn_l", pivot=(18.5, -1.5, 35), parent="head")
    # the slender tail with its dark tuft, hanging
    g.box((-5, 0, 19), (-1, 0, 20), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 20), rotate=(0, -36, 10), parent="body")
    g.box((-8, -1, 18), (-6, 1, 20), "horn", part="tail_tip")
    g.joint("tail_tip", pivot=(-5.5, 0.5, 19), rotate=(0, -10, 0), parent="tail")
    g.mirror()
    # the graceful step: the front left hoof forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(16.5, -4, 13), rotate=(0, -16, 0), parent="body")
    g.joint("shin_fl", pivot=(16.5, -4, 7), rotate=(0, 24, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(16.5, 5, 13), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -4, 13), rotate=(0, 14, 0), parent="body")
    g.joint("shin_hl", pivot=(2.5, -4, 7), rotate=(0, -10, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(2.5, 5, 13), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(18.5, 5, 33), rotate=(-14, 4, 0), parent="head")
