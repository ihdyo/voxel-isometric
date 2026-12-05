"""000087 · Humpback Whale (Megaptera novaeangliae) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, belly, flipper, tubercle, eye. Size: 51 x 37 x 13 voxels posed.
Personality: acrobatic and soulful, an ocean singer and leaper. Pose: banking gracefully, the extraordinarily long white
flippers spread like wings (the left one raised, the right one lowered), the arched back with its stubby humped fin,
the head turned to the camera, the notched flukes curving up. Expression: a gentle dark eye with a pale glint behind
the knobbly rostrum, the white pleated throat, painted flat."""


def build(g):
    # body: black, the arched back with the stubby humped dorsal fin, the white belly
    g.box((0, -6, 0), (20, 6, 9), "skin", part="body")
    g.paint((0, -6, 0), (20, 6, 2), "belly", of="body")
    g.box((4, -1, 10), (7, 1, 11), "skin", part="body")
    # the extraordinarily long white flippers, knobbly along the leading edge
    g.box((16, -18, 2), (20, -7, 3), "flipper", part="flipper_l")
    for y in (-17, -14, -11):
        g.set(20, y, 3, "tubercle", part="flipper_l")
    g.joint("flipper_l", pivot=(18, -6.5, 2.5), parent="body")
    # head: black on top, the white pleated throat, knobbly tubercles along the rostrum
    g.box((21, -5, 0), (31, 5, 8), "skin", part="head")
    g.paint((21, -5, 0), (31, 5, 2), "belly", of="head")
    for x in (23, 25, 27, 29):
        g.set(x, -5, 1, "skin", part="head")
    for x, y in ((24, -2), (27, 0), (30, -2), (26, -4), (29, -4)):
        g.set(x, y, 9, "tubercle", part="head")
    g.joint("head", pivot=(21, 0.5, 4), rotate=(3, -2, -14), parent="body")
    # eye painted flat on the side, a pale glint
    g.set(27, -5, 5, "eye", part="head")
    g.set(27, -5, 6, "tubercle", part="head")
    g.box((28, -5, 3), (31, -5, 3), "eye", part="head")
    # tail: the tail stock rising to the broad notched flukes, white underneath
    g.box((-9, -4, 1), (-1, 4, 7), "skin", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4), rotate=(0, 10, 0), parent="body")
    g.box((-16, -2, 2), (-10, 2, 5), "skin", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 3.5), rotate=(0, 12, 0), parent="tail")
    g.box((-19, -9, 3), (-17, 9, 4), "skin", part="flukes")
    g.paint((-19, -9, 3), (-17, 9, 3), "belly", of="flukes")
    g.carve((-19, 0, 3), (-19, 0, 4))
    g.joint("flukes", pivot=(-16.5, 0.5, 3.5), rotate=(0, 12, 0), parent="tail_tip")
    g.mirror()
    # banking: the left flipper raised, the right one lowered
    g.joint("flipper_l", pivot=(18, -6.5, 2.5), rotate=(-24, 0, -10), parent="body")
    g.joint("flipper_r", pivot=(18, 7.5, 2.5), rotate=(-14, 0, 10), parent="body")
