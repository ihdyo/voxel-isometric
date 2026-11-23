"""000055 · Red Kangaroo (Osphranter rufus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, belly, muzzle, claw, white, eye. Size: 28 x 15 x 37 voxels posed.
Personality: energetic and alert, spring-loaded sprinter of the red centre. Pose: upright and poised on the long hind
feet and the heavy tail, the body in two sections (owner, 2026-11-22: "the kangaroo body should separated from upper
and bottom body while the upper body smaller"): the big lower body with the thighs on its flanks, the smaller upper
body leaning a little forward with the short forepaws held up near the chest (the left one higher), the head turned to
the camera, the tall pointed ears perked (one swivelled back). Expression: bright curious eyes with the pupils to the
inside under brows lifting to the middle, a small smile under the twitching dark nose, painted flat."""


def build(g):
    # body: the big lower body (the hips and belly), the pale cream belly in front
    g.box((0, -5, 6), (9, 5, 15), "coat", part="body")
    g.paint((9, -4, 6), (9, 4, 15), "belly", of="body")
    g.paint((6, -5, 6), (9, -5, 12), "belly", of="body")
    # torso: the smaller upper body (the chest and shoulders), hinged at the waist, leaning a little forward
    g.box((2, -4, 16), (8, 4, 24), "coat", part="torso")
    g.paint((8, -3, 16), (8, 3, 23), "belly", of="torso")
    g.joint("torso", pivot=(5, 0.5, 15.5), rotate=(0, 6, 0), parent="body")
    # hind legs: the huge thigh a slab on each flank of the lower body (one voxel inside it, two showing), hinged
    # inside; the shank and the long narrow foot on the ground, dark claws at the toes
    g.box((0, -7, 5), (7, -5, 13), "coat", part="leg_hl")
    g.joint("leg_hl", pivot=(4, -5, 11), parent="body")
    g.box((1, -7, 2), (3, -5, 4), "coat", part="shin_hl")
    g.box((0, -7, 0), (10, -5, 1), "coat", part="shin_hl")
    g.paint((10, -7, 0), (10, -5, 1), "claw", of="shin_hl")
    g.joint("shin_hl", pivot=(2, -6, 5), parent="leg_hl")
    # forepaws: short, on the upper body, held up near the chest
    g.box((9, -4, 17), (10, -3, 21), "coat", part="leg_fl")
    g.paint((10, -4, 17), (10, -3, 17), "claw", of="leg_fl")
    g.joint("leg_fl", pivot=(8.5, -3.5, 21), parent="torso")
    # head: a big box on top of the upper body, the pale grey muzzle stripe
    g.box((3, -4, 25), (10, 4, 31), "coat", part="head")
    g.joint("head", pivot=(4, 0.5, 26), rotate=(3, -4, -14), parent="torso")
    # face, painted flat: white eyes with the dark pupils to the inside, brows lifting to the middle (curious)
    g.box((10, -3, 28), (10, -3, 29), "white", part="head")
    g.box((10, -2, 28), (10, -2, 29), "eye", part="head")
    g.set(10, -3, 30, "claw", part="head")
    g.box((10, -2, 31), (10, -1, 31), "claw", part="head")
    # muzzle: pale grey, the dark nose on its top front edge, a small smile
    g.box((11, -2, 25), (13, 2, 27), "muzzle", part="muzzle")
    g.paint((13, -1, 27), (13, 1, 27), "claw", of="muzzle")
    g.box((13, -1, 25), (13, 1, 25), "claw", part="muzzle")
    g.joint("muzzle", pivot=(11, 0.5, 26), parent="head")
    # the tall pointed ears, pale inside
    g.box((5, -4, 32), (6, -3, 36), "coat", part="ear_l")
    g.paint((6, -4, 33), (6, -4, 35), "muzzle", of="ear_l")
    g.joint("ear_l", pivot=(5.5, -3, 32), rotate=(6, -4, 0), parent="head")
    # the thick muscular tail: from the base of the lower body down to the ground behind
    g.box((-7, -2, 6), (-1, 2, 10), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 8), rotate=(0, -18, 0), parent="body")
    g.box((-13, -1, 6), (-8, 1, 8), "coat", part="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 7), rotate=(0, -14, 0), parent="tail")
    g.mirror()
    # poised: the left forepaw higher, the right ear swivelled back
    g.joint("leg_fl", pivot=(8.5, -3.5, 21), rotate=(0, -30, 0), parent="torso")
    g.joint("leg_fr", pivot=(8.5, 4.5, 21), rotate=(0, -12, 0), parent="torso")
    g.joint("ear_r", pivot=(5.5, 4, 32), rotate=(-12, 14, 0), parent="head")
