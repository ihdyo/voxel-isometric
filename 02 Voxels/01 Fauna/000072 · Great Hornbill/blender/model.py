"""000072 · Great Hornbill (Buceros bicornis) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, neck, casque, trim, eye. Size: 27 x 10 x 22 voxels posed.
Personality: majestic and resonant, trumpet-voiced guardian of the rainforest canopy. Pose: perched upright and proud
on its sturdy grey-black feet (like the toucan), the black wings folded with their golden bars, the golden neck, the
head turned to the camera, the huge curved yellow bill and its casque held high, the long pale tail with its black
band hanging down. Expression: a striking ruby-red eye in the black face, a proud golden brow, painted flat."""


def build(g):
    # legs: short and sturdy, grey-black, gripping
    g.box((4, -2, 1), (4, -2, 4), "plumage", part="leg_l")
    g.joint("leg_l", pivot=(4.5, -1.5, 5), parent="body")
    g.box((3, -3, 0), (6, -1, 0), "plumage", part="foot_l")
    g.joint("foot_l", pivot=(4.5, -1.5, 1), parent="leg_l")
    # body: an upright glossy black box, the golden neck at its top front
    g.box((0, -3, 5), (7, 3, 14), "plumage", part="body")
    g.paint((5, -3, 11), (7, 3, 14), "neck", of="body")
    # wings: folded slabs along the flanks, a golden bar across each
    g.box((0, -4, 6), (6, -4, 13), "plumage", part="wing_l")
    g.paint((0, -4, 9), (6, -4, 10), "neck", of="wing_l")
    g.joint("wing_l", pivot=(5, -3.5, 13), parent="body")
    # the long pale tail with its bold black band, hanging down at the back
    g.box((-9, -2, 5), (-1, 2, 6), "neck", part="tail")
    g.paint((-6, -2, 5), (-5, 2, 6), "trim", of="tail")
    g.joint("tail", pivot=(0, 0.5, 5.5), rotate=(0, -34, 0), parent="body")
    # head: black, the golden crown and nape, the black face in front
    g.box((3, -3, 15), (9, 3, 20), "plumage", part="head")
    g.paint((3, -3, 19), (7, 3, 20), "neck", of="head")
    g.paint((3, -3, 15), (5, 3, 18), "neck", of="head")
    g.joint("head", pivot=(4, 0.5, 15.5), rotate=(3, -4, -14), parent="body")
    # face, painted flat: the ruby-red eye in the black face, a proud golden brow
    g.set(9, -2, 17, "eye", part="head")
    g.box((9, -3, 18), (9, -2, 18), "neck", part="head")
    # beak: the huge curved yellow bill, the casque on top with its black front edge, a pale lower edge
    g.box((10, -2, 15), (16, 2, 17), "casque", part="beak")
    g.box((17, -1, 14), (18, 1, 16), "casque", part="beak")
    g.box((10, -2, 18), (15, 2, 19), "casque", part="beak")
    g.paint((15, -2, 18), (15, 2, 19), "trim", of="beak")
    g.paint((10, -2, 15), (17, -2, 15), "neck", of="beak")
    g.joint("beak", pivot=(10, 0.5, 17), rotate=(0, 6, 0), parent="head")
    g.mirror()
    # the left wing lifted a little
    g.joint("wing_l", pivot=(5, -3.5, 13), rotate=(-12, 0, 0), parent="body")
