"""000085 · Japan Giant Salamander (Andrias japonicus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, mottle, fold, belly, eye. Size: 36 x 20 x 6 voxels posed.
Personality: ancient and tranquil, a living fossil of mountain rivers. Pose: crawling smoothly along the riverbed in a
sprawling stride, the stubby legs swept forward and back, the wrinkled skin folds along the flanks, the broad flat
head turned to the camera, the paddle tail curving. Expression: tiny bead eyes set wide on the broad flat head, a
wide friendly smile, painted flat."""


def build(g):
    # body: long, low and flat, dark mottles in a loose grid on top, the wrinkled skin fold along each flank
    g.box((0, -5, 1), (16, 5, 4), "skin", part="body")
    g.paint((1, -4, 1), (15, 4, 1), "belly", of="body")
    for x in range(1, 16, 4):
        g.paint((x, -4, 4), (x + 1, -3, 4), "mottle", of="body")
        g.paint((x + 2, -1, 4), (x + 3, 0, 4), "mottle", of="body")
    g.box((2, -6, 1), (14, -6, 2), "fold", part="body")
    # legs: stubby, out to the sides
    for name, x in (("leg_hl", 3), ("leg_fl", 13)):
        g.box((x, -8, 0), (x + 1, -7, 1), "skin", part=name)
        g.box((x - 1, -9, 0), (x + 2, -9, 0), "fold", part=name)
        g.joint(name, pivot=(x + 1, -5.5, 1.5), parent="body")
    # head: broad and flat, wider than the body
    g.box((17, -6, 1), (23, 6, 4), "skin", part="head")
    g.paint((17, -6, 1), (23, 6, 1), "belly", of="head")
    g.paint((18, -3, 4), (19, -2, 4), "mottle", of="head")
    g.joint("head", pivot=(17, 0.5, 2.5), rotate=(3, 4, -14), parent="body")
    # face, painted flat: tiny bead eyes set wide on top, a wide friendly smile across the front
    g.set(22, -5, 4, "eye", part="head")
    g.box((23, -3, 2), (23, 3, 2), "eye", part="head")
    g.set(23, -4, 3, "eye", part="head")
    # the paddle tail, flattened upright, a fin along its top, curving
    g.box((-7, -2, 1), (-1, 2, 4), "skin", part="tail")
    g.box((-7, 0, 5), (-1, 0, 5), "fold", part="tail")
    g.joint("tail", pivot=(0, 0.5, 2.5), rotate=(0, 0, 16), parent="body")
    g.box((-11, -1, 1), (-8, 1, 4), "skin", part="tail_tip")
    g.box((-11, 0, 5), (-8, 0, 5), "fold", part="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 2.5), rotate=(0, 0, 22), parent="tail")
    g.mirror()
    g.set(23, 4, 3, "eye", part="head")
    # the sprawling stride: the legs swept forward and back, the right side the other way
    g.joint("leg_fl", pivot=(14, -5.5, 1.5), rotate=(0, 0, 26), parent="body")
    g.joint("leg_hl", pivot=(4, -5.5, 1.5), rotate=(0, 0, -24), parent="body")
    g.joint("leg_fr", pivot=(14, 6.5, 1.5), rotate=(0, 0, -14), parent="body")
    g.joint("leg_hr", pivot=(4, 6.5, 1.5), rotate=(0, 0, 14), parent="body")
