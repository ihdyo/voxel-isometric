"""000026 · Snow Leopard (Panthera uncia) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, spot, belly, nose, white, eye. Size: 42 x 13 x 23 voxels posed.
Personality: quiet and elusive, the ghost of the high peaks. Pose: a low, stealthy stride on thick legs with wide snow
paws, the front left paw reaching with its knee folding, the head low and turned to the camera, the extra-long banded
tail sweeping low and curling up at the end. Expression: calm pale-green eyes with the pupils to the inside under
level brows, a small pink nose and a soft closed smile, painted flat."""


def build(g):
    # body: one long bulky box, the cream belly and chest, open dark rosettes on the flanks and the back
    g.box((0, -5, 8), (16, 5, 15), "coat", part="body")
    g.paint((1, -4, 8), (15, 4, 8), "belly", of="body")
    g.paint((16, -3, 8), (16, 3, 12), "belly", of="body")
    for x, z in ((1, 12), (7, 12), (12, 11), (4, 9)):
        g.paint((x, -5, z), (x + 2, -5, z + 2), "spot", of="body")
        g.paint((x + 1, -5, z + 1), (x + 1, -5, z + 1), "coat", of="body")
    for x in (2, 8, 13):
        g.paint((x, -4, 15), (x + 2, -2, 15), "spot", of="body")
        g.paint((x + 1, -3, 15), (x + 1, -3, 15), "coat", of="body")
    # legs: thick 4 x 4 pillars, an upper leg and a shin, the wide furry snow paw a voxel longer, cream underneath
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 12)):
        g.box((x, -5, 4), (x + 3, -2, 7), "coat", part=leg)
        g.paint((x + 1, -5, 5), (x + 2, -5, 6), "spot", of=leg)
        g.box((x, -5, 0), (x + 3, -2, 3), "coat", part=shin)
        g.box((x, -5, 0), (x + 4, -2, 1), "coat", part=shin)
        g.paint((x, -5, 0), (x + 4, -2, 0), "belly", of=shin)
        g.joint(leg, pivot=(x + 2, -3, 8), parent="body")
        g.joint(shin, pivot=(x + 2, -3, 4), parent=leg)
    # head: a compact round box on the front of the body, pale cheeks and chin, a few spots on the cheek and crown
    g.box((16, -5, 11), (23, 5, 19), "coat", part="head")
    g.paint((21, -5, 11), (23, 5, 12), "belly", of="head")
    g.paint((18, -5, 15), (19, -5, 16), "spot", of="head")
    g.paint((17, -3, 19), (18, -2, 19), "spot", of="head")
    g.joint("head", pivot=(17, 0.5, 14), rotate=(3, 8, -14), parent="body")
    # face, painted flat: white eyes with the green pupils to the inside, level dark brows (calm)
    g.box((23, -4, 15), (23, -4, 16), "white", part="head")
    g.box((23, -3, 15), (23, -3, 16), "eye", part="head")
    g.box((23, -4, 17), (23, -3, 17), "spot", part="head")
    # muzzle: cream, the pink nose on its top front edge, a soft closed smile under it
    g.box((24, -2, 11), (26, 2, 14), "belly", part="muzzle")
    g.paint((26, -1, 14), (26, 1, 14), "nose", of="muzzle")
    g.set(26, 0, 13, "nose", part="muzzle")
    g.box((26, -1, 11), (26, 1, 11), "spot", part="muzzle")
    g.set(26, -2, 12, "spot", part="muzzle")
    g.joint("muzzle", pivot=(24, 0.5, 12.5), parent="head")
    # ears: small rounded blocks with dark backs
    g.box((18, -5, 20), (19, -3, 21), "coat", part="ear_l")
    g.paint((18, -5, 20), (18, -3, 21), "spot", of="ear_l")
    g.joint("ear_l", pivot=(18.5, -4, 20), rotate=(8, 0, 0), parent="head")
    # the extra-long thick tail in two blocks, dark bands right round it, a dark tip
    g.box((-7, -2, 12), (-1, 2, 15), "coat", part="tail")
    for x in (-3, -6):
        g.paint((x, -2, 12), (x, 2, 15), "spot", of="tail")
    g.joint("tail", pivot=(0, 0.5, 13.5), rotate=(0, -12, 14), parent="body")
    g.box((-14, -2, 12), (-8, 2, 15), "coat", part="tail_tip")
    for x in (-10, -13, -14):
        g.paint((x, -2, 12), (x, 2, 15), "spot", of="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 13.5), rotate=(0, 30, 10), parent="tail")
    g.mirror()
    # the other corner of the smile (the mirror copies y < 0 only)
    g.set(26, 2, 12, "spot", part="muzzle")
    # a stalking stride: the front left paw reaching with its knee folding, the hind left pushing back
    g.joint("leg_fl", pivot=(14, -3, 8), rotate=(0, -18, 0), parent="body")
    g.joint("shin_fl", pivot=(14, -3, 4), rotate=(0, 28, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(14, 4, 8), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -3, 8), rotate=(0, 14, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -3, 4), rotate=(0, -12, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 4, 8), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(18.5, 5, 20), rotate=(-14, 10, 0), parent="head")
