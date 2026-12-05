"""000075 · Ruby-throat Hummer (Archilochus colubris) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: back, throat, belly, beak, eye. Size: 17 x 18 x 12 voxels posed.
Personality: dazzling and fearless, a pocket-sized emerald rocket. Pose: hovering with the wings spread and swept back,
the forked tail fanned a little, the head turned to the camera with the needle bill poised forward, the tiny feet
tucked. Expression: bright dark bead eyes with a white glint above the shimmering ruby-red throat, a brave little
brow, painted flat."""


def build(g):
    # feet: tiny, tucked under
    g.box((3, -1, 0), (3, -1, 1), "eye", part="leg_l")
    g.joint("leg_l", pivot=(3.5, -0.5, 2), parent="body")
    # body: emerald-green back, the off-white breast and belly
    g.box((0, -3, 2), (6, 3, 8), "back", part="body")
    g.paint((1, -3, 2), (6, 3, 4), "belly", of="body")
    g.paint((6, -2, 5), (6, 2, 6), "belly", of="body")
    # wings: spread out to the sides and swept back
    g.box((1, -8, 7), (4, -4, 7), "back", part="wing_l")
    g.joint("wing_l", pivot=(3, -3.5, 7.5), rotate=(-14, 0, -20), parent="body")
    # the forked tail
    g.box((-3, -1, 3), (-1, 1, 4), "back", part="tail")
    g.carve((-3, 0, 3), (-3, 0, 4))
    g.joint("tail", pivot=(0, 0.5, 3.5), rotate=(0, 10, 0), parent="body")
    # head: emerald crown, the ruby-red throat (the gorget) on the front and sides
    g.box((5, -3, 7), (9, 3, 11), "back", part="head")
    g.paint((9, -3, 7), (9, 3, 8), "throat", of="head")
    g.paint((6, -3, 7), (9, -3, 8), "throat", of="head")
    g.joint("head", pivot=(6, 0.5, 8), rotate=(3, -4, -14), parent="body")
    # face, painted flat: bright bead eyes with a white glint, a brave little brow
    g.set(9, -2, 9, "eye", part="head")
    g.set(9, -2, 10, "belly", part="head")
    g.set(9, -3, 10, "eye", part="head")
    # beak: the needle-thin straight bill, poised forward
    g.box((10, 0, 9), (13, 0, 9), "beak", part="beak")
    g.joint("beak", pivot=(10, 0.5, 9.5), parent="head")
    g.mirror()
