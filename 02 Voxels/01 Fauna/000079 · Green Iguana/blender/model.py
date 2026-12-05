"""000079 · Green Iguana (Iguana iguana) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: scales, crest, dewlap, stripe, claw, eye. Size: 38 x 15 x 13 voxels posed.
Personality: sun-loving and serene, a treetop herbivore. Pose: basking alertly with the head held high and turned to
the camera, the comb of dorsal spines bristling along the back, the big dewlap hanging under the chin, the front left
foot forward, the long dark-banded whip tail sweeping behind. Expression: bright alert eyes with a pale glint, the
round cheek scale, a calm prehistoric smile, painted flat."""


def build(g):
    # body: long and low, the comb of tall pale spines along the back
    g.box((0, -4, 4), (13, 4, 9), "scales", part="body")
    for x in range(1, 14, 2):
        g.box((x, 0, 10), (x, 0, 11 if x % 4 == 1 else 10), "crest", part="body")
    # legs: sturdy, out from the flanks, long climbing claws
    for name, x in (("leg_hl", 1), ("leg_fl", 10)):
        g.box((x, -6, 0), (x + 2, -4, 4), "scales", part=name)
        g.box((x + 3, -6, 0), (x + 3, -4, 0), "claw", part=name)
        g.joint(name, pivot=(x + 1.5, -4, 4.5), parent="body")
    # head: held high, a short comb on top, the big dewlap hanging under the chin, the round cheek scale
    g.box((13, -3, 5), (18, 3, 10), "scales", part="head")
    g.box((14, 0, 11), (16, 0, 11), "crest", part="head")
    g.box((14, 0, 1), (16, 0, 4), "dewlap", part="head")
    g.set(15, -3, 6, "crest", part="head")
    g.joint("head", pivot=(14, 0.5, 7), rotate=(3, -10, -14), parent="body")
    # face, painted flat: bright eyes with a pale glint, a calm smile line
    g.set(18, -2, 9, "eye", part="head")
    g.set(18, -2, 10, "crest", part="head")
    g.box((18, -2, 6), (18, 2, 6), "stripe", part="head")
    g.set(18, -3, 7, "stripe", part="head")
    # the long whip tail: two blocks with dark bands, sweeping to the side
    g.box((-9, -2, 4), (-1, 2, 7), "scales", part="tail")
    for x in (-3, -6, -9):
        g.paint((x, -2, 4), (x, 2, 7), "stripe", of="tail")
    g.box((-2, 0, 8), (-1, 0, 8), "crest", part="tail")
    g.joint("tail", pivot=(0, 0.5, 5.5), rotate=(0, -4, 14), parent="body")
    g.box((-19, -1, 4), (-10, 1, 5), "scales", part="tail_tip")
    for x in (-12, -15, -18):
        g.paint((x, -1, 4), (x, 1, 5), "stripe", of="tail_tip")
    g.joint("tail_tip", pivot=(-9.5, 0.5, 4.5), rotate=(0, -4, 18), parent="tail")
    g.mirror()
    g.set(18, 3, 7, "stripe", part="head")
    # basking: the front left foot forward
    g.joint("leg_fl", pivot=(11.5, -4, 4.5), rotate=(0, -16, 0), parent="body")
    g.joint("leg_fr", pivot=(11.5, 5, 4.5), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -4, 4.5), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 5, 4.5), rotate=(0, -10, 0), parent="body")
