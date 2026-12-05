"""000035 · Meerkat (Suricata suricatta) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, stripe, mask, belly, white, eye. Size: 20 x 9 x 22 voxels posed.
Personality: vigilant and loyal, ever on lookout for the clan. Pose: the classic upright sentry (owner, 2026-11-22:
"it should be standing like the previous pose"): standing on the hind feet with the slender tail as the third leg of
the tripod, the body a single upright block (owner, 2026-11-22: "meerkat body should just single block") with the
thighs on its flanks, the short arms tucked against the belly, the head up on top and turned to the camera scanning
the sky. Expression:
wide alert eyes in their dark sun-glare patches, brows lifting to the middle, a small round mouth under the dark nose
at the tip of the long snout, painted flat."""


def build(g):
    # body: one upright block from the hips to the shoulders, the pale belly and chest in front, dark bands across the
    # lower back
    g.box((0, -3, 3), (6, 3, 15), "coat", part="body")
    g.paint((6, -2, 3), (6, 2, 15), "belly", of="body")
    for z in (5, 7, 9):
        g.paint((0, -3, z), (2, -3, z), "stripe", of="body")
        g.paint((0, -2, z), (0, 2, z), "stripe", of="body")
    # hind legs: the thigh a slab on each flank (one voxel inside the body, one showing), the long foot flat on the
    # ground, the dark toes
    g.box((1, -4, 2), (4, -3, 6), "coat", part="leg_hl")
    g.joint("leg_hl", pivot=(2.5, -3, 5), parent="body")
    g.box((1, -4, 0), (6, -3, 1), "coat", part="shin_hl")
    g.paint((6, -4, 0), (6, -3, 0), "mask", of="shin_hl")
    g.joint("shin_hl", pivot=(2.5, -3.5, 2), parent="leg_hl")
    # arms: short, tucked against the belly, the dark paws
    g.box((6, -2, 9), (7, -1, 12), "coat", part="arm_l")
    g.paint((7, -2, 9), (7, -1, 9), "mask", of="arm_l")
    g.joint("arm_l", pivot=(6.5, -1.5, 12.5), rotate=(0, -10, 0), parent="body")
    # head: on top of the body, a pale chin
    g.box((1, -3, 16), (6, 3, 20), "coat", part="head")
    g.paint((4, -3, 16), (6, 3, 16), "belly", of="head")
    g.joint("head", pivot=(3, 0.5, 16), rotate=(3, -8, -14), parent="body")
    # face, painted flat above the long snout: a white eye with its pupil to the inside, the dark sun-glare patch
    # under and beside it, brows lifting to the middle (alert)
    g.set(6, -3, 19, "white", part="head")
    g.set(6, -2, 19, "eye", part="head")
    g.box((6, -3, 17), (6, -3, 18), "mask", part="head")
    g.set(6, -3, 20, "stripe", part="head")
    # snout: long and tapering to a point, pale below, the dark nose on its tip, a small round mouth
    g.box((7, -2, 16), (9, 2, 18), "coat", part="snout")
    g.box((10, -1, 16), (11, 1, 17), "coat", part="snout")
    g.paint((7, -2, 16), (11, 2, 16), "belly", of="snout")
    g.paint((11, -1, 17), (11, 1, 17), "mask", of="snout")
    g.set(11, 0, 16, "mask", part="snout")
    g.joint("snout", pivot=(7, 0.5, 17), parent="head")
    # ears: tiny dark crescents on the back corners of the head (low on the sides they read as a second pair of eyes)
    g.box((2, -3, 21), (3, -3, 21), "mask", part="ear_l")
    g.joint("ear_l", pivot=(2.5, -2.5, 21), rotate=(10, 0, 0), parent="head")
    # the slender tail: the third leg of the tripod, from the base of the back down to the ground, the black tip
    g.box((-5, 0, 3), (-1, 0, 4), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 4), rotate=(0, -22, 8), parent="body")
    g.box((-8, 0, 3), (-6, 0, 4), "coat", part="tail_tip")
    g.paint((-8, 0, 3), (-8, 0, 4), "mask", of="tail_tip")
    g.joint("tail_tip", pivot=(-5.5, 0.5, 3.5), rotate=(0, -6, 0), parent="tail")
    g.mirror()
    # on watch: the right arm a little lower, the right ear turned back
    g.joint("arm_r", pivot=(6.5, 2.5, 12.5), rotate=(0, 4, 0), parent="body")
    g.joint("ear_r", pivot=(2.5, 3.5, 21), rotate=(-14, 10, 0), parent="head")
