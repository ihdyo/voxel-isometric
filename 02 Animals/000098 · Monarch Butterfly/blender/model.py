"""000098 · Monarch Butterfly (Danaus plexippus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: wing, vein, spot, body, eye. Size: 15 x 17 x 8 voxels posed.
Personality: buoyant and tireless, a long-distance sky traveler. Pose: gliding with the broad patterned wings spread
open in a gentle V, the clubbed antennae swept forward, the head turned to the camera, the tiny legs tucked.
Expression: large dark compound eyes with a white glint, painted flat."""


def build(g):
    # legs: tiny, tucked under
    g.box((5, -1, 0), (5, -1, 1), "body", part="leg_l")
    g.joint("leg_l", pivot=(5.5, -0.5, 2), parent="body")
    # body: slim, black with white spots
    g.box((0, -1, 2), (7, 1, 3), "body", part="body")
    for x in (1, 4, 6):
        g.set(x, -1, 3, "spot", part="body")
    # wings: the forewing and the hindwing, orange with bold black veins, black borders dotted with white spots
    g.box((3, -8, 3), (9, -2, 3), "wing", part="wing_l")
    g.box((-1, -7, 3), (4, -2, 3), "wing", part="wing_l")
    g.paint((3, -8, 3), (9, -8, 3), "vein", of="wing_l")
    g.paint((9, -8, 3), (9, -2, 3), "vein", of="wing_l")
    g.paint((-1, -7, 3), (4, -7, 3), "vein", of="wing_l")
    g.paint((-1, -7, 3), (-1, -2, 3), "vein", of="wing_l")
    for x, y in ((4, -8), (6, -8), (8, -8), (9, -6), (9, -4), (0, -7), (2, -7), (-1, -5)):
        g.set(x, y, 3, "spot", part="wing_l")
    g.paint((6, -7, 3), (6, -3, 3), "vein", of="wing_l")
    g.paint((4, -5, 3), (8, -5, 3), "vein", of="wing_l")
    g.paint((1, -6, 3), (1, -3, 3), "vein", of="wing_l")
    g.joint("wing_l", pivot=(4, -1.5, 3.5), rotate=(-14, 0, 0), parent="body")
    # head: small and black
    g.box((8, -1, 2), (9, 1, 4), "body", part="head")
    g.joint("head", pivot=(8, 0.5, 3), rotate=(3, 0, -14), parent="body")
    # face, painted flat: large dark compound eyes with a white glint
    g.set(9, -1, 3, "eye", part="head")
    g.set(9, -1, 4, "spot", part="head")
    # the slender clubbed antennae, swept forward
    g.box((9, -1, 4), (9, -1, 5), "body", part="horn_l")
    g.box((10, -1, 5), (12, -1, 5), "body", part="horn_l")
    g.box((13, -1, 5), (13, -1, 6), "body", part="horn_l")
    g.joint("horn_l", pivot=(9.5, -0.5, 4.5), rotate=(10, -10, 0), parent="head")
    g.mirror()
