"""000070 · Secretarybird (Sagittarius serpentarius) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: plumage, legging, face, crest, leg. Size: 28 x 11 x 36 voxels posed.
Personality: poised and fearless, martial-arts aristocrat of the savanna. Pose: a high-stepping stride on the extremely
long stilt legs with their black feathered thighs, the left foot lifted high with its knee folding, the wings tucked,
the head turned to the camera with the crown of black-tipped quills fanned behind it, the two long central tail
feathers trailing. Expression: keen dark eyes with long lashes in the vivid orange-red face, a confident brow,
painted flat."""


def build(g):
    # legs, both the same: the black feathered thigh, the long pale shin hinged at the knee, a long-toed foot
    for side, y in (("l", -2), ("r", 2)):
        g.box((5, y - 1 if y < 0 else y, 11), (6, y if y < 0 else y + 1, 16), "legging", part=f"leg_{side}")
        g.joint(f"leg_{side}", pivot=(5.5, y + 0.5, 17), parent="body")
        g.box((5, y, 2), (5, y, 10), "leg", part=f"shin_{side}")
        g.joint(f"shin_{side}", pivot=(5.5, y + 0.5, 11), parent=f"leg_{side}")
        g.box((4, y, 0), (7, y, 1), "leg", part=f"foot_{side}")
        g.joint(f"foot_{side}", pivot=(5.5, y + 0.5, 2), parent=f"shin_{side}")
    # body: silver-grey
    g.box((0, -4, 17), (10, 4, 24), "plumage", part="body")
    # wings: tucked along the flanks, the black flight feathers at the back
    g.box((-1, -5, 18), (9, -5, 24), "plumage", part="wing_l")
    g.paint((-1, -5, 18), (2, -5, 24), "legging", of="wing_l")
    g.joint("wing_l", pivot=(8, -4.5, 24), parent="body")
    # the long central tail feathers, black-banded, trailing
    g.box((-7, -1, 18), (-1, 1, 19), "plumage", part="tail")
    g.paint((-5, -1, 18), (-5, 1, 19), "legging", of="tail")
    g.joint("tail", pivot=(0, 0.5, 18.5), rotate=(0, -14, 0), parent="body")
    g.box((-13, 0, 18), (-8, 0, 18), "plumage", part="tail_tip")
    g.set(-13, 0, 18, "legging", part="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 18.5), rotate=(0, -6, 0), parent="tail")
    # neck: slim, silver-grey
    g.box((8, -1, 24), (10, 1, 27), "plumage", part="neck")
    g.joint("neck", pivot=(9, 0.5, 24.5), rotate=(0, -6, 0), parent="body")
    # head: the vivid bare orange-red face, the crown of long quills fanned behind, black-tipped
    g.box((8, -2, 27), (13, 2, 31), "plumage", part="head")
    g.paint((11, -2, 28), (13, 2, 30), "face", of="head")
    for x, y, top in ((8, -2, 33), (7, -1, 34), (7, 0, 35), (8, 1, 33)):
        g.box((x, y, 31), (x, y, top - 1), "plumage", part="head")
        g.set(x, y, top, "crest", part="head")
    g.joint("head", pivot=(9, 0.5, 27.5), rotate=(3, -4, -14), parent="neck")
    # face, painted flat: keen dark eyes with long lashes in the orange face, a confident brow
    g.set(13, -1, 29, "crest", part="head")
    g.set(13, -2, 30, "crest", part="head")
    g.set(12, -2, 30, "crest", part="head")
    # beak: short and hooked, pale
    g.box((14, -1, 28), (15, 1, 29), "leg", part="beak")
    g.set(15, 0, 27, "leg", part="beak")
    g.joint("beak", pivot=(14, 0.5, 28.5), parent="head")
    g.mirror()
    # the high step: the left foot lifted high with its knee folding, the right leg pushing back
    g.joint("leg_l", pivot=(5.5, -1.5, 17), rotate=(0, -26, 0), parent="body")
    g.joint("shin_l", pivot=(5.5, -1.5, 11), rotate=(0, 36, 0), parent="leg_l")
    g.joint("foot_l", pivot=(5.5, -1.5, 2), rotate=(0, -6, 0), parent="shin_l")
    g.joint("leg_r", pivot=(5.5, 2.5, 17), rotate=(0, 10, 0), parent="body")
