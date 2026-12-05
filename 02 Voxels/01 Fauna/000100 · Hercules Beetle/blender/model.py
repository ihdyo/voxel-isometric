"""000100 · Hercules Beetle (Dynastes hercules) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: elytra, spot, thorax, horn, leg. Size: 17 x 13 x 11 voxels posed.
Personality: armored and mighty, the heavyweight champion of the rainforest floor. Pose: braced firmly on six clawed
legs (the front left one reaching), the glossy black pronotum raised, the giant thoracic horn curving forward over the
head horn like a pair of pincers, the head turned to the camera. Expression: the gleaming black armour and the two
opposing horns, a tough glint in the eyes, painted flat."""


def build(g):
    # body: the olive-lime wing covers speckled with black spots in neat rows, the seam down the middle
    g.box((0, -4, 2), (7, 4, 7), "elytra", part="body")
    for x, y, z in ((1, -3, 7), (4, -2, 7), (6, -3, 7), (2, -4, 5), (5, -4, 4), (1, -4, 3)):
        g.set(x, y, z, "spot", part="body")
    g.paint((0, 0, 7), (7, 0, 7), "thorax", of="body")
    # legs: six sturdy jointed legs, bent out from the flanks, hooked claws (the middle pair are arm_l / arm_r)
    for name, x in (("leg_hl", 1), ("arm_l", 4), ("leg_fl", 8)):
        g.box((x, -5, 3), (x, -4, 3), "leg", part=name)
        g.box((x, -6, 0), (x, -6, 3), "leg", part=name)
        g.set(x + 1, -6, 0, "horn", part=name)
        g.joint(name, pivot=(x + 0.5, -4.5, 3.5), parent="body" if name != "leg_fl" else "torso")
    # torso: the glossy black armoured pronotum shield, raised
    g.box((7, -3, 3), (10, 3, 7), "thorax", part="torso")
    g.paint((8, -3, 7), (9, -2, 7), "horn", of="torso")
    g.joint("torso", pivot=(7.5, 0.5, 4), rotate=(0, -6, 0), parent="body")
    # the giant thoracic horn, curving forward over the head, tipped down
    g.box((9, -1, 8), (15, 0, 8), "thorax", part="horn")
    g.box((16, -1, 6), (16, 0, 8), "thorax", part="horn")
    g.paint((12, -1, 8), (12, 0, 8), "horn", of="horn")
    g.joint("horn", pivot=(9, 0.5, 7.5), rotate=(0, -8, 0), parent="torso")
    # head: small and black under the pronotum
    g.box((11, -2, 2), (12, 2, 4), "thorax", part="head")
    g.joint("head", pivot=(11, 0.5, 3), rotate=(2, 0, -14), parent="torso")
    # face, painted flat: a tough glint in the eyes
    g.set(12, -2, 4, "elytra", part="head")
    # jaw: the lower head horn curving up to meet the thoracic horn (the pincer opens and closes)
    g.box((13, -1, 2), (15, 0, 3), "thorax", part="jaw")
    g.box((15, -1, 4), (15, 0, 4), "thorax", part="jaw")
    g.joint("jaw", pivot=(13, 0.5, 3), rotate=(0, -6, 0), parent="head")
    g.mirror()
    # braced: the front left leg reaching forward
    g.joint("leg_fl", pivot=(8.5, -4.5, 3.5), rotate=(0, -16, 0), parent="torso")
    g.joint("leg_hl", pivot=(1.5, -4.5, 3.5), rotate=(0, 10, 0), parent="body")
