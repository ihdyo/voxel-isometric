"""000063 · American Beaver (Castor canadensis) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, belly, tail, tooth, white, eye. Size: 32 x 13 x 14 voxels posed.
Personality: industrious and cheerful, tireless woodland architect. Pose: a sturdy waddle on short legs, the front
left paw forward, the chunky body low, the head turned to the camera, the broad flat leathery paddle tail resting
behind. Expression: cheerful dark eyes with the pupils to the inside under brows lifting to the middle, chubby
cheeks and the two bright orange front teeth in a buck-toothed grin, painted flat."""


def build(g):
    # body: a chunky glossy chestnut box, the softer underfur below
    g.box((0, -5, 3), (13, 5, 11), "coat", part="body")
    g.paint((1, -4, 3), (12, 4, 3), "belly", of="body")
    # legs: short front paws; the hind legs with wide dark webbed feet
    g.box((10, -5, 0), (12, -3, 2), "coat", part="leg_fl")
    g.joint("leg_fl", pivot=(11.5, -4, 3), parent="body")
    g.box((1, -5, 1), (3, -3, 2), "coat", part="leg_hl")
    g.box((0, -6, 0), (4, -3, 0), "tail", part="leg_hl")
    g.joint("leg_hl", pivot=(2.5, -4, 3), parent="body")
    # head: a box on the front of the body, the chubby pale cheeks
    g.box((13, -4, 5), (18, 4, 11), "coat", part="head")
    g.paint((16, -4, 5), (18, 4, 7), "belly", of="head")
    g.joint("head", pivot=(14, 0.5, 8), rotate=(3, 4, -14), parent="body")
    # face, painted flat: white eyes with the dark pupils to the inside, brows lifting to the middle (cheerful)
    g.box((18, -3, 9), (18, -3, 10), "white", part="head")
    g.box((18, -2, 9), (18, -2, 10), "eye", part="head")
    g.set(18, -3, 11, "tail", part="head")
    # muzzle: the dark nose on top, the two orange front teeth below it
    g.box((19, -2, 5), (20, 2, 8), "belly", part="muzzle")
    g.paint((20, -1, 8), (20, 1, 8), "eye", of="muzzle")
    g.box((20, -1, 5), (20, -1, 6), "tooth", part="muzzle")
    g.box((20, 0, 5), (20, 0, 6), "eye", part="muzzle")
    g.set(20, -2, 7, "eye", part="muzzle")
    g.joint("muzzle", pivot=(19, 0.5, 6.5), parent="head")
    # ears: small and rounded
    g.box((14, -4, 12), (15, -4, 12), "coat", part="ear_l")
    g.joint("ear_l", pivot=(14.5, -3.5, 12), rotate=(10, 0, 0), parent="head")
    # the broad flat leathery paddle tail, resting behind
    g.box((-6, -3, 3), (-1, 3, 4), "tail", part="tail")
    g.paint((-6, -1, 4), (-1, -1, 4), "coat", of="tail")
    g.joint("tail", pivot=(0, 0.5, 4), rotate=(0, -4, 8), parent="body")
    g.box((-10, -3, 3), (-7, 3, 4), "tail", part="tail_tip")
    g.joint("tail_tip", pivot=(-6.5, 0.5, 3.5), rotate=(0, 6, 0), parent="tail")
    g.mirror()
    # the other tooth and the grin's other corner
    g.box((20, 1, 5), (20, 1, 6), "tooth", part="muzzle")
    g.set(20, 2, 7, "eye", part="muzzle")
    # the waddle: the front left paw forward, the hind left back
    g.joint("leg_fl", pivot=(11.5, -4, 3), rotate=(0, -20, 0), parent="body")
    g.joint("leg_fr", pivot=(11.5, 5, 3), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -4, 3), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 5, 3), rotate=(0, -10, 0), parent="body")
    g.joint("ear_r", pivot=(14.5, 4.5, 12), rotate=(-12, 6, 0), parent="head")
