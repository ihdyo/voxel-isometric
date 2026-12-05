"""000065 · Snowy Owl (Bubo scandiacus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, bar, beak, iris, eye. Size: 15 x 14 x 24 voxels posed.
Personality: serene and watchful, silent ghost of the Arctic tundra. Pose: a poised upright perch on the densely
feathered snow-boot feet, the wings folded with their dark bars, the big round head swivelled to the camera and tilted
a little. Expression: huge glowing golden eyes with big black pupils to the inside, a calm level brow, the neat black
beak half tucked into the facial feathers, painted flat."""


def build(g):
    # legs: short and thick with feathered snow-boots, the black talons peeking out in front
    g.box((4, -4, 1), (6, -2, 2), "plumage", part="leg_l")
    g.joint("leg_l", pivot=(5, -2.5, 3), parent="body")
    g.box((4, -4, 0), (7, -2, 0), "plumage", part="foot_l")
    g.box((8, -4, 0), (8, -2, 0), "beak", part="foot_l")
    g.joint("foot_l", pivot=(5, -2.5, 1), parent="leg_l")
    # body: a stout white box, a few dark bars across the chest
    g.box((0, -5, 3), (9, 5, 15), "plumage", part="body")
    for z in (6, 9):
        g.paint((9, -3, z), (9, -2, z), "bar", of="body")
        g.paint((9, 2, z + 1), (9, 3, z + 1), "bar", of="body")
    # wings: folded slabs along the flanks with rows of dark crescent bars
    g.box((0, -6, 5), (8, -6, 14), "plumage", part="wing_l")
    for z, x0 in ((6, 1), (8, 3), (10, 1), (12, 3)):
        g.paint((x0, -6, z), (x0 + 1, -6, z), "bar", of="wing_l")
        g.paint((x0 + 4, -6, z), (x0 + 5, -6, z), "bar", of="wing_l")
    g.joint("wing_l", pivot=(7, -5.5, 14), parent="body")
    # tail: short, barred
    g.box((-2, -2, 4), (-1, 2, 6), "plumage", part="tail")
    g.paint((-2, -2, 5), (-2, 2, 5), "bar", of="tail")
    g.joint("tail", pivot=(0, 0.5, 5), rotate=(0, -14, 0), parent="body")
    # head: big and round, no ear tufts
    g.box((1, -5, 15), (10, 5, 22), "plumage", part="head")
    g.joint("head", pivot=(3, 0.5, 16), rotate=(4, -2, -14), parent="body")
    # face, painted flat: huge golden eyes with big black pupils to the inside, a calm level brow
    g.box((10, -4, 18), (10, -2, 19), "iris", part="head")
    g.box((10, -2, 18), (10, -2, 19), "eye", part="head")
    g.box((10, -4, 20), (10, -2, 20), "bar", part="head")
    # beak: small and black, half tucked into the facial feathers
    g.box((11, 0, 16), (11, 0, 17), "beak", part="beak")
    g.joint("beak", pivot=(11, 0.5, 17), parent="head")
    g.mirror()
