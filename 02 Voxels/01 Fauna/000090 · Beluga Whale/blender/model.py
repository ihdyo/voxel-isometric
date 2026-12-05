"""000090 · Beluga Whale (Delphinapterus leucas) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, shade, lip, eye. Size: 50 x 20 x 13 voxels posed.
Personality: playful and expressive, the canary of the sea. Pose: swimming smoothly, the flexible neck turning the head
to the camera, the big round melon on the forehead, no dorsal fin, the short upturned flippers out, the tail curving up
to the flukes. Expression: dark eyes with a glint and a wide cheerful U smile under the grey lips, painted flat."""


def build(g):
    # body: snow-white, cool grey underneath, a low ridge along the back
    g.box((0, -6, 0), (18, 6, 9), "skin", part="body")
    g.paint((0, -6, 0), (18, 6, 1), "shade", of="body")
    g.box((3, 0, 10), (12, 0, 10), "shade", part="body")
    # flippers: short paddles, upturned
    g.box((16, -9, 1), (18, -7, 2), "skin", part="flipper_l")
    g.paint((16, -9, 1), (18, -7, 1), "shade", of="flipper_l")
    g.joint("flipper_l", pivot=(17, -6.5, 1.5), rotate=(-16, 0, -12), parent="body")
    # neck: the flexible neck, turning
    g.box((18, -5, 1), (21, 5, 8), "skin", part="neck")
    g.paint((18, -5, 1), (21, 5, 1), "shade", of="neck")
    g.joint("neck", pivot=(18.5, 0.5, 4.5), rotate=(0, 0, -6), parent="body")
    # head: the big bulbous melon on top, the grey lips in front
    g.box((21, -5, 0), (27, 5, 8), "skin", part="head")
    g.box((22, -4, 9), (27, 4, 11), "skin", part="head")
    g.paint((21, -5, 0), (27, 5, 1), "shade", of="head")
    g.joint("head", pivot=(21.5, 0.5, 4), rotate=(3, -2, -10), parent="neck")
    # face, painted flat: dark eyes with a pale grey glint on the sides
    g.set(25, -5, 5, "eye", part="head")
    g.set(25, -5, 6, "shade", part="head")
    # snout: the short grey lips, a wide cheerful U smile
    g.box((28, -3, 0), (30, 3, 3), "lip", part="snout")
    g.box((30, -2, 1), (30, 2, 1), "eye", part="snout")
    g.set(30, -3, 2, "eye", part="snout")
    g.joint("snout", pivot=(28, 0.5, 1.5), parent="head")
    # tail: the tail stock rising to the flukes, grey at the trailing edge
    g.box((-9, -4, 1), (-1, 4, 7), "skin", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4), rotate=(0, 10, 0), parent="body")
    g.box((-16, -2, 2), (-10, 2, 5), "skin", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 3.5), rotate=(0, 12, 0), parent="tail")
    g.box((-19, -7, 3), (-17, 7, 4), "skin", part="flukes")
    g.paint((-19, -7, 3), (-19, 7, 4), "shade", of="flukes")
    g.joint("flukes", pivot=(-16.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail_tip")
    g.mirror()
    g.set(30, 3, 2, "eye", part="snout")
