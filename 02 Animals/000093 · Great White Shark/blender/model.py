"""000093 · Great White Shark (Carcharodon carcharias) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: back, belly, gill, tooth, eye. Size: 53 x 28 x 20 voxels posed.
Personality: swift and focused, the ocean's iconic apex shark. Pose: cruising forward, the tall triangular dorsal fin
up, the long pectoral fins swept back, the conical snout turned to the camera with the jaws slightly open to show the
triangular teeth, the crescent tail behind. Expression: pitch-black eyes above the jagged toothy smile, the gill slits
behind, painted flat."""


def build(g):
    # body: slate-grey back, the white belly up the lower flanks (countershading), the gill slits, the tall dorsal fin
    g.box((0, -6, 1), (20, 6, 10), "back", part="body")
    g.paint((0, -6, 1), (20, 6, 3), "belly", of="body")
    for x in (14, 16, 18, 20):
        g.paint((x, -6, 4), (x, -6, 7), "gill", of="body")
    g.box((8, -1, 11), (12, 0, 12), "back", part="body")
    g.box((8, -1, 13), (11, 0, 15), "back", part="body")
    g.box((8, -1, 16), (9, 0, 18), "back", part="body")
    # pectoral fins: long, swept back
    g.box((14, -13, 2), (19, -7, 2), "back", part="flipper_l")
    g.joint("flipper_l", pivot=(17, -6.5, 2.5), rotate=(10, 0, -22), parent="body")
    # head: the conical front, white below, the upper teeth along its lower edge
    g.box((21, -5, 2), (28, 5, 9), "back", part="head")
    g.paint((21, -5, 2), (28, 5, 3), "belly", of="head")
    for x in (22, 24, 26, 28):
        g.set(x, -5, 2, "tooth", part="head")
    g.joint("head", pivot=(21, 0.5, 5), rotate=(3, -2, -14), parent="body")
    # face, painted flat: pitch-black eyes on the sides
    g.set(26, -5, 7, "eye", part="head")
    # snout: the pointed cone
    g.box((29, -3, 3), (32, 3, 7), "back", part="snout")
    g.paint((29, -3, 3), (32, 3, 3), "belly", of="snout")
    g.joint("snout", pivot=(29, 0.5, 5), parent="head")
    # jaw: slightly open, its teeth between the upper ones (a jagged smile)
    g.box((22, -4, 0), (29, 4, 1), "belly", part="jaw")
    for x in (23, 25, 27, 29):
        g.set(x, -4, 1, "tooth", part="jaw")
    g.joint("jaw", pivot=(22, 0.5, 1.5), rotate=(0, 6, 0), parent="head")
    # tail: the tail stock narrowing to the tall crescent tail
    g.box((-9, -4, 2), (-1, 4, 8), "back", part="tail")
    g.paint((-9, -4, 2), (-1, 4, 3), "belly", of="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 5), rotate=(0, 0, 8), parent="body")
    g.box((-15, -2, 3), (-10, 2, 7), "back", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 5), rotate=(0, 0, 8), parent="tail")
    g.box((-18, -1, 0), (-16, 1, 12), "back", part="flukes")
    g.box((-20, -1, 10), (-19, 1, 13), "back", part="flukes")
    g.box((-19, -1, 0), (-19, 1, 2), "back", part="flukes")
    g.joint("flukes", pivot=(-15.5, 0.5, 5), parent="tail_tip")
    g.mirror()
