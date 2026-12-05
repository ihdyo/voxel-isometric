"""000081 · Saltwater Crocodile (Crocodylus porosus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: scales, ridge, belly, tooth, iris, eye. Size: 54 x 19 x 12 voxels posed.
Personality: patient and sovereign, ruler of tidal estuaries. Pose: prowling low on short muscular legs, the front left
foot forward, the head turned to the camera with the jaws slightly parted to show the interlocking teeth, the long
flattened tail sweeping to one side. Expression: amber eyes with slit pupils peering from the high-set eye bumps above
the toothy crocodile grin, painted flat."""


def build(g):
    # body: long and low, two double rows of armoured scutes along the back, the pale belly
    g.box((0, -6, 3), (18, 6, 8), "scales", part="body")
    g.paint((1, -5, 3), (17, 5, 3), "belly", of="body")
    for x in range(1, 18, 2):
        g.set(x, -4, 9, "ridge", part="body")
        g.set(x, -2, 9, "ridge", part="body")
    # legs: short and muscular, out at the flanks, webbed toes
    for name, x in (("leg_hl", 2), ("leg_fl", 14)):
        g.box((x, -8, 0), (x + 2, -6, 3), "scales", part=name)
        g.box((x - 1, -9, 0), (x + 3, -7, 0), "scales", part=name)
        g.joint(name, pivot=(x + 1.5, -6, 3.5), parent="body")
    # head: low, the eye bumps high on top
    g.box((19, -5, 3), (24, 5, 8), "scales", part="head")
    g.box((22, -4, 9), (23, -2, 10), "scales", part="head")
    g.joint("head", pivot=(19, 0.5, 5.5), rotate=(2, -2, -14), parent="body")
    # face, painted flat: amber eyes with dark slit pupils on the front of the eye bumps
    g.box((23, -4, 9), (23, -3, 10), "iris", part="head")
    g.box((23, -3, 9), (23, -3, 10), "eye", part="head")
    # snout: the long broad upper jaw, the nostril bump at the tip, the upper teeth along its edge
    g.box((25, -3, 5), (33, 3, 7), "scales", part="snout")
    g.box((32, -1, 8), (33, 1, 8), "scales", part="snout")
    g.set(33, -1, 8, "eye", part="snout")
    for x in (26, 28, 30, 32):
        g.set(x, -3, 5, "tooth", part="snout")
    g.joint("snout", pivot=(25, 0.5, 6), parent="head")
    # jaw: the pale lower jaw slightly parted, its teeth between the upper ones
    g.box((25, -3, 3), (33, 3, 4), "belly", part="jaw")
    for x in (27, 29, 31, 33):
        g.set(x, -3, 4, "tooth", part="jaw")
    g.joint("jaw", pivot=(25, 0.5, 4.5), rotate=(0, 6, 0), parent="head")
    # the long laterally flattened tail: the scutes merging into one crest, sweeping to the side
    g.box((-10, -3, 3), (-1, 3, 7), "scales", part="tail")
    for x in range(-9, 0, 2):
        g.set(x, -2, 8, "ridge", part="tail")
    g.joint("tail", pivot=(0, 0.5, 5), rotate=(0, -2, 14), parent="body")
    g.box((-20, -2, 3), (-11, 2, 6), "scales", part="tail_tip")
    for x in range(-19, -10, 2):
        g.set(x, 0, 7, "ridge", part="tail_tip")
    g.joint("tail_tip", pivot=(-10.5, 0.5, 4.5), rotate=(0, -2, 18), parent="tail")
    g.mirror()
    g.set(33, 1, 8, "eye", part="snout")
    # the prowl: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(15.5, -6, 3.5), rotate=(0, -16, 0), parent="body")
    g.joint("leg_fr", pivot=(15.5, 7, 3.5), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3.5, -6, 3.5), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hr", pivot=(3.5, 7, 3.5), rotate=(0, -12, 0), parent="body")
