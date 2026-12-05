"""000066 · Barn Owl (Tyto alba) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: face, back, speckle, beak, eye, plumage, bar, iris. Size: 13 x 12 x 19 voxels posed.
Personality: mysterious and graceful, silent ghost of the moonlit meadow. Pose: perched alertly on long slender
feathered legs, the golden-buff wings folded neatly, the heart-shaped face turned to the camera and tilted forward.
Expression: large soulful black eyes with a white glint in the crisp white heart-shaped facial disc, a calm brow, the
pale hooked beak, painted flat."""


def build(g):
    # legs: long and slender, pale feathered, dark talons
    g.box((3, -2, 1), (3, -2, 4), "beak", part="leg_l")
    g.joint("leg_l", pivot=(3.5, -1.5, 5), parent="body")
    g.box((2, -3, 0), (4, -1, 0), "beak", part="foot_l")
    g.set(5, -2, 0, "eye", part="foot_l")
    g.joint("foot_l", pivot=(3.5, -1.5, 1), parent="leg_l")
    # body: golden-buff on the back, the pure white chest with fine grey speckles
    g.box((0, -4, 5), (6, 4, 13), "back", part="body")
    g.paint((6, -3, 5), (6, 3, 12), "face", of="body")
    g.paint((5, -4, 5), (6, -4, 10), "face", of="body")
    for x, y, z in ((6, -2, 10), (6, 1, 8), (6, -1, 6), (5, -4, 7)):
        g.set(x, y, z, "speckle", part="body")
    # wings: folded, golden-buff, speckled grey, a barred trailing edge
    g.box((-1, -5, 6), (5, -5, 13), "back", part="wing_l")
    g.paint((-1, -5, 6), (0, -5, 13), "bar", of="wing_l")
    for x, z in ((2, 11), (4, 9), (2, 8)):
        g.set(x, -5, z, "speckle", part="wing_l")
    g.joint("wing_l", pivot=(4, -4.5, 13), parent="body")
    # tail: short, barred
    g.box((-2, -2, 6), (-1, 2, 7), "back", part="tail")
    g.paint((-2, -2, 6), (-2, 2, 7), "bar", of="tail")
    g.joint("tail", pivot=(0, 0.5, 6.5), rotate=(0, -14, 0), parent="body")
    # head: the golden crown and the white heart-shaped facial disc in front, rimmed in buff, a notch at the top
    g.box((2, -4, 13), (8, 4, 18), "back", part="head")
    g.paint((8, -4, 13), (8, 4, 17), "face", of="head")
    g.paint((8, -4, 13), (8, -4, 16), "plumage", of="head")
    g.set(8, 0, 17, "plumage", part="head")
    g.joint("head", pivot=(3, 0.5, 14), rotate=(4, 8, -14), parent="body")
    # face, painted flat: large soulful black eyes with a white glint, a calm grey brow
    g.box((8, -3, 14), (8, -2, 15), "iris", part="head")
    g.set(8, -2, 15, "face", part="head")
    g.set(8, -3, 16, "speckle", part="head")
    # beak: pale ivory, small and hooked
    g.box((9, 0, 13), (9, 0, 14), "beak", part="beak")
    g.joint("beak", pivot=(9, 0.5, 14), parent="head")
    g.mirror()
