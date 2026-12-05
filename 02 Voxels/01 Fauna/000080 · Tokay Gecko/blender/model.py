"""000080 · Tokay Gecko (Gekko gecko) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, spot, blue_spot, belly, iris, eye. Size: 20 x 14 x 5 voxels posed.
Personality: bold and vocal, a nocturnal wall-climber. Pose: a sprawling stride mid-step, the legs swept forward and
back with the wide sticky toe pads splayed, the broad triangular head turned to the camera, the thick banded tail
curved in an S. Expression: wide golden eyes with dark vertical slit pupils, a confident gecko grin, painted flat."""


def build(g):
    # body: low and flat, bluish-grey, bright orange spots and a few pale blue ones in neat rows, the pale belly
    g.box((3, -2, 1), (10, 2, 3), "skin", part="body")
    g.paint((4, -2, 1), (9, 2, 1), "belly", of="body")
    for x in (4, 7, 10):
        g.set(x, -2, 3, "spot", part="body")
        g.set(x - 1, -2, 2, "blue_spot", part="body")
    g.set(5, 0, 3, "spot", part="body")
    g.set(8, 0, 3, "blue_spot", part="body")
    # legs: stubs out to the sides, the wide fanned adhesive toe pads
    for name, x in (("leg_hl", 4), ("leg_fl", 9)):
        g.box((x, -4, 1), (x, -3, 1), "skin", part=name)
        g.box((x - 1, -6, 0), (x + 1, -5, 0), "belly", part=name)
        g.box((x, -5, 0), (x, -4, 0), "skin", part=name)
        g.joint(name, pivot=(x + 0.5, -2, 1.5), parent="body")
    # head: broad and triangular, wider than the body
    g.box((11, -3, 1), (15, 3, 4), "skin", part="head")
    g.set(13, -3, 4, "spot", part="head")
    g.joint("head", pivot=(11, 0.5, 2.5), rotate=(3, 4, -14), parent="body")
    # face, painted flat: wide golden eyes with dark vertical slit pupils, a confident grin
    g.box((15, -3, 3), (15, -1, 4), "iris", part="head")
    g.box((15, -2, 3), (15, -2, 4), "eye", part="head")
    g.box((15, -1, 1), (15, 1, 1), "eye", part="head")
    g.set(15, -2, 2, "eye", part="head")
    # the thick banded tail in two blocks, curved in an S
    g.box((0, -1, 1), (2, 1, 2), "skin", part="tail")
    g.paint((1, -1, 1), (1, 1, 2), "belly", of="tail")
    g.joint("tail", pivot=(2.5, 0.5, 1.5), rotate=(0, 0, 22), parent="body")
    g.box((-3, -1, 1), (-1, 1, 2), "skin", part="tail_tip")
    g.paint((-2, -1, 1), (-2, 1, 2), "belly", of="tail_tip")
    g.joint("tail_tip", pivot=(-0.5, 0.5, 1.5), rotate=(0, 0, -30), parent="tail")
    g.mirror()
    g.set(15, 2, 2, "eye", part="head")
    # the sprawling stride: the legs swept forward and back, the right side the other way
    g.joint("leg_fl", pivot=(9.5, -2, 1.5), rotate=(0, 0, 24), parent="body")
    g.joint("leg_hl", pivot=(4.5, -2, 1.5), rotate=(0, 0, -22), parent="body")
    g.joint("leg_fr", pivot=(9.5, 3, 1.5), rotate=(0, 0, -14), parent="body")
    g.joint("leg_hr", pivot=(4.5, 3, 1.5), rotate=(0, 0, 16), parent="body")
