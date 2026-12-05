"""000064 · Bald Eagle (Haliaeetus leucocephalus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, head, beak, iris, eye. Size: 22 x 13 x 26 voxels posed.
Personality: commanding and keen-eyed, sovereign of the open sky. Pose: a proud perch, the chest puffed, the dark
wings folded crisply with the left one lifted a little, the white head turned sharply to the camera with the heavy
hooked beak, the white wedge tail angled down, the yellow feet gripping with black talons. Expression: fierce
pale-yellow eyes with the pupils to the inside under dark brows slanting down to the middle, a stern line along the
beak, painted flat."""


def build(g):
    # legs: short yellow legs with feathered thighs, big feet gripping, black talon tips
    g.box((4, -3, 2), (5, -2, 5), "beak", part="leg_l")
    g.paint((4, -3, 4), (5, -2, 5), "plumage", of="leg_l")
    g.joint("leg_l", pivot=(4.5, -2, 6), parent="body")
    g.box((3, -4, 0), (6, -1, 1), "beak", part="foot_l")
    g.box((7, -4, 0), (7, -1, 0), "eye", part="foot_l")
    g.joint("foot_l", pivot=(4.5, -2, 2), parent="leg_l")
    # body: a dark upright box, the chest puffed forward, the white collar at the top
    g.box((0, -4, 6), (9, 4, 19), "plumage", part="body")
    g.box((9, -3, 9), (10, 3, 16), "plumage", part="body")
    g.paint((0, -4, 18), (9, 4, 19), "head", of="body")
    # wings: folded slabs along the flanks, the tips crossing behind
    g.box((-2, -5, 8), (8, -5, 17), "plumage", part="wing_l")
    g.joint("wing_l", pivot=(7, -4.5, 17), parent="body")
    # the white wedge tail, angled down
    g.box((-5, -2, 6), (-1, 2, 8), "head", part="tail")
    g.joint("tail", pivot=(0, 0.5, 7), rotate=(0, -24, 0), parent="body")
    # head: the big snow-white head
    g.box((5, -4, 19), (11, 4, 25), "head", part="head")
    g.joint("head", pivot=(6, 0.5, 20), rotate=(3, 4, -14), parent="body")
    # face, painted flat: fierce pale-yellow eyes with the black pupils to the inside, dark brows slanting down to
    # the middle
    g.box((11, -3, 21), (11, -3, 22), "iris", part="head")
    g.box((11, -2, 21), (11, -2, 22), "eye", part="head")
    g.set(11, -4, 24, "plumage", part="head")
    g.box((11, -3, 23), (11, -2, 23), "plumage", part="head")
    # beak: heavy, golden-yellow, the hook bending down at the tip, a stern line along its side
    g.box((12, -2, 19), (14, 2, 22), "beak", part="beak")
    g.box((15, -1, 18), (15, 1, 21), "beak", part="beak")
    g.box((12, -2, 20), (14, -2, 20), "eye", part="beak")
    g.joint("beak", pivot=(12, 0.5, 21), rotate=(0, 6, 0), parent="head")
    g.mirror()
    g.box((12, 2, 20), (14, 2, 20), "eye", part="beak")
    # the left wing lifted a little off the flank
    g.joint("wing_l", pivot=(7, -4.5, 17), rotate=(-12, 0, 0), parent="body")
