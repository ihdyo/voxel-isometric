"""000089 · Narwhal (Monodon monoceros) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, mottle, belly, tusk, eye. Size: 53 x 18 x 10 voxels posed.
Personality: mysterious and hardy, the unicorn of Arctic seas. Pose: gliding calmly forward, the long spiral tusk from
the left side of the jaw angled a little up, the smooth low ridge instead of a dorsal fin, the small upturned
flippers, the head turned to the camera, the fan flukes curving up. Expression: gentle dark eyes with a pale glint on
the blunt rounded face, a soft smile, painted flat."""


def build(g):
    # body: slate-grey mottled dark in a loose grid, the pale belly, a smooth low ridge on the back
    g.box((0, -5, 0), (17, 5, 8), "skin", part="body")
    g.paint((0, -5, 0), (17, 5, 1), "belly", of="body")
    for x in range(1, 16, 5):
        g.paint((x, -5, 6), (x + 1, -5, 7), "mottle", of="body")
        g.paint((x + 2, -3, 8), (x + 3, -2, 8), "mottle", of="body")
    g.box((3, 0, 9), (12, 0, 9), "skin", part="body")
    # flippers: small and upturned
    g.box((14, -8, 1), (16, -6, 1), "skin", part="flipper_l")
    g.joint("flipper_l", pivot=(15, -5.5, 1.5), rotate=(-18, 0, -10), parent="body")
    # head: blunt and rounded, the pale chin
    g.box((18, -5, 0), (24, 5, 8), "skin", part="head")
    g.paint((18, -5, 0), (24, 5, 1), "belly", of="head")
    g.paint((19, -3, 8), (21, -2, 8), "mottle", of="head")
    g.joint("head", pivot=(18, 0.5, 4), rotate=(3, -2, -14), parent="body")
    # face, painted flat: gentle dark eyes with a pale glint on the side, a soft smile on the front
    g.set(22, -5, 5, "eye", part="head")
    g.set(22, -5, 6, "belly", part="head")
    g.box((24, -2, 2), (24, 2, 2), "mottle", part="head")
    g.set(24, -3, 3, "mottle", part="head")
    # tail: the tail stock rising to the fan flukes
    g.box((-8, -3, 1), (-1, 3, 6), "skin", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 3.5), rotate=(0, 10, 0), parent="body")
    g.box((-14, -2, 2), (-9, 2, 5), "skin", part="tail_tip")
    g.joint("tail_tip", pivot=(-8.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail")
    g.box((-17, -6, 3), (-15, 6, 4), "skin", part="flukes")
    g.paint((-17, -6, 3), (-17, 6, 4), "mottle", of="flukes")
    g.joint("flukes", pivot=(-14.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail_tip")
    g.mirror()
    g.set(24, 3, 3, "mottle", part="head")
    # the long spiral tusk, from the left side of the upper jaw only (set after the mirror), the spiral in bands
    g.box((25, -1, 4), (37, -1, 4), "tusk", part="tusk")
    for x in range(26, 38, 3):
        g.set(x, -1, 4, "belly", part="tusk")
    g.joint("tusk", pivot=(24.5, -0.5, 4.5), rotate=(0, -10, 0), parent="head")
