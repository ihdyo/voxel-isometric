"""000033 · Raccoon (Procyon lotor) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, mask, trim, dark, white, eye. Size: 30 x 13 x 16 voxels posed.
Personality: clever and inquisitive, always inspecting things with nimble paws. Pose: a humped woodland amble, the hips
higher than the shoulders, the front left paw lifted to feel ahead, the masked head low and turned to the camera,
the ringed bushy tail held out behind. Expression: bright eyes set in the black bandit mask with white brows above,
one brow raised (sly), a crooked smirk on the white muzzle, painted flat."""


def build(g):
    # body: one box, the hips raised a voxel (the humped back), a darker stripe down the spine
    g.box((0, -4, 4), (11, 4, 10), "coat", part="body")
    g.box((1, -4, 11), (7, 4, 11), "coat", part="body")
    g.paint((1, -1, 11), (7, 1, 11), "dark", of="body")
    g.paint((8, -1, 10), (10, 1, 10), "dark", of="body")
    g.paint((1, -3, 4), (10, 3, 4), "trim", of="body")
    # legs: 3 x 3 pillars, the nimble dark paws
    for name, x in (("leg_hl", 1), ("leg_fl", 8)):
        g.box((x, -4, 0), (x + 2, -2, 3), "coat", part=name)
        g.paint((x, -4, 0), (x + 2, -2, 1), "dark", of=name)
        g.joint(name, pivot=(x + 1.5, -3, 4), parent="body")
    # head: a big box, wider than the body
    g.box((11, -5, 6), (17, 5, 12), "coat", part="head")
    g.joint("head", pivot=(12, 0.5, 9), rotate=(3, 6, -14), parent="body")
    # face, painted flat: the black bandit mask across the eyes, a white eye with its dark pupil to the inside in it,
    # white brows over the mask
    g.box((17, -5, 8), (17, -1, 10), "mask", part="head")
    g.box((17, -4, 9), (17, -4, 10), "white", part="head")
    g.box((17, -3, 9), (17, -3, 10), "eye", part="head")
    g.box((17, -4, 11), (17, -2, 11), "trim", part="head")
    g.paint((15, -5, 8), (16, -5, 10), "mask", of="head")
    # muzzle: white, the black nose on its top front edge, a crooked smirk
    g.box((18, -2, 6), (19, 2, 8), "trim", part="muzzle")
    g.paint((19, -1, 8), (19, 1, 8), "mask", of="muzzle")
    g.box((19, -1, 6), (19, 0, 6), "dark", part="muzzle")
    g.joint("muzzle", pivot=(18, 0.5, 7), parent="head")
    # ears: rounded, rimmed in white
    g.box((12, -5, 13), (13, -4, 14), "coat", part="ear_l")
    g.paint((12, -5, 14), (13, -4, 14), "trim", of="ear_l")
    g.joint("ear_l", pivot=(12.5, -4, 13), rotate=(10, 0, 0), parent="head")
    # the bushy tail: two blocks with black rings, a black tip
    g.box((-5, -2, 6), (-1, 2, 9), "coat", part="tail")
    for x in (-2, -4):
        g.paint((x, -2, 6), (x, 2, 9), "mask", of="tail")
    g.joint("tail", pivot=(0, 0.5, 8), rotate=(0, 6, 12), parent="body")
    g.box((-9, -2, 6), (-6, 2, 9), "coat", part="tail_tip")
    for x in (-7, -9):
        g.paint((x, -2, 6), (x, 2, 9), "mask", of="tail_tip")
    g.joint("tail_tip", pivot=(-5.5, 0.5, 7.5), rotate=(0, 10, 8), parent="tail")
    g.mirror()
    # sly and lopsided: the right brow a voxel higher, the smirk rising on one side
    g.box((17, 2, 11), (17, 4, 11), "coat", part="head")
    g.box((17, 2, 12), (17, 4, 12), "trim", part="head")
    g.set(19, 1, 7, "dark", part="muzzle")
    # the amble: the front left paw lifted to feel ahead, the hind left back
    g.joint("leg_fl", pivot=(9.5, -3, 4), rotate=(0, -26, 0), parent="body")
    g.joint("leg_fr", pivot=(9.5, 4, 4), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 4), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 4), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(12.5, 5, 13), rotate=(-14, 8, 0), parent="head")
