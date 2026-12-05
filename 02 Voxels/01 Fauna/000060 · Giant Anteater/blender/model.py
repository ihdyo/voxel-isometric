"""000060 · Giant Anteater (Myrmecophaga tridactyla) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, stripe, trim, tail, eye. Size: 40 x 11 x 18 voxels posed.
Personality: focused and eccentric, methodical termite-mound inspector. Pose: a knuckle-walking stride, the white front
left foot forward with its claws tucked, the small head turned to the camera and the extremely long snout sweeping
low, the huge plumed tail streaming behind. Expression: small earnest eyes set high on the head under a focused brow,
painted flat."""


def build(g):
    # body: grizzled grey-brown, the bold black wedge stripe running up from the chest over the shoulder, edged white
    g.box((0, -5, 8), (16, 5, 16), "coat", part="body")
    for x0, z in ((13, 8), (13, 9), (11, 10), (11, 11), (9, 12), (9, 13), (7, 14), (7, 15)):
        g.paint((x0, -5, z), (x0 + 3, -5, z), "stripe", of="body")
    for x0, z in ((12, 10), (10, 12), (8, 14)):
        g.paint((x0, -5, z), (x0, -5, z + 1), "trim", of="body")
    g.paint((7, -5, 16), (10, 0, 16), "stripe", of="body")
    g.paint((6, -5, 16), (6, 0, 16), "trim", of="body")
    # legs: 4 x 4 pillars; the front legs white with a black wrist band, walking on their knuckles
    for name, x in (("leg_hl", 1), ("leg_fl", 12)):
        g.box((x, -5, 0), (x + 3, -2, 7), "coat", part=name)
        g.joint(name, pivot=(x + 2, -3.5, 8), parent="body")
    g.paint((12, -5, 0), (15, -2, 7), "trim", of="leg_fl")
    g.paint((12, -5, 2), (15, -2, 2), "stripe", of="leg_fl")
    g.paint((12, -5, 0), (15, -2, 0), "coat", of="leg_fl")
    # head: small and long, tapering into the snout
    g.box((16, -3, 10), (19, 3, 15), "coat", part="head")
    g.joint("head", pivot=(17, 0.5, 13), rotate=(3, 10, -14), parent="body")
    # face, painted flat: small earnest eyes set high, a focused brow
    g.set(19, -3, 14, "eye", part="head")
    g.set(19, -2, 15, "stripe", part="head")
    g.set(19, -3, 15, "trim", part="head")
    # snout: the extremely long tube, sweeping low, the nostrils at its tip
    g.box((20, -1, 10), (26, 1, 12), "coat", part="snout")
    g.set(26, 0, 11, "eye", part="snout")
    g.joint("snout", pivot=(20, 0.5, 11), rotate=(0, 12, 0), parent="head")
    # ears: small and rounded
    g.box((17, -3, 16), (17, -3, 16), "coat", part="ear_l")
    g.joint("ear_l", pivot=(17.5, -2.5, 16), rotate=(10, 0, 0), parent="head")
    # the huge plumed tail: a tall broom of long hair, streaming behind
    g.box((-8, -2, 10), (-1, 2, 17), "tail", part="tail")
    g.joint("tail", pivot=(0, 0.5, 13), rotate=(0, -4, 8), parent="body")
    g.box((-12, -2, 9), (-9, 2, 16), "tail", part="tail_tip")
    g.joint("tail_tip", pivot=(-8.5, 0.5, 13), rotate=(0, -6, 6), parent="tail")
    g.mirror()
    # the stride: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(14, -3.5, 8), rotate=(0, -16, 0), parent="body")
    g.joint("leg_fr", pivot=(14, 4.5, 8), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -3.5, 8), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 4.5, 8), rotate=(0, -12, 0), parent="body")
