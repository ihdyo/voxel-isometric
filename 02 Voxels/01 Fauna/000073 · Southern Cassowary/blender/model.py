"""000073 · Southern Cassowary (Casuarius casuarius) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, neck, wattle, casque, leg. Size: 18 x 11 x 38 voxels posed.
Personality: bold and prehistoric, living dinosaur of the tropical rainforest. Pose: a powerful forest stride on the
thick dinosaur legs, the left foot stepping forward with its knee folding and its long inner claw, the rounded body
dome of shaggy black plumage drooping over the hips, the cobalt-blue neck up and the head turned to the camera under
its tall dark casque, the twin crimson wattles swinging. Expression: fierce dark eyes on pale-blue skin under brows
slanting down to the middle, a straight dark beak, painted flat."""


def build(g):
    # legs, both the same: the thick upper leg and shin hinged at the knee, a heavy foot with the long inner claw
    for side, y in (("l", -3), ("r", 2)):
        g.box((5, y, 9), (7, y + 1, 13), "leg", part=f"leg_{side}")
        g.joint(f"leg_{side}", pivot=(6, y + 1, 14), parent="body")
        g.box((5, y, 2), (6, y + 1, 8), "leg", part=f"shin_{side}")
        g.joint(f"shin_{side}", pivot=(6, y + 1, 9), parent=f"leg_{side}")
        g.box((4, y, 0), (9, y + 1, 1), "leg", part=f"foot_{side}")
        g.set(10, y + 1 if side == "l" else y, 0, "casque", part=f"foot_{side}")
        g.joint(f"foot_{side}", pivot=(6, y + 1, 2), parent=f"shin_{side}")
    # body: a rounded dome of shaggy black plumage in two steps, drooping over the hips in a lower fringe
    g.box((0, -5, 13), (11, 5, 19), "plumage", part="body")
    g.box((1, -4, 20), (9, 4, 21), "plumage", part="body")
    g.box((0, -4, 11), (8, 4, 12), "plumage", part="body")
    # neck: long, the vivid cobalt-blue bare skin, the twin crimson wattles dangling from its front
    g.box((9, -2, 19), (12, 2, 28), "neck", part="neck")
    g.box((13, -1, 19), (13, -1, 22), "wattle", part="neck")
    g.joint("neck", pivot=(10.5, 0.5, 20), rotate=(0, -6, 0), parent="body")
    # head: blue, as wide as the neck, the tall dark keratin casque on top
    g.box((10, -3, 28), (15, 3, 32), "neck", part="head")
    g.box((10, -2, 33), (14, 2, 36), "casque", part="head")
    g.joint("head", pivot=(11, 0.5, 29), rotate=(3, -4, -14), parent="neck")
    # face, painted flat: fierce dark eyes on pale-blue skin, brows slanting down to the middle
    g.set(15, -2, 30, "plumage", part="head")
    g.set(15, -3, 31, "casque", part="head")
    g.set(15, -2, 32, "casque", part="head")
    # beak: straight and dark
    g.box((16, -1, 28), (18, 1, 29), "casque", part="beak")
    g.joint("beak", pivot=(16, 0.5, 28.5), parent="head")
    g.mirror()
    # the stride: the left foot stepping forward with its knee folding, the right leg pushing back
    g.joint("leg_l", pivot=(6, -2, 14), rotate=(0, -18, 0), parent="body")
    g.joint("shin_l", pivot=(6, -2, 9), rotate=(0, 22, 0), parent="leg_l")
    g.joint("leg_r", pivot=(6, 3, 14), rotate=(0, 12, 0), parent="body")
