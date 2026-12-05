"""000054 · Highland Cattle (Bos taurus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, fringe, horn, muzzle, white, eye. Size: 38 x 24 x 24 voxels posed.
Personality: gentle and cozy, unbothered by Scottish drizzle. Pose: a relaxed pasture stroll on stocky legs with
knees, the front left hoof forward, the shaggy head turned to the camera and tilted a little, the wide pale horns
sweeping out and up, the tufted tail swinging. Expression: one warm friendly eye peeking out under the thick ginger
fringe (the other hidden), a broad happy smile under the pale nose, painted flat."""


def build(g):
    # body: one long shaggy ginger box, a darker shaggy fringe hanging along the lower flank
    g.box((0, -6, 9), (22, 6, 18), "coat", part="body")
    g.paint((1, -6, 9), (21, -6, 10), "fringe", of="body")
    # legs: stocky 4 x 4, an upper leg and a shin each, pale hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 18)):
        g.box((x, -6, 5), (x + 3, -3, 8), "coat", part=leg)
        g.box((x, -6, 0), (x + 3, -3, 4), "coat", part=shin)
        g.paint((x, -6, 0), (x + 3, -3, 0), "muzzle", of=shin)
        g.joint(leg, pivot=(x + 2, -4.5, 9), parent="body")
        g.joint(shin, pivot=(x + 2, -4.5, 5), parent=leg)
    # head: a shaggy box, the thick fringe (dossan) hanging over the eyes
    g.box((22, -6, 10), (28, 6, 19), "coat", part="head")
    g.box((26, -6, 15), (29, 6, 20), "fringe", part="head")
    g.joint("head", pivot=(23, 0.5, 15), rotate=(4, 4, -14), parent="body")
    # face, painted flat: one warm eye peeking out under the fringe on the camera side
    g.set(29, -4, 15, "white", part="head")
    g.set(29, -3, 15, "eye", part="head")
    # muzzle: broad and pale, the dark nostrils, a broad happy smile
    g.box((29, -3, 10), (31, 3, 14), "muzzle", part="muzzle")
    g.set(31, -2, 13, "eye", part="muzzle")
    g.box((31, -1, 11), (31, 1, 11), "eye", part="muzzle")
    g.set(31, -2, 12, "eye", part="muzzle")
    g.joint("muzzle", pivot=(29, 0.5, 12), parent="head")
    # the wide pale horns: out to the side, then up, dark tips
    g.box((24, -11, 17), (25, -6, 18), "horn", part="horn_l")
    g.box((24, -12, 19), (25, -11, 21), "horn", part="horn_l")
    g.box((24, -12, 21), (25, -12, 21), "eye", part="horn_l")
    g.joint("horn_l", pivot=(24.5, -5.5, 17.5), rotate=(-8, 0, 6), parent="head")
    # ears: shaggy, under the horns
    g.box((23, -7, 14), (24, -6, 15), "fringe", part="ear_l")
    g.joint("ear_l", pivot=(23.5, -5.5, 14.5), rotate=(-10, 0, 0), parent="head")
    # the tail with its shaggy tuft, swinging
    g.box((-3, 0, 15), (-1, 0, 16), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 16), rotate=(0, -32, 16), parent="body")
    g.box((-5, -1, 14), (-4, 1, 16), "fringe", part="tail_tip")
    g.joint("tail_tip", pivot=(-3.5, 0.5, 15), rotate=(0, -6, 8), parent="tail")
    g.mirror()
    # the other eye hidden under the fringe (a lopsided, sleepy charm), the other smile corner
    g.set(29, 4, 15, "fringe", part="head")
    g.set(29, 3, 15, "fringe", part="head")
    g.set(31, 2, 13, "eye", part="muzzle")
    g.set(31, 2, 12, "eye", part="muzzle")
    # the stroll: the front left hoof forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(20, -4.5, 9), rotate=(0, -16, 0), parent="body")
    g.joint("shin_fl", pivot=(20, -4.5, 5), rotate=(0, 22, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(20, 5.5, 9), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -4.5, 9), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -4.5, 5), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 5.5, 9), rotate=(0, -12, 0), parent="body")
