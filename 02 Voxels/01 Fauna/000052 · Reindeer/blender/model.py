"""000052 · Reindeer (Rangifer tarandus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, ruff, antler, hoof, white, eye. Size: 30 x 15 x 39 voxels posed.
Personality: resilient and spirited, tireless traveller of the frozen north. Pose: a brisk trot on legs with knees and
broad snowshoe hooves, the front left hoof forward with its knee folding, the white neck ruff puffed out, the head
turned to the camera, the tall branching antlers swept back with their brow tines over the face, the white tail up.
Expression: bright alert eyes with the pupils to the inside under brows lifting to the middle, a cheerful smile
under the fuzzy dark nose, painted flat."""


def build(g):
    # body: grey-brown, the creamy belly and the white rump patch
    g.box((0, -5, 12), (18, 5, 20), "coat", part="body")
    g.paint((1, -4, 12), (17, 4, 12), "ruff", of="body")
    g.paint((0, -5, 13), (2, -5, 19), "ruff", of="body")
    # legs: an upper leg and a shin each, the broad crescent hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 15)):
        g.box((x, -5, 7), (x + 2, -3, 11), "coat", part=leg)
        g.box((x, -5, 2), (x + 2, -3, 6), "coat", part=shin)
        g.box((x, -6, 0), (x + 3, -3, 1), "hoof", part=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 12), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 7), parent=leg)
    # neck: the creamy white mane, puffed out in front
    g.box((15, -3, 18), (19, 3, 24), "ruff", part="neck")
    g.box((19, -3, 17), (20, 3, 21), "ruff", part="neck")
    g.joint("neck", pivot=(16, 0.5, 19), rotate=(0, 8, 0), parent="body")
    # head: grey-brown on top of the neck
    g.box((17, -4, 23), (23, 4, 28), "coat", part="head")
    g.joint("head", pivot=(18, 0.5, 24), rotate=(3, -4, -14), parent="neck")
    # face, painted flat: white eyes with the dark pupils to the inside, brows lifting to the middle (alert)
    g.box((23, -3, 26), (23, -3, 27), "white", part="head")
    g.box((23, -2, 26), (23, -2, 27), "eye", part="head")
    g.set(23, -2, 28, "hoof", part="head")
    # muzzle: fur-covered, the fuzzy dark nose on its top front edge, a cheerful smile
    g.box((24, -2, 23), (26, 2, 25), "coat", part="muzzle")
    g.paint((26, -1, 25), (26, 1, 25), "hoof", of="muzzle")
    g.box((26, -1, 23), (26, 1, 23), "hoof", part="muzzle")
    g.set(26, -2, 24, "hoof", part="muzzle")
    g.joint("muzzle", pivot=(24, 0.5, 24), parent="head")
    # ears: small, out to the sides
    g.box((19, -4, 28), (20, -4, 29), "coat", part="ear_l")
    g.joint("ear_l", pivot=(19.5, -3.5, 28), rotate=(14, 0, 0), parent="head")
    # the tall branching antler: the beam sweeping up and back, tines forward, a brow tine over the face
    g.box((19, -3, 29), (20, -2, 30), "antler", part="horn_l")
    g.box((18, -4, 31), (19, -3, 35), "antler", part="horn_l")
    g.box((17, -5, 36), (18, -4, 38), "antler", part="horn_l")
    g.box((20, -4, 33), (21, -4, 33), "antler", part="horn_l")
    g.box((19, -5, 37), (20, -5, 37), "antler", part="horn_l")
    g.box((21, -2, 30), (22, -2, 30), "antler", part="horn_l")
    g.joint("horn_l", pivot=(19.5, -2.5, 29), rotate=(10, -10, 0), parent="head")
    # the short white-edged tail, up
    g.box((-2, -1, 17), (-1, 1, 19), "ruff", part="tail")
    g.joint("tail", pivot=(0, 0.5, 18), rotate=(0, 24, 0), parent="body")
    g.mirror()
    g.set(26, 2, 24, "hoof", part="muzzle")
    # the brisk trot: the front left hoof forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(16.5, -4, 12), rotate=(0, -18, 0), parent="body")
    g.joint("shin_fl", pivot=(16.5, -4, 7), rotate=(0, 28, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(16.5, 5, 12), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -4, 12), rotate=(0, 14, 0), parent="body")
    g.joint("shin_hl", pivot=(2.5, -4, 7), rotate=(0, -10, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(2.5, 5, 12), rotate=(0, -14, 0), parent="body")
    g.joint("ear_r", pivot=(19.5, 4.5, 28), rotate=(-18, 6, 0), parent="head")
