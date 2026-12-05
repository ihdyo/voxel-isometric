"""000043 · Spectral Tarsier (Tarsius tarsier) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, ear, belly, finger, white, eye, pupil. Size: 21 x 14 x 19 voxels posed.
Personality: wide-eyed and spring-loaded, tiny nocturnal acrobat of Sulawesi. Pose: crouched on all fours and ready to
leap: the long hind legs folded at the flanks over their long feet, the thin arms in front, the huge round head
turned to the camera, the big ears spread, the thin tufted tail held up behind. Expression: enormous golden eyes with
big dark pupils and a white glint, a tiny surprised mouth, painted flat."""


def build(g):
    # body: a small round box, the pale belly
    g.box((0, -3, 3), (5, 3, 8), "coat", part="body")
    g.paint((1, -2, 3), (5, 2, 3), "belly", of="body")
    g.paint((5, -2, 3), (5, 2, 6), "belly", of="body")
    # hind legs: the long thigh a slab on each flank (one voxel inside the body, one showing), hinged inside the body;
    # the long foot lying along the ground, hinged at the heel, the pad-tipped toes in front
    g.box((0, -4, 2), (3, -3, 7), "coat", part="leg_hl")
    g.joint("leg_hl", pivot=(2, -3, 6), parent="body")
    g.box((-1, -4, 0), (4, -3, 1), "coat", part="shin_hl")
    g.paint((4, -4, 0), (4, -3, 1), "finger", of="shin_hl")
    g.joint("shin_hl", pivot=(0, -3.5, 2), parent="leg_hl")
    # front legs: thin arms with long pink fingers
    g.box((5, -3, 0), (6, -2, 2), "coat", part="leg_fl")
    g.paint((5, -3, 0), (6, -2, 0), "finger", of="leg_fl")
    g.joint("leg_fl", pivot=(5.5, -2.5, 3), parent="body")
    # head: huge and round, wider than the body
    g.box((4, -5, 7), (10, 5, 13), "coat", part="head")
    g.paint((9, -5, 7), (10, 5, 7), "belly", of="head")
    g.joint("head", pivot=(5, 0.5, 9), rotate=(3, -6, -14), parent="body")
    # face, painted flat: the enormous golden eyes, three by three, a big dark pupil and a white glint in each
    g.box((10, -4, 9), (10, -2, 11), "eye", part="head")
    g.box((10, -3, 9), (10, -2, 10), "pupil", part="head")
    g.set(10, -3, 11, "white", part="head")
    g.set(10, 0, 8, "pupil", part="head")
    g.set(10, 0, 9, "finger", part="head")
    # ears: big thin membranous ears, spread
    g.box((6, -5, 14), (7, -3, 17), "ear", part="ear_l")
    g.paint((7, -4, 15), (7, -4, 16), "finger", of="ear_l")
    g.joint("ear_l", pivot=(6.5, -4, 14), rotate=(20, 0, 0), parent="head")
    # the thin naked tail and its furry tuft, held up behind
    g.box((-6, 0, 4), (-1, 0, 4), "finger", part="tail")
    g.joint("tail", pivot=(0, 0.5, 4.5), rotate=(0, 26, 10), parent="body")
    g.box((-9, -1, 3), (-7, 1, 5), "coat", part="tail_tip")
    g.joint("tail_tip", pivot=(-6.5, 0.5, 4), rotate=(0, 14, 0), parent="tail")
    g.mirror()
    # ready to spring: the left arm reaching, the left ear back a little
    g.joint("leg_fl", pivot=(5.5, -2.5, 3), rotate=(0, -20, 0), parent="body")
    g.joint("ear_r", pivot=(6.5, 5, 14), rotate=(-26, 8, 0), parent="head")
