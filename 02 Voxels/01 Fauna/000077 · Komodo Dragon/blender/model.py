"""000077 · Komodo Dragon (Varanus komodoensis) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: scales, shade, belly, claw, tongue, eye. Size: 48 x 17 x 12 voxels posed.
Personality: ancient and formidable, an unhurried island apex predator. Pose: striding low on bowed muscular legs, the
front left foot forward, the broad armoured head turned to the camera, the forked yellow tongue flicking out, the
heavy tail curving behind. Expression: calm, watchful dark eyes under heavy lids, the long reptile smile along the
jaw, painted flat."""


def build(g):
    # body: thick and low-slung, the textured osteoderm scales (a regular pattern of darker scales), the pale belly
    g.box((0, -5, 4), (16, 5, 10), "scales", part="body")
    g.paint((1, -4, 4), (15, 4, 4), "belly", of="body")
    for x in range(1, 16, 3):
        for y in (-3, 0):
            g.set(x + (1 if y == 0 else 0), y, 10, "shade", part="body")
        g.set(x + 1, -5, 8, "shade", part="body")
        g.set(x, -5, 6, "shade", part="body")
    # legs: bowed out from the flanks, the elbow over the foot, curved dark claws
    for name, x in (("leg_hl", 2), ("leg_fl", 12)):
        g.box((x, -7, 4), (x + 2, -5, 6), "scales", part=name)
        g.box((x, -8, 0), (x + 2, -6, 3), "scales", part=name)
        g.box((x + 3, -8, 0), (x + 3, -6, 0), "claw", part=name)
        g.joint(name, pivot=(x + 1.5, -5, 5), parent="body")
    # head: broad and armoured
    g.box((16, -4, 5), (23, 4, 10), "scales", part="head")
    g.paint((17, -4, 9), (21, -4, 9), "shade", of="head")
    g.joint("head", pivot=(17, 0.5, 7), rotate=(3, 2, -14), parent="body")
    # face, painted flat: calm watchful eyes with a pale glint under heavy dark lids
    g.set(23, -3, 9, "eye", part="head")
    g.set(23, -2, 9, "belly", part="head")
    g.box((23, -3, 10), (23, -2, 10), "shade", part="head")
    # snout: long and broad, the nostrils near the tip, the long smile along the jaw
    g.box((24, -3, 5), (27, 3, 8), "scales", part="snout")
    g.paint((24, -3, 5), (27, 3, 5), "belly", of="snout")
    g.set(27, -2, 8, "eye", part="snout")
    g.box((24, -3, 6), (27, -3, 6), "shade", part="snout")
    g.box((27, -2, 6), (27, 2, 6), "shade", part="snout")
    g.joint("snout", pivot=(24, 0.5, 6.5), parent="head")
    # tongue: forked and yellow, flicking out
    g.box((28, 0, 6), (30, 0, 6), "tongue", part="tongue")
    g.box((30, -1, 6), (31, -1, 6), "tongue", part="tongue")
    g.joint("tongue", pivot=(28, 0.5, 6.5), rotate=(0, 6, 0), parent="snout")
    # the heavy muscular tail: two blocks, curving to the side
    g.box((-9, -3, 4), (-1, 3, 8), "scales", part="tail")
    for x in (-7, -4):
        g.set(x, -3, 7, "shade", part="tail")
    g.joint("tail", pivot=(0, 0.5, 6), rotate=(0, -4, 16), parent="body")
    g.box((-16, -2, 4), (-10, 2, 6), "scales", part="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 5), rotate=(0, -4, 18), parent="tail")
    g.mirror()
    # the fork's other prong, the other nostril
    g.box((30, 1, 6), (31, 1, 6), "tongue", part="tongue")
    g.set(27, 2, 8, "eye", part="snout")
    # the stride: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(13.5, -5, 5), rotate=(0, -18, 0), parent="body")
    g.joint("leg_fr", pivot=(13.5, 6, 5), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(3.5, -5, 5), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(3.5, 6, 5), rotate=(0, -12, 0), parent="body")
