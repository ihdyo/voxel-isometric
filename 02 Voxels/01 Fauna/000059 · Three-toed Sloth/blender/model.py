"""000059 · Three-toed Sloth (Bradypus variegatus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, face, stripe, claw, eye. Size: 22 x 15 x 19 voxels posed.
Personality: blissfully unhurried, smiling zen master of the treetops. Pose: a slow crawl on all fours (the
collection's rule): the long arms reaching forward (the front legs, an elbow each), the left one stretched out with its
three hooked claws curling in, the short hind legs, the round head turned to the camera. Expression: the permanent
gentle smile and the dark bandit-mask stripes running out from the button eyes on the pale cream face, painted flat."""


def build(g):
    # body: a shaggy round box
    g.box((0, -5, 6), (12, 5, 13), "coat", part="body")
    g.paint((0, -5, 6), (12, -5, 7), "face", of="body")
    # the long arms: the upper arm and the forearm, three long curved claws hooked forward
    g.box((10, -7, 6), (12, -6, 12), "coat", part="leg_fl")
    g.joint("leg_fl", pivot=(11, -5.5, 12), parent="body")
    g.box((10, -7, 1), (12, -6, 5), "coat", part="shin_fl")
    g.box((13, -7, 1), (13, -6, 2), "claw", part="shin_fl")
    g.box((14, -7, 0), (14, -6, 0), "claw", part="shin_fl")
    g.box((12, -7, 0), (13, -6, 0), "claw", part="shin_fl")
    g.joint("shin_fl", pivot=(11, -6.5, 6), parent="leg_fl")
    # the short hind legs, claws curling under
    g.box((1, -5, 0), (3, -3, 5), "coat", part="leg_hl")
    g.box((4, -5, 0), (4, -3, 0), "claw", part="leg_hl")
    g.joint("leg_hl", pivot=(2, -4, 6), parent="body")
    # head: round, no visible ears, the pale cream face in front
    g.box((12, -5, 10), (18, 5, 17), "coat", part="head")
    g.paint((18, -4, 11), (18, 4, 16), "face", of="head")
    g.joint("head", pivot=(13, 0.5, 13), rotate=(4, 4, -14), parent="body")
    # face, painted flat: the dark mask stripes running out from the button eyes, the dark nose and the permanent
    # gentle smile
    g.box((18, -5, 14), (18, -2, 14), "stripe", part="head")
    g.box((16, -5, 14), (17, -5, 14), "stripe", part="head")
    g.set(18, -2, 14, "eye", part="head")
    g.set(18, 0, 13, "eye", part="head")
    g.box((18, -1, 11), (18, 1, 11), "stripe", part="head")
    g.set(18, -2, 12, "stripe", part="head")
    # the tiny stub tail
    g.box((-1, 0, 10), (-1, 0, 11), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 11), rotate=(0, -10, 0), parent="body")
    g.mirror()
    g.set(18, 2, 12, "stripe", part="head")
    # the slow crawl: the left arm stretched forward with its claws hooking in, the right arm planted back
    g.joint("leg_fl", pivot=(11, -5.5, 12), rotate=(0, -20, 0), parent="body")
    g.joint("shin_fl", pivot=(11, -6.5, 6), rotate=(0, 16, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(11, 6.5, 12), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2, -4, 6), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hr", pivot=(2, 5, 6), rotate=(0, -10, 0), parent="body")
