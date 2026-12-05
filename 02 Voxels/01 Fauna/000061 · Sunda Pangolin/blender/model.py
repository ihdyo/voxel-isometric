"""000061 · Sunda Pangolin (Manis javanica) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: scale, shade, skin, claw, eye. Size: 32 x 10 x 11 voxels posed.
Personality: humble and armored, quiet guardian of the Sunda rainforest. Pose: a cautious amble on all four short
legs with big digging claws, the front left foot forward, the small head angled down and turned to the camera with
the narrow pale snout, the long thick scaly tail held low behind for balance. Expression: gentle dark eyes under a
soft brow, a tiny smile at the snout tip, painted flat."""


def build(g):
    # body: armoured in overlapping scales (a brick pattern of darker scale edges), the soft pale underside
    g.box((0, -4, 4), (11, 4, 10), "scale", part="body")
    g.paint((1, -3, 4), (10, 3, 4), "skin", of="body")
    for z in (6, 8):
        for x in range(0, 12, 2):
            g.set(x + (z // 2) % 2, -4, z, "shade", part="body")
    for y in (-3, -1):
        for x in range(0, 12, 2):
            g.set(x + (1 if y == -1 else 0), y, 10, "shade", part="body")
    # legs: short pale 3 x 3 stubs, long curved claws in front
    for name, x in (("leg_hl", 1), ("leg_fl", 8)):
        g.box((x, -4, 0), (x + 2, -2, 3), "skin", part=name)
        g.box((x + 3, -4, 0), (x + 3, -2, 0), "claw", part=name)
        g.joint(name, pivot=(x + 1.5, -3, 4), parent="body")
    # head: small and scaled on top, angled down
    g.box((11, -3, 5), (14, 3, 9), "scale", part="head")
    g.paint((13, -3, 5), (14, 3, 6), "skin", of="head")
    g.set(12, -3, 8, "shade", part="head")
    g.joint("head", pivot=(12, 0.5, 7), rotate=(3, 10, -14), parent="body")
    # face, painted flat: gentle dark eyes under a soft brow
    g.set(14, -2, 7, "eye", part="head")
    g.set(14, -3, 8, "shade", part="head")
    g.set(14, -2, 8, "shade", part="head")
    # snout: narrow, tapered and pale, the dark nose at the tip, a tiny smile
    g.box((15, -1, 5), (17, 1, 7), "skin", part="snout")
    g.set(17, 0, 7, "eye", part="snout")
    g.set(17, 0, 5, "shade", part="snout")
    g.joint("snout", pivot=(15, 0.5, 6), parent="head")
    # the long thick scaly tail, held low behind
    g.box((-7, -3, 4), (-1, 3, 8), "scale", part="tail")
    for x in (-6, -4, -2):
        g.paint((x, -3, 4), (x, 3, 8), "shade", of="tail")
    g.joint("tail", pivot=(0, 0.5, 6), rotate=(0, -6, 10), parent="body")
    g.box((-13, -2, 4), (-8, 2, 7), "scale", part="tail_tip")
    for x in (-12, -10):
        g.paint((x, -2, 4), (x, 2, 7), "shade", of="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 5.5), rotate=(0, -10, 8), parent="tail")
    g.mirror()
    # the cautious amble: the front left foot forward, the hind left back
    g.joint("leg_fl", pivot=(9.5, -3, 4), rotate=(0, -18, 0), parent="body")
    g.joint("leg_fr", pivot=(9.5, 4, 4), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 4), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 4), rotate=(0, -12, 0), parent="body")
