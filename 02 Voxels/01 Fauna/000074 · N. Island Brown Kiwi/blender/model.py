"""000074 · N. Island Brown Kiwi (Apteryx mantelli) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, shade, beak, leg, eye. Size: 20 x 9 x 13 voxels posed.
Personality: curious and endearing, whisker-twitching midnight forager. Pose: a low bustling waddle on short stout
legs, the left foot stepping forward, the pear-shaped tailless body pitched forward, the small head turned to the
camera and the extremely long ivory bill probing downward. Expression: tiny bright black button eyes with a pale glint
and the cat-like bristles at the base of the bill, painted flat."""


def build(g):
    # legs: short and stout, four-toed feet
    for side, y in (("l", -2), ("r", 2)):
        g.box((4, y, 1), (5, y, 4), "leg", part=f"leg_{side}")
        g.joint(f"leg_{side}", pivot=(5, y + 0.5, 5), parent="body")
        g.box((3, y, 0), (7, y, 0), "leg", part=f"foot_{side}")
        g.joint(f"foot_{side}", pivot=(5, y + 0.5, 1), parent=f"leg_{side}")
    # body: pear-shaped, round at the back, streaked chestnut, the darker feather tips over the rump
    g.box((0, -4, 4), (9, 4, 12), "plumage", part="body")
    g.paint((0, -4, 9), (2, 4, 12), "shade", of="body")
    for x, z in ((4, 10), (6, 8), (3, 7), (7, 11)):
        g.set(x, -4, z, "shade", part="body")
    # head: small, on the front of the body
    g.box((9, -3, 7), (12, 3, 11), "plumage", part="head")
    g.joint("head", pivot=(10, 0.5, 9), rotate=(3, 8, -14), parent="body")
    # face, painted flat: tiny button eyes with a pale glint, the dark bristles at the base of the bill
    g.set(12, -2, 10, "eye", part="head")
    g.set(12, -2, 11, "beak", part="head")
    g.box((12, -3, 8), (12, -2, 8), "eye", part="head")
    # beak: extremely long, slender and ivory, probing down
    g.box((13, 0, 8), (19, 0, 9), "beak", part="beak")
    g.joint("beak", pivot=(13, 0.5, 8.5), rotate=(0, 14, 0), parent="head")
    g.mirror()
    # the waddle: the left foot stepping forward
    g.joint("leg_l", pivot=(5, -1.5, 5), rotate=(0, -16, 0), parent="body")
    g.joint("leg_r", pivot=(5, 2.5, 5), rotate=(0, 10, 0), parent="body")
