"""000071 · Shoebill (Balaeniceps rex) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, bill, leg, iris, eye. Size: 27 x 13 x 35 voxels posed.
Personality: stoic and prehistoric, an ancient swamp statue with a secret grin. Pose: standing tall on the long black
stilt legs, the left foot stepping out slowly, the head tucked a little into the shoulders and turned to the camera,
the enormous clog bill resting downward, the wispy tuft at the back of the head. Expression: intense forward-facing
pale-gold eyes with the pupils to the inside under a heavy level brow, the secret hooked grin along the bill,
painted flat."""


def build(g):
    # legs, both the same: the upper leg and the shin hinged at the knee, big splayed toes
    for side, y in (("l", -2), ("r", 2)):
        g.box((5, y, 9), (5, y, 13), "leg", part=f"leg_{side}")
        g.joint(f"leg_{side}", pivot=(5.5, y + 0.5, 14), parent="body")
        g.box((5, y, 2), (5, y, 8), "leg", part=f"shin_{side}")
        g.joint(f"shin_{side}", pivot=(5.5, y + 0.5, 9), parent=f"leg_{side}")
        g.box((3, y, 0), (8, y, 1), "leg", part=f"foot_{side}")
        g.box((5, y - 1, 0), (6, y + 1, 0), "leg", part=f"foot_{side}")
        g.joint(f"foot_{side}", pivot=(5.5, y + 0.5, 2), parent=f"shin_{side}")
    # body: a big slate-grey box
    g.box((0, -5, 14), (10, 5, 24), "plumage", part="body")
    # wings: broad, folded along the flanks
    g.box((-1, -6, 15), (9, -6, 23), "plumage", part="wing_l")
    g.paint((-1, -6, 15), (1, -6, 23), "eye", of="wing_l")
    g.joint("wing_l", pivot=(8, -5.5, 23), parent="body")
    # tail: short
    g.box((-3, -2, 15), (-1, 2, 17), "plumage", part="tail")
    g.joint("tail", pivot=(0, 0.5, 16), rotate=(0, -16, 0), parent="body")
    # neck: short and thick
    g.box((8, -3, 23), (11, 3, 26), "plumage", part="neck")
    g.joint("neck", pivot=(9.5, 0.5, 23.5), rotate=(0, 6, 0), parent="body")
    # head: big, the wispy tuft at the back
    g.box((8, -4, 25), (15, 4, 32), "plumage", part="head")
    g.box((8, -1, 33), (9, 1, 34), "plumage", part="head")
    g.joint("head", pivot=(9, 0.5, 26), rotate=(3, 4, -14), parent="neck")
    # face, painted flat: intense pale-gold eyes with the pupils to the inside, a heavy level brow
    g.box((15, -4, 30), (15, -4, 31), "iris", part="head")
    g.box((15, -3, 30), (15, -3, 31), "eye", part="head")
    g.box((15, -4, 32), (15, -3, 32), "eye", part="head")
    # beak: the enormous clog bill, resting downward, the dark hooked nail, the secret grin along its side
    g.box((16, -3, 25), (21, 3, 29), "bill", part="beak")
    g.box((21, -1, 24), (21, 1, 24), "eye", part="beak")
    g.set(16, -3, 27, "eye", part="beak")
    g.box((17, -3, 26), (20, -3, 26), "eye", part="beak")
    g.joint("beak", pivot=(16, 0.5, 27), rotate=(0, 16, 0), parent="head")
    g.mirror()
    # a slow step: the left foot out, the knee folding
    g.joint("leg_l", pivot=(5.5, -1.5, 14), rotate=(0, -14, 0), parent="body")
    g.joint("shin_l", pivot=(5.5, -1.5, 9), rotate=(0, 18, 0), parent="leg_l")
    g.joint("leg_r", pivot=(5.5, 2.5, 14), rotate=(0, 8, 0), parent="body")
