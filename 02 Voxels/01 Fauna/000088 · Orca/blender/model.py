"""000088 · Orca (Orcinus orca) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: black, white, saddle, eye. Size: 50 x 23 x 20 voxels posed.
Personality: intelligent and cohesive, a strategic ocean apex predator. Pose: surging forward, the tall triangular
dorsal fin upright, the grey saddle behind it, the paddle flippers angled out, the head turned to the camera, the tail
arching up to the flukes. Expression: the iconic white eye patch with the dark eye at its front edge, the confident
smile line where the black meets the white chin, painted flat."""


def build(g):
    # body: jet-black on top, the white belly and the white swoosh on the rear flank, the grey saddle, the tall
    # triangular dorsal fin
    g.box((0, -6, 0), (20, 6, 9), "black", part="body")
    g.paint((0, -5, 0), (20, 5, 1), "white", of="body")
    g.paint((2, -6, 1), (8, -6, 4), "white", of="body")
    g.paint((4, -4, 9), (9, 4, 9), "saddle", of="body")
    g.box((10, -1, 10), (14, 0, 11), "black", part="body")
    g.box((10, -1, 12), (13, 0, 14), "black", part="body")
    g.box((10, -1, 15), (12, 0, 17), "black", part="body")
    g.box((10, -1, 18), (11, 0, 19), "black", part="body")
    # flippers: broad rounded paddles
    g.box((16, -10, 1), (19, -7, 2), "black", part="flipper_l")
    g.joint("flipper_l", pivot=(17.5, -6.5, 1.5), rotate=(16, 0, -16), parent="body")
    # head: black, the white chin, the white eye patch on the side
    g.box((21, -5, 0), (30, 5, 8), "black", part="head")
    g.paint((21, -4, 0), (30, 4, 1), "white", of="head")
    g.paint((24, -5, 0), (30, -5, 2), "white", of="head")
    g.paint((22, -5, 5), (25, -5, 6), "white", of="head")
    g.joint("head", pivot=(21, 0.5, 4), rotate=(3, -2, -14), parent="body")
    # face, painted flat: the dark eye at the front edge of its white patch, a pale glint
    g.set(26, -5, 5, "eye", part="head")
    g.set(26, -5, 6, "saddle", part="head")
    # tail: the tail stock rising to the flukes, white underneath
    g.box((-9, -4, 1), (-1, 4, 7), "black", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4), rotate=(0, 12, 0), parent="body")
    g.box((-16, -2, 2), (-10, 2, 5), "black", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 3.5), rotate=(0, 12, 0), parent="tail")
    g.box((-19, -8, 3), (-17, 8, 4), "black", part="flukes")
    g.paint((-19, -8, 3), (-17, 8, 3), "white", of="flukes")
    g.joint("flukes", pivot=(-16.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail_tip")
    g.mirror()
