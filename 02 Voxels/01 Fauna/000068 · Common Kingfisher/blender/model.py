"""000068 · Common Kingfisher (Alcedo atthis) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: back, belly, throat, beak, foot, eye. Size: 18 x 9 x 14 voxels posed.
Personality: focused and vibrant, a living sapphire darting over the stream. Pose: perched intently on its tiny coral
feet, the body compact, the turquoise wings folded, the head turned to the camera with the long dagger beak aimed a
little down. Expression: sharp dark eyes with a white glint under a focused brow slanting down to the middle, the
orange cheek patch and the white throat, painted flat."""


def build(g):
    # legs: tiny coral-red legs and feet
    g.box((3, -1, 1), (3, -1, 1), "foot", part="leg_l")
    g.joint("leg_l", pivot=(3.5, -0.5, 2), parent="body")
    g.box((2, -2, 0), (4, -1, 0), "foot", part="foot_l")
    g.joint("foot_l", pivot=(3.5, -0.5, 1), parent="leg_l")
    # body: compact, the electric turquoise back, the rufous-orange chest and belly
    g.box((0, -3, 2), (6, 3, 9), "back", part="body")
    g.paint((5, -3, 2), (6, 3, 7), "belly", of="body")
    g.paint((1, -3, 2), (6, -3, 4), "belly", of="body")
    g.paint((1, -2, 2), (5, 2, 2), "belly", of="body")
    # wings: folded turquoise slabs
    g.box((0, -4, 4), (5, -4, 8), "back", part="wing_l")
    g.joint("wing_l", pivot=(5, -3.5, 8), parent="body")
    # tail: short and blue
    g.box((-3, -1, 3), (-1, 1, 4), "back", part="tail")
    g.joint("tail", pivot=(0, 0.5, 3.5), rotate=(0, -10, 0), parent="body")
    # head: turquoise crown, the orange cheek patch, the white throat and neck spot
    g.box((4, -3, 9), (9, 3, 13), "back", part="head")
    g.paint((6, -3, 10), (8, -3, 11), "belly", of="head")
    g.paint((9, -2, 9), (9, 2, 10), "throat", of="head")
    g.set(5, -3, 10, "throat", part="head")
    g.joint("head", pivot=(5, 0.5, 10), rotate=(3, 4, -14), parent="body")
    # face, painted flat: sharp dark eyes with a white glint, a focused brow slanting down to the middle
    g.set(9, -2, 12, "eye", part="head")
    g.set(9, -2, 11, "throat", part="head")
    g.set(9, -3, 13, "beak", part="head")
    # beak: the long straight dagger, aimed a little down
    g.box((10, -1, 10), (13, 0, 11), "beak", part="beak")
    g.joint("beak", pivot=(10, 0.5, 10.5), rotate=(0, 10, 0), parent="head")
    g.mirror()
