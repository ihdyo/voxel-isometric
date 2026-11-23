"""000057 · Platypus (Ornithorhynchus anatinus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, belly, bill, tail, white, eye. Size: 23 x 14 x 7 voxels posed.
Personality: quirky and inquisitive, nocturnal river detective. Pose: a sleek paddling glide, the webbed front feet
spread and rowing (the left one forward), the hind feet trailing, the head turned to the camera with the wide duck
bill tilted up, the broad paddle tail trailing and lifted a little. Expression: beady bright eyes with a white glint
just behind the bill, a wide smile along the bill's edge, painted flat."""


def build(g):
    # body: sleek and low, dark-brown, the golden-buff belly
    g.box((0, -3, 1), (8, 3, 5), "coat", part="body")
    g.paint((1, -3, 1), (7, 3, 1), "belly", of="body")
    g.paint((1, -3, 2), (7, -3, 2), "belly", of="body")
    # webbed feet out to the sides: the front pair (rowing) and the hind pair (trailing)
    g.box((6, -6, 0), (8, -4, 1), "bill", part="flipper_l")
    g.joint("flipper_l", pivot=(7, -3.5, 1.5), rotate=(0, 0, 14), parent="body")
    g.box((0, -6, 0), (2, -4, 1), "bill", part="flipper_hl")
    g.joint("flipper_hl", pivot=(1, -3.5, 1.5), rotate=(0, 0, -16), parent="body")
    # head: a small dark box on the front of the body
    g.box((8, -3, 1), (11, 3, 6), "coat", part="head")
    g.paint((9, -3, 1), (11, 3, 2), "belly", of="head")
    g.joint("head", pivot=(9, 0.5, 3.5), rotate=(3, -4, -14), parent="body")
    # eyes painted flat on the front corners, just behind the bill: dark with a white glint
    g.set(11, -3, 5, "eye", part="head")
    g.set(11, -3, 6, "white", part="head")
    # beak: the wide flat duck bill, the nostrils on top, a wide smile along its edge
    g.box((12, -3, 2), (15, 3, 3), "bill", part="beak")
    g.box((12, -3, 2), (15, -3, 2), "eye", part="beak")
    g.set(14, -1, 3, "eye", part="beak")
    g.joint("beak", pivot=(12, 0.5, 2.5), rotate=(0, -12, 0), parent="head")
    # the broad flat paddle tail
    g.box((-4, -3, 2), (-1, 3, 3), "tail", part="tail")
    g.joint("tail", pivot=(0, 0.5, 2.5), rotate=(0, 8, 0), parent="body")
    g.box((-6, -2, 2), (-5, 2, 3), "tail", part="tail_tip")
    g.joint("tail_tip", pivot=(-4.5, 0.5, 2.5), rotate=(0, 6, 0), parent="tail")
    g.mirror()
    g.box((12, 3, 2), (15, 3, 2), "eye", part="beak")
    g.set(14, 1, 3, "eye", part="beak")
    # rowing: the left front foot reaching forward, the right one back
    g.joint("flipper_l", pivot=(7, -3.5, 1.5), rotate=(0, 0, 22), parent="body")
    g.joint("flipper_r", pivot=(7, 4.5, 1.5), rotate=(0, 0, 8), parent="body")
