"""000037 · Spotted Hyena (Crocuta crocuta) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, spot, muzzle, mane, white, eye. Size: 33 x 13 x 24 voxels posed.
Personality: bold and tenacious, trotting across the open savanna. Pose: the sloping lope, the body in two sections:
the low hindquarters and the tall muscular shoulders on longer front legs with knees, the front left paw forward, the
big head turned to the camera, the round ears up, the short dark tail hanging. Expression: dark eyes with the pupils
to the inside under brows lifting to the middle (cheeky), a toothy grin on the broad dark muzzle, painted flat."""


def build(g):
    # body: the low hindquarters, spotted
    g.box((0, -4, 8), (8, 4, 14), "coat", part="body")
    for x, z in ((1, 12), (4, 10), (6, 12), (2, 9)):
        g.paint((x, -4, z), (x + 1, -4, z + 1), "spot", of="body")
    # torso: the tall shoulders and thick neck, hinged at the waist, the coarse mane crest along the top
    g.box((7, -5, 10), (17, 5, 18), "coat", part="torso")
    g.box((8, -1, 19), (15, 1, 19), "mane", part="torso")
    g.paint((8, -1, 18), (16, 1, 18), "mane", of="torso")
    for x, z in ((9, 15), (12, 12), (14, 15), (10, 11)):
        g.paint((x, -5, z), (x + 1, -5, z + 1), "spot", of="torso")
    g.joint("torso", pivot=(7.5, 0.5, 12), rotate=(0, -4, 0), parent="body")
    # legs: the hind legs short, the front legs long with knees; dark lower legs
    g.box((1, -4, 4), (3, -2, 7), "coat", part="leg_hl")
    g.box((1, -4, 0), (3, -2, 3), "muzzle", part="shin_hl")
    g.joint("leg_hl", pivot=(2.5, -3, 8), parent="body")
    g.joint("shin_hl", pivot=(2.5, -3, 4), parent="leg_hl")
    g.box((13, -4, 5), (15, -2, 9), "coat", part="leg_fl")
    g.paint((13, -4, 7), (14, -4, 8), "spot", of="leg_fl")
    g.box((13, -4, 0), (15, -2, 4), "coat", part="shin_fl")
    g.paint((13, -4, 0), (15, -2, 2), "muzzle", of="shin_fl")
    g.joint("leg_fl", pivot=(14.5, -3, 10), parent="torso")
    g.joint("shin_fl", pivot=(14.5, -3, 5), parent="leg_fl")
    # head: big and broad on the front of the shoulders
    g.box((17, -5, 12), (23, 5, 19), "coat", part="head")
    g.joint("head", pivot=(18, 0.5, 15), rotate=(3, 6, -14), parent="torso")
    # face, painted flat: white eyes with the dark pupils to the inside, brows lifting to the middle (cheeky)
    g.box((23, -4, 16), (23, -4, 17), "white", part="head")
    g.box((23, -3, 16), (23, -3, 17), "eye", part="head")
    g.set(23, -5, 18, "spot", part="head")
    g.box((23, -4, 19), (23, -3, 19), "spot", part="head")
    # muzzle: broad and dark, a toothy grin along its front
    g.box((24, -3, 12), (26, 3, 15), "muzzle", part="muzzle")
    g.box((26, -2, 13), (26, 2, 13), "white", part="muzzle")
    g.set(26, -3, 14, "white", part="muzzle")
    g.joint("muzzle", pivot=(24, 0.5, 13.5), parent="head")
    # ears: big and rounded, set high, dark inside
    g.box((18, -5, 20), (19, -3, 22), "coat", part="ear_l")
    g.paint((19, -4, 20), (19, -4, 21), "spot", of="ear_l")
    g.joint("ear_l", pivot=(18.5, -4, 20), rotate=(8, -4, 0), parent="head")
    # the short tail, hanging, the dark brush at its tip
    g.box((-3, -1, 12), (-1, 1, 13), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 13), rotate=(0, -26, 8), parent="body")
    g.box((-6, -1, 12), (-4, 1, 13), "muzzle", part="tail_tip")
    g.joint("tail_tip", pivot=(-3.5, 0.5, 12.5), rotate=(0, -10, 0), parent="tail")
    g.mirror()
    # the other corner of the grin
    g.set(26, 3, 14, "white", part="muzzle")
    # the lope: the front left paw forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(14.5, -3, 10), rotate=(0, -18, 0), parent="torso")
    g.joint("shin_fl", pivot=(14.5, -3, 5), rotate=(0, 24, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(14.5, 4, 10), rotate=(0, 12, 0), parent="torso")
    g.joint("leg_hl", pivot=(2.5, -3, 8), rotate=(0, 14, 0), parent="body")
    g.joint("shin_hl", pivot=(2.5, -3, 4), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(2.5, 4, 8), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(18.5, 5, 20), rotate=(-12, -2, 0), parent="head")
