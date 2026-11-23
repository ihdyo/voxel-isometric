"""000086 · Blue Whale (Balaenoptera musculus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, mottle, pleat, belly, eye. Size: 56 x 22 x 12 voxels posed.
Personality: majestic and serene, a gentle titan of the open ocean. Pose: gliding forward, the long body arching gently
up through the tail to the wide flukes, the broad flat U-shaped head turned to the camera, a flipper out. Expression:
a calm dark eye with a pale glint above the long sweeping jawline, the pale throat pleats below, painted flat."""


def build(g):
    # body: long and streamlined, slate-blue dappled with pale mottles in neat rows, the pale belly, the tiny dorsal
    # fin far back
    g.box((0, -6, 0), (22, 6, 9), "skin", part="body")
    g.paint((0, -6, 0), (22, 6, 1), "belly", of="body")
    for x in range(1, 22, 4):
        g.set(x, -6, 6, "mottle", part="body")
        g.set(x + 2, -6, 4, "mottle", part="body")
        g.set(x + 1, -3, 9, "mottle", part="body")
    g.box((2, 0, 10), (4, 0, 10), "skin", part="body")
    g.set(2, 0, 11, "skin", part="body")
    # flippers: small, out from the lower flanks
    g.box((19, -10, 2), (22, -7, 2), "skin", part="flipper_l")
    g.joint("flipper_l", pivot=(20.5, -6.5, 2.5), rotate=(14, 0, -14), parent="body")
    # head: broad, flat and long, the throat pleats running along the pale underside, the twin blowholes on top
    g.box((23, -6, 0), (34, 6, 8), "skin", part="head")
    g.paint((23, -6, 0), (34, 6, 2), "belly", of="head")
    g.paint((24, -6, 1), (34, -6, 1), "pleat", of="head")
    g.paint((24, -5, 0), (34, -5, 0), "pleat", of="head")
    g.paint((24, -2, 0), (34, -2, 0), "pleat", of="head")
    g.set(26, -1, 8, "eye", part="head")
    g.joint("head", pivot=(23, 0.5, 4), rotate=(3, -2, -14), parent="body")
    # eye painted flat on the side above the jawline, a pale glint; the long sweeping mouth line
    g.set(30, -6, 5, "eye", part="head")
    g.set(30, -6, 6, "belly", part="head")
    g.box((26, -6, 3), (34, -6, 3), "eye", part="head")
    # tail: the tail stock in two blocks rising to the wide flukes
    g.box((-9, -4, 1), (-1, 4, 7), "skin", part="tail")
    g.paint((-9, -4, 1), (-1, 4, 1), "belly", of="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4), rotate=(0, 8, 0), parent="body")
    g.box((-17, -2, 2), (-10, 2, 5), "skin", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail")
    g.box((-20, -9, 3), (-18, 9, 4), "skin", part="flukes")
    g.paint((-20, -9, 3), (-18, 9, 3), "mottle", of="flukes")
    g.joint("flukes", pivot=(-17.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail_tip")
    g.mirror()
