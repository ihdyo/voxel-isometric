"""000076 · Greater Paradise Bird (Paradisaea apoda) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, crown, throat, plume, beak, eye. Size: 22 x 13 x 16 voxels posed.
Personality: flamboyant and theatrical, a proud canopy dancer. Pose: perched upright in courtship display, the wings
raised, the cascading golden flank plumes fanned up and out behind, the two long tail wires trailing, the head turned
to the camera. Expression: bright dark eyes under the golden crown with a proud brow, the emerald throat, the pale blue
bill, painted flat."""


def build(g):
    # legs: short and dark, gripping
    g.box((4, -1, 1), (4, -1, 2), "eye", part="leg_l")
    g.joint("leg_l", pivot=(4.5, -0.5, 3), parent="body")
    g.box((3, -2, 0), (5, -1, 0), "eye", part="foot_l")
    g.joint("foot_l", pivot=(4.5, -0.5, 1), parent="leg_l")
    # body: compact, chestnut
    g.box((0, -3, 3), (7, 3, 10), "plumage", part="body")
    g.paint((6, -3, 7), (7, 3, 10), "throat", of="body")
    # wings: raised off the flanks
    g.box((1, -4, 5), (6, -4, 10), "plumage", part="wing_l")
    g.joint("wing_l", pivot=(5, -3.5, 10), rotate=(-26, 0, 0), parent="body")
    # the cascading golden flank plumes, fanned up and out behind
    g.box((-6, -5, 5), (-1, 5, 11), "plume", part="tail")
    g.carve((-6, -5, 10), (-1, -4, 11))
    g.carve((-6, 4, 10), (-1, 5, 11))
    g.carve((-6, -5, 5), (-4, 5, 6))
    g.paint((-6, -3, 7), (-6, 3, 11), "crown", of="tail")
    for y in (-4, -1, 2):
        g.paint((-5, y, 7), (-5, y, 11), "crown", of="tail")
    g.joint("tail", pivot=(0, 0.5, 7), rotate=(0, 24, 0), parent="body")
    # the two long tail wires trailing behind the plumes
    g.box((-11, -1, 7), (-6, -1, 7), "eye", part="tail_tip")
    g.joint("tail_tip", pivot=(-6.5, 0.5, 7.5), rotate=(0, -20, 0), parent="tail")
    # head: chestnut, the golden crown on top and over the brow, the emerald throat below
    g.box((5, -3, 10), (9, 3, 14), "plumage", part="head")
    g.paint((5, -3, 14), (9, 3, 14), "crown", of="head")
    g.paint((9, -3, 13), (9, 3, 13), "crown", of="head")
    g.paint((8, -3, 10), (9, 3, 11), "throat", of="head")
    g.joint("head", pivot=(6, 0.5, 11), rotate=(4, -4, -14), parent="body")
    # face, painted flat: bright dark eyes with a golden glint, a proud brow
    g.set(9, -2, 12, "eye", part="head")
    g.set(9, -3, 13, "eye", part="head")
    # beak: pale blue
    g.box((10, -1, 11), (11, 1, 12), "beak", part="beak")
    g.joint("beak", pivot=(10, 0.5, 11.5), parent="head")
    g.mirror()
