"""000099 · Atlas Moth (Attacus atlas) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: wing, band, window, tip, body, antenna. Size: 15 x 17 x 6 voxels posed.
Personality: velvety and nocturnal, a gentle giant of tropical nights. Pose: resting with the immense patterned wings
spread nearly flat, the hooked snake-head tips at their corners, the wide feathery antennae angled forward, the head
turned to the camera. Expression: dark compound eyes framed by the wide golden-cream feathery antennae, painted flat."""


def build(g):
    # legs: tiny, tucked under
    g.box((4, -1, 0), (4, -1, 1), "body", part="leg_l")
    g.joint("leg_l", pivot=(4.5, -0.5, 2), parent="body")
    # body: plump and velvety
    g.box((0, -1, 2), (6, 1, 4), "body", part="body")
    g.paint((1, -1, 4), (5, 1, 4), "wing", of="body")
    # wings: the immense rust forewing and hindwing, the wavy cream-and-pink crossband, the translucent triangular
    # windows, the yellow hooked snake-head tip on the forewing
    g.box((2, -8, 3), (9, -2, 3), "wing", part="wing_l")
    g.box((-2, -7, 3), (3, -2, 3), "wing", part="wing_l")
    for x in range(-2, 10):
        g.set(x, -6 if x % 2 else -5, 3, "band", part="wing_l")
    g.box((5, -4, 3), (6, -3, 3), "window", part="wing_l")
    g.set(5, -5, 3, "window", part="wing_l")
    g.box((0, -4, 3), (1, -3, 3), "window", part="wing_l")
    g.box((8, -8, 3), (9, -7, 3), "tip", part="wing_l")
    g.set(10, -8, 3, "tip", part="wing_l")
    g.set(9, -7, 3, "body", part="wing_l")
    g.joint("wing_l", pivot=(4, -1.5, 3.5), rotate=(-6, 0, 0), parent="body")
    # head: small, between the antennae
    g.box((7, -1, 2), (8, 1, 4), "body", part="head")
    g.joint("head", pivot=(7, 0.5, 3), rotate=(3, 0, -14), parent="body")
    # face, painted flat: dark compound eyes (the plump body's deep brown) on the front corners
    g.set(8, -1, 3, "body", part="head")
    g.set(8, 0, 3, "tip", part="head")
    # the wide feathery comb-like antennae, angled forward
    g.box((9, -3, 4), (11, -1, 4), "antenna", part="horn_l")
    g.set(9, -1, 5, "antenna", part="horn_l")
    g.joint("horn_l", pivot=(8.5, -0.5, 4), rotate=(8, -8, 0), parent="head")
    g.mirror()
