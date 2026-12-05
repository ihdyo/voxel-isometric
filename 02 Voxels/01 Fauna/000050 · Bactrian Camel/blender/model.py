"""000050 · Bactrian Camel (Camelus bactrianus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, shag, muzzle, white, eye. Size: 44 x 15 x 31 voxels posed.
Personality: steadfast and unhurried, a seasoned desert navigator. Pose: a measured desert stride on long legs with
knees and broad padded feet, the front left foot forward with its knee folding, the two tall humps standing up, the
neck dipping forward in an S and the head raised proudly and turned to the camera, the tufted tail hanging.
Expression: calm half-lidded eyes under long dark lashes, a gentle closed smile on the split lip, painted flat."""


def build(g):
    # body: one long box, the two tall humps on top with shaggy crowns
    g.box((0, -6, 15), (22, 6, 24), "coat", part="body")
    for x in (2, 13):                     # each hump in two steps, rounded (a dark crown on top read as a hollow box)
        g.box((x, -5, 25), (x + 7, 5, 27), "coat", part="body")
        g.box((x + 1, -4, 28), (x + 6, 4, 30), "coat", part="body")
    # legs: an upper leg and a shin each, the shaggy upper front legs, broad padded feet
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 17)):
        g.box((x, -6, 7), (x + 3, -3, 14), "coat", part=leg)
        g.box((x, -6, 0), (x + 3, -3, 6), "coat", part=shin)
        g.box((x, -7, 0), (x + 4, -3, 1), "coat", part=shin)
        g.paint((x, -7, 0), (x + 4, -3, 0), "muzzle", of=shin)
        g.joint(leg, pivot=(x + 2, -4.5, 15), parent="body")
        g.joint(shin, pivot=(x + 2, -4.5, 7), parent=leg)
    g.paint((17, -6, 10), (20, -3, 14), "shag", of="leg_fl")
    # neck: dipping forward from the chest, the shaggy mane hanging under the throat
    g.box((20, -4, 18), (27, 4, 23), "coat", part="neck")
    g.box((21, -3, 15), (26, 3, 17), "shag", part="neck")
    g.joint("neck", pivot=(21, 0.5, 21), rotate=(0, 18, 0), parent="body")
    # head: a big box raised proudly on the end of the neck
    g.box((26, -4, 20), (33, 4, 27), "coat", part="head")
    g.joint("head", pivot=(27, 0.5, 23), rotate=(3, -30, -14), parent="neck")
    # face, painted flat: calm half-lidded eyes (a white eye with the pupil to the inside under a dark lid) and the
    # long dark lashes reaching out past them
    g.set(33, -4, 25, "white", part="head")
    g.set(33, -3, 25, "eye", part="head")
    g.box((33, -4, 26), (33, -3, 26), "eye", part="head")
    g.set(33, -4, 27, "eye", part="head")
    # muzzle: the pale split lip, the nostrils, a gentle closed smile
    g.box((34, -3, 20), (36, 3, 24), "muzzle", part="muzzle")
    g.box((36, -1, 20), (36, 1, 20), "eye", part="muzzle")
    g.set(36, -2, 21, "eye", part="muzzle")
    g.set(36, 0, 21, "eye", part="muzzle")
    g.set(36, -2, 24, "eye", part="muzzle")
    g.joint("muzzle", pivot=(34, 0.5, 22), parent="head")
    # ears: small, pale inside
    g.box((27, -4, 28), (28, -4, 29), "coat", part="ear_l")
    g.set(28, -4, 28, "muzzle", part="ear_l")
    g.joint("ear_l", pivot=(27.5, -3.5, 28), rotate=(10, 0, 0), parent="head")
    # the tail with its dark tuft, hanging
    g.box((-4, 0, 21), (-1, 0, 22), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 22), rotate=(0, -36, 8), parent="body")
    g.box((-6, -1, 20), (-5, 1, 22), "shag", part="tail_tip")
    g.joint("tail_tip", pivot=(-4.5, 0.5, 21), rotate=(0, -8, 0), parent="tail")
    g.mirror()
    g.set(36, 2, 21, "eye", part="muzzle")
    g.set(36, 2, 24, "eye", part="muzzle")
    # the measured stride: the front left foot forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(19, -4.5, 15), rotate=(0, -14, 0), parent="body")
    g.joint("shin_fl", pivot=(19, -4.5, 7), rotate=(0, 22, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(19, 5.5, 15), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -4.5, 15), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -4.5, 7), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 5.5, 15), rotate=(0, -10, 0), parent="body")
    g.joint("ear_r", pivot=(27.5, 4.5, 28), rotate=(-12, 0, 0), parent="head")
