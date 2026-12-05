"""000069 · Indian Peafowl (Pavo cristatus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: neck, train, eye_spot, face, eye. Size: 34 x 12 x 28 voxels posed.
Personality: regal and theatrical, proud showstopper of the forest clearing. Pose: a stately strut on two legs with
knees, the left foot stepping forward, the cobalt chest held high, the slim neck up and the head turned to the camera
with its fan crest erect, the long emerald train sweeping behind with its golden-blue eyespots. Expression:
aristocratic dark eyes between crisp white cheek stripes, a calm level look, painted flat."""


def build(g):
    # legs, both the same: the upper leg and the shin hinged at the knee, on a three-toed foot
    for side, y in (("l", -2), ("r", 2)):
        g.box((5, y, 6), (5, y, 8), "eye", part=f"leg_{side}")
        g.joint(f"leg_{side}", pivot=(5.5, y + 0.5, 9), parent="body")
        g.box((5, y, 1), (5, y, 5), "eye", part=f"shin_{side}")
        g.joint(f"shin_{side}", pivot=(5.5, y + 0.5, 6), parent=f"leg_{side}")
        g.box((4, y, 0), (7, y, 0), "eye", part=f"foot_{side}")
        g.joint(f"foot_{side}", pivot=(5.5, y + 0.5, 1), parent=f"shin_{side}")
    # body: the iridescent cobalt breast and body
    g.box((0, -4, 9), (9, 4, 16), "neck", part="body")
    # wings: folded, bronze-green
    g.box((0, -5, 10), (7, -5, 15), "train", part="wing_l")
    g.joint("wing_l", pivot=(7, -4.5, 15), parent="body")
    # the long train in two blocks, sweeping behind, rows of eyespots (a golden ring round a blue heart)
    g.box((-10, -3, 9), (-1, 3, 11), "train", part="tail")
    g.box((-20, -3, 9), (-11, 3, 11), "train", part="tail_tip")
    for part, xs in (("tail", (-9, -4)), ("tail_tip", (-19, -14))):
        for x in xs:
            g.paint((x, -3, 11), (x + 2, -1, 11), "eye_spot", of=part)
            g.set(x + 1, -2, 11, "neck", part=part)
            g.paint((x + 1, -3, 9), (x + 2, -3, 10), "eye_spot", of=part)
    g.joint("tail", pivot=(0, 0.5, 10), rotate=(0, -6, 6), parent="body")
    g.joint("tail_tip", pivot=(-10.5, 0.5, 10), rotate=(0, -8, 6), parent="tail")
    # neck: slim and cobalt, rising from the chest
    g.box((8, -2, 15), (10, 2, 21), "neck", part="neck")
    g.joint("neck", pivot=(9, 0.5, 16), rotate=(0, -6, 0), parent="body")
    # head: small and cobalt, the white cheek stripes, the fan crest of feathers with golden tips
    g.box((8, -2, 21), (12, 2, 24), "neck", part="head")
    g.paint((10, -2, 24), (12, -2, 24), "face", of="head")
    g.paint((10, -2, 22), (12, -2, 22), "face", of="head")
    for y, h in ((-1, 26), (0, 27), (1, 26)):
        g.box((9, y, 25), (9, y, h - 1), "neck", part="head")
        g.set(9, y, h, "eye_spot", part="head")
    g.joint("head", pivot=(9, 0.5, 21.5), rotate=(3, -4, -14), parent="neck")
    # face, painted flat: dark eyes between the white stripes, a level look
    g.set(12, -2, 23, "eye", part="head")
    g.set(12, -1, 23, "face", part="head")
    # beak: small and pale
    g.box((13, 0, 22), (13, 0, 22), "face", part="beak")
    g.joint("beak", pivot=(13, 0.5, 22.5), parent="head")
    g.mirror()
    # the strut: the left foot stepping forward, its knee folding, the right leg pushing back
    g.joint("leg_l", pivot=(5.5, -1.5, 9), rotate=(0, -20, 0), parent="body")
    g.joint("shin_l", pivot=(5.5, -1.5, 6), rotate=(0, 24, 0), parent="leg_l")
    g.joint("foot_l", pivot=(5.5, -1.5, 1), rotate=(0, -4, 0), parent="shin_l")
    g.joint("leg_r", pivot=(5.5, 2.5, 9), rotate=(0, 12, 0), parent="body")
