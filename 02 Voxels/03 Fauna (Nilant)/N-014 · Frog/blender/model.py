"""N-014 · Frog · voxel model for the Nilant videos: 000024 · Red-eyed Tree Frog of Voxel Fauna in a neutral pose
(standing square, the head straight ahead, both sides alike, plain black square eyes, no expression) and in the colours of Nilant's own frog.
Palette keys: belly, dark, eye, mid, skin."""


def build(g):
    # body: a wide, squat box, green on top, the white belly underneath, blue flanks with yellow stripes
    g.box((0, -4, 1), (8, 4, 6), "skin", part="body")
    g.paint((1, -3, 1), (8, 3, 1), "belly", of="body")
    g.paint((5, -4, 1), (8, -4, 3), "dark", of="body")
    for x in (5, 7):
        g.paint((x, -4, 1), (x, -4, 4), "mid", of="body")
    # head: the front of the frog, as wide as the body, the white chin and throat
    g.box((9, -4, 2), (13, 4, 6), "skin", part="head")
    g.paint((9, -4, 2), (13, 4, 2), "belly", of="head")
    g.paint((13, -3, 2), (13, 0, 3), "belly", of="head")
    # the eyes bulging on the top front corners, a plain black square eye on the front of each
    g.box((10, -4, 7), (12, -2, 9), "skin", part="head")
    g.box((12, -3, 8), (12, -3, 8), "eye", part="head")
    g.joint("head", pivot=(9, 0.5, 4), parent="body")
    # front legs: one piece each (no elbow): a short green arm beside the throat down to the orange hand spread wide
    g.box((10, -6, 1), (11, -5, 3), "skin", part="leg_fl")
    g.box((9, -7, 0), (12, -5, 0), "mid", part="leg_fl")
    g.joint("leg_fl", pivot=(10.5, -4.5, 3.5), parent="body")
    # hind legs, a clapperboard on each flank: the thigh a flat board two voxels wide, one voxel inside the body and
    # one showing on its side, hinged inside the body (the upper part); under it the lower leg, a second board folded
    # forward along the ground with the long webbed foot at its end (the lower part), hinged at the knee at the
    # thigh's front-bottom corner, so a jump opens the two boards like a clapper
    g.box((0, -5, 2), (5, -4, 5), "skin", part="leg_hl")
    g.paint((0, -5, 2), (5, -5, 2), "dark", of="leg_hl")
    g.joint("leg_hl", pivot=(1.5, -3.5, 4.5), parent="body")
    g.box((-1, -5, 1), (5, -4, 1), "skin", part="shin_hl")
    g.box((-3, -6, 0), (1, -4, 0), "mid", part="shin_hl")
    g.joint("shin_hl", pivot=(5.5, -4.5, 1.5), parent="leg_hl")
    g.mirror()
