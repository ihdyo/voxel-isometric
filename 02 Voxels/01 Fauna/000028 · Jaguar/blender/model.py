"""000028 · Jaguar (Panthera onca) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, rosette, belly, muzzle, white, eye. Size: 40 x 15 x 24 voxels posed.
Personality: powerful and unhurried, sovereign of river and forest. Pose: a heavy, confident walk on thick legs, the
front left paw forward with its knee folding, the broad head low and turned to the camera, the sturdy tail curving
down and up again. Expression: steady golden-amber eyes with the pupils to the inside under heavy level brows, a
firm closed mouth under the black nose, painted flat."""


def build(g):
    # body: one stocky box, the cream belly and chest, big black rosettes with a spot inside on the flanks and back
    g.box((0, -5, 8), (19, 5, 16), "coat", part="body")
    g.paint((1, -4, 8), (18, 4, 8), "belly", of="body")
    g.paint((19, -4, 8), (19, 4, 12), "belly", of="body")
    for x, z in ((1, 13), (7, 13), (13, 13), (4, 9), (10, 9), (16, 9)):     # open rosettes in two staggered rows
        g.paint((x, -5, z), (x + 2, -5, z + 2), "rosette", of="body")
        g.paint((x + 1, -5, z + 1), (x + 1, -5, z + 1), "coat", of="body")
    for x in (3, 9, 15):
        g.paint((x, -4, 16), (x + 2, -2, 16), "rosette", of="body")
        g.paint((x + 1, -3, 16), (x + 1, -3, 16), "coat", of="body")
    # legs: thick 4 x 4 pillars, an upper leg and a shin, a black spot on each upper leg, cream paws
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 15)):
        g.box((x, -5, 4), (x + 3, -2, 7), "coat", part=leg)
        g.paint((x + 1, -5, 5), (x + 2, -5, 6), "rosette", of=leg)
        g.box((x, -5, 0), (x + 3, -2, 3), "coat", part=shin)
        g.paint((x, -5, 0), (x + 3, -2, 0), "belly", of=shin)
        g.joint(leg, pivot=(x + 2, -3, 8), parent="body")
        g.joint(shin, pivot=(x + 2, -3, 4), parent=leg)
    # head: broad and heavy, wider than the body, small rosettes on the cheeks
    g.box((19, -6, 11), (26, 6, 20), "coat", part="head")
    g.paint((24, -6, 11), (26, 6, 12), "belly", of="head")
    for x, z in ((21, 17), (23, 15), (21, 14)):
        g.set(x, -6, z, "rosette", part="head")
    g.paint((21, -2, 20), (22, -1, 20), "rosette", of="head")
    g.joint("head", pivot=(20, 0.5, 14), rotate=(3, 8, -14), parent="body")
    # face, painted flat: white eyes with the amber pupils to the inside, heavy level brows (steady)
    g.box((26, -4, 16), (26, -4, 17), "white", part="head")
    g.box((26, -3, 16), (26, -3, 17), "eye", part="head")
    g.box((26, -5, 18), (26, -3, 18), "rosette", part="head")
    # muzzle: the heavy jaw and whisker pads, the black nose on its top front edge, a firm mouth line, cream chin
    g.box((27, -3, 11), (29, 3, 15), "muzzle", part="muzzle")
    g.paint((27, -3, 11), (29, 3, 11), "belly", of="muzzle")
    g.paint((29, -1, 15), (29, 1, 15), "rosette", of="muzzle")
    g.set(29, 0, 14, "rosette", part="muzzle")
    g.box((29, -2, 12), (29, 2, 12), "rosette", part="muzzle")
    g.joint("muzzle", pivot=(27, 0.5, 13), parent="head")
    # ears: small rounded blocks with black backs
    g.box((21, -6, 21), (22, -4, 22), "coat", part="ear_l")
    g.paint((21, -6, 21), (21, -4, 22), "rosette", of="ear_l")
    g.joint("ear_l", pivot=(21.5, -5, 21), rotate=(8, 0, 0), parent="head")
    # the sturdy tail: two blocks with black rings, curving down and up again, a black tip
    g.box((-6, -1, 13), (-1, 1, 15), "coat", part="tail")
    g.paint((-3, -1, 13), (-3, 1, 15), "rosette", of="tail")
    g.joint("tail", pivot=(0, 0.5, 14), rotate=(0, -22, 10), parent="body")
    g.box((-10, -1, 13), (-7, 1, 15), "coat", part="tail_tip")
    g.paint((-8, -1, 13), (-8, 1, 15), "rosette", of="tail_tip")
    g.paint((-10, -1, 13), (-10, 1, 15), "rosette", of="tail_tip")
    g.joint("tail_tip", pivot=(-6.5, 0.5, 14), rotate=(0, 24, 6), parent="tail")
    g.mirror()
    # a heavy walk: the front left paw forward with its knee folding, the hind left back, the right side the other way
    g.joint("leg_fl", pivot=(17, -3, 8), rotate=(0, -16, 0), parent="body")
    g.joint("shin_fl", pivot=(17, -3, 4), rotate=(0, 24, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(17, 4, 8), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -3, 8), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -3, 4), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 4, 8), rotate=(0, -14, 0), parent="body")
    g.joint("ear_r", pivot=(21.5, 6, 21), rotate=(-10, 8, 0), parent="head")
