"""N-017 · Octopus · voxel model for the Nilant videos: 000096 · Common Octopus of Voxel Fauna in a neutral pose
(standing square, the head straight ahead, both sides alike, plain black square eyes, no expression) and in the colours of Nilant's own octopus.
Palette keys: eye, skin, spots, sucker."""


def build(g):
    # body: the big bulbous mantle, tilted back over the head, darker blotches in a loose grid
    g.box((0, -5, 6), (9, 5, 16), "skin", part="body")
    g.box((1, -5, 0), (11, 5, 5), "skin", part="body")          # the crown of the arms, the web between them
    for x, y, z in ((1, -5, 13), (4, -5, 10), (7, -5, 14), (2, -3, 16), (6, -1, 16), (3, -5, 7)):
        g.set(x, y, z, "spots", part="body")
    # head: below the front of the mantle, the eyes on its front
    g.box((5, -5, 2), (12, 5, 8), "skin", part="head")
    g.joint("head", pivot=(6, 0.5, 4), parent="body")
    # face, painted flat on the front: plain black square eyes, outside the raised arms
    g.box((12, -5, 5), (12, -4, 6), "eye", part="head")
    # the arms on the sea floor, each with a row of pale suckers along its side: the front pair reaching forward,
    # the side pair out sideways, the back pair trailing behind
    g.box((12, -5, 0), (18, -4, 1), "skin", part="leg_fl")
    g.joint("leg_fl", pivot=(11.5, -4, 1.5), parent="body")
    g.box((4, -11, 0), (5, -6, 1), "skin", part="foot_l")
    g.joint("foot_l", pivot=(4.5, -5.5, 1.5), parent="body")
    g.box((-6, -5, 0), (0, -4, 1), "skin", part="leg_hl")
    g.joint("leg_hl", pivot=(1.5, -4, 1.5), parent="body")
    for x in (13, 15, 17):
        g.set(x, -5, 0, "sucker", part="leg_fl")
    for y in (-7, -9, -11):
        g.set(5, y, 0, "sucker", part="foot_l")
    for x in (-5, -3, -1):
        g.set(x, -5, 0, "sucker", part="leg_hl")
    g.box((17, -5, 2), (18, -4, 2), "skin", part="leg_fl")
    # the two front arms raised inquisitively, curling forward at the tip, suckers on their front
    g.box((12, -3, 1), (13, -2, 9), "skin", part="arm_l")
    g.box((14, -3, 9), (15, -2, 10), "skin", part="arm_l")
    for z in (3, 5, 7):
        g.set(13, -3, z, "sucker", part="arm_l")
    g.joint("arm_l", pivot=(12.5, -2, 1.5), rotate=(10, -10, 0), parent="body")
    g.mirror()
