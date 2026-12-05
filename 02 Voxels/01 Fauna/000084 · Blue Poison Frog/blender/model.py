"""000084 · Blue Poison Frog (Dendrobates tinctorius azureus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, limbs, spot, belly, white, eye. Size: 18 x 15 x 11 voxels posed.
Personality: vivid and fearless, a jewel-toned forest dweller. Pose: propped up on its front legs with the back hunched,
the hind legs folded like clapperboards on the flanks over their webbed feet, the head turned to the camera, the
disc-tipped toes splayed. Expression: large glossy black eyes with tiny white highlights, a small calm mouth,
painted flat."""


def build(g):
    # body: electric azure, black spots in a loose grid, the paler belly
    g.box((0, -4, 1), (8, 4, 6), "skin", part="body")
    g.paint((1, -3, 1), (8, 3, 1), "belly", of="body")
    for x, y, z in ((1, -4, 4), (4, -4, 2), (6, -4, 5), (2, -2, 6), (5, -3, 6), (6, 0, 6)):
        g.set(x, y, z, "spot", part="body")
    # head: as wide as the body, propped up, a calm mouth across the front
    g.box((9, -4, 2), (13, 4, 7), "skin", part="head")
    g.paint((9, -4, 2), (13, 4, 2), "belly", of="head")
    g.box((13, -2, 3), (13, 2, 3), "eye", part="head")
    g.joint("head", pivot=(9, 0.5, 4), rotate=(3, -8, -14), parent="body")
    # the large glossy black eyes on the top front corners, a tiny white highlight in each
    g.box((10, -4, 8), (12, -2, 9), "eye", part="head")
    g.set(12, -3, 9, "white", part="head")
    # front legs: one piece each, propping the body up, the disc-tipped toes splayed
    g.box((10, -6, 1), (11, -5, 4), "limbs", part="leg_fl")
    g.box((9, -7, 0), (12, -5, 0), "limbs", part="leg_fl")
    g.paint((12, -7, 0), (12, -5, 0), "belly", of="leg_fl")
    g.joint("leg_fl", pivot=(10.5, -4.5, 4.5), parent="body")
    # hind legs, a clapperboard on each flank: the thigh board inset in the body, the lower leg folded forward
    # along the ground with the webbed foot at its end
    g.box((0, -5, 2), (5, -4, 5), "limbs", part="leg_hl")
    g.joint("leg_hl", pivot=(1.5, -3.5, 4.5), parent="body")
    g.box((-1, -5, 1), (5, -4, 1), "limbs", part="shin_hl")
    g.box((-3, -6, 0), (1, -4, 0), "limbs", part="shin_hl")
    g.paint((-3, -6, 0), (-3, -4, 0), "belly", of="shin_hl")
    g.joint("shin_hl", pivot=(5.5, -4.5, 1.5), parent="leg_hl")
    g.mirror()
