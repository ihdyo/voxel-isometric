"""000101 · Saguaro (Carnegiea gigantea) · voxel model, bulky blocky-toy style.
Built from docs/voxel-model.md. Category: flora. Palette keys: green, dark, bloom, gold. Size: 29 x 29 x 54 voxels.
Personality: patient and calm. Pose: the upper trunk leaning a touch to the camera, the white crown turned towards it,
one arm tipped out and the other lifted. No face (flora has none)."""


def build(g):
    # the trunk: one big ribbed block standing on the ground, the main mass (the root section)
    g.box((0, -4, 0), (8, 4, 35), "green", part="body")
    # the upper trunk: a second block on top that can lean, with the crown above it
    g.box((0, -4, 36), (8, 4, 48), "green", part="trunk_1")
    g.joint("trunk_1", pivot=(4, 0.5, 36), rotate=(0, 3, 0), parent="body")
    # ribs: flat dark stripes down the left side (-Y) and the two front edges (+X)
    for part, z0, z1 in (("body", 0, 35), ("trunk_1", 36, 48)):
        for x in (1, 4, 7):
            g.paint((x, -4, z0), (x, -4, z1), "dark", of=part)
        for y in (-4, 4):
            g.paint((8, y, z0), (8, y, z1), "dark", of=part)
    # the crown: a white bloom with a gold heart on top of the trunk, turned to the camera
    g.box((1, -3, 49), (7, 3, 51), "bloom", part="head")
    g.box((3, -1, 52), (5, 1, 53), "gold", part="head")
    g.joint("head", pivot=(4, 0.5, 49), rotate=(0, 2, -14), parent="trunk_1")
    # the left arm: out from the trunk, then up, with a small bloom on its tip (the arms are limbs: drawn behind the trunk)
    g.box((2, -11, 22), (6, -4, 26), "green", part="arm_l")
    g.box((2, -11, 27), (6, -7, 40), "green", part="arm_l")
    g.paint((4, -11, 22), (4, -11, 40), "dark", of="arm_l")
    g.box((3, -10, 41), (5, -8, 42), "bloom", part="arm_l")
    g.set(4, -9, 43, "gold", part="arm_l")
    g.joint("arm_l", pivot=(4, -4.5, 24), rotate=(8, 0, 0), parent="body")
    g.mirror()
    # an uneven pair, as real saguaros grow them: the right arm held a little closer and swung towards the camera
    g.joint("arm_r", pivot=(4, 5.5, 24), rotate=(-3, 0, 6), parent="body")
