"""000083 · King Cobra (Ophiophagus hannah) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: scales, band, hood, belly, tongue, eye. Size: 44 x 16 x 32 voxels posed.
Personality: regal and intimidating, the sovereign of forest snakes. Pose: coiled in a sturdy three-tier coil, the
upper body reared straight up from the middle of it with the hood flared wide and turned to the front (golden, rimmed
in black, the pale throat down its middle), the big plated head on top turned to the camera and bent a little down,
the forked red tongue flicking out, the long banded tail trailing out of the coil behind. Expression: piercing eyes
(pale with a dark pupil to the inside) under a heavy dark brow, a stern mouth line, painted flat."""


def build(g):
    # body: the coil, three tiers getting smaller, the snake's pale bands wrapped across each tier
    g.box((0, -7, 0), (14, 7, 2), "scales", part="body")
    g.carve((3, -4, 0), (11, 4, 2))
    g.box((2, -5, 3), (12, 5, 5), "scales", part="body")
    g.carve((5, -2, 3), (9, 2, 5))
    g.box((4, -3, 6), (10, 3, 7), "scales", part="body")
    for x in (2, 6, 10):
        g.paint((x, -7, 0), (x, -5, 2), "band", of="body")
    for y in (-4, -1):
        g.paint((0, y, 0), (2, y, 2), "band", of="body")
        g.paint((12, y, 0), (14, y, 2), "band", of="body")
    for x in (4, 8):
        g.paint((x, -5, 3), (x, -3, 5), "band", of="body")
    g.paint((2, -2, 3), (4, -2, 5), "band", of="body")
    g.paint((10, -2, 3), (12, -2, 5), "band", of="body")
    g.paint((6, -3, 6), (6, 3, 7), "band", of="body")
    # neck: the upper body reared straight up from the middle of the coil, pale bands round its back and sides, the
    # pale cream throat down its front; the hood flared wide behind the throat, golden in front, rimmed in black
    g.box((8, -2, 6), (11, 2, 27), "scales", part="neck")
    for z in (9, 13):
        g.paint((8, -2, z), (10, 2, z), "band", of="neck")
    g.paint((11, -1, 7), (11, 1, 26), "belly", of="neck")
    g.box((9, -6, 16), (10, 6, 25), "scales", part="neck")
    g.paint((10, -5, 17), (10, 5, 24), "hood", of="neck")
    g.paint((10, -1, 17), (10, 1, 24), "belly", of="neck")
    g.joint("neck", pivot=(9.5, 0.5, 6.5), rotate=(0, -4, 0), parent="body")
    # head: big and plated, on top of the neck, bent a little down, the pale chin
    g.box((8, -3, 27), (15, 3, 31), "scales", part="head")
    g.paint((12, -3, 27), (15, 3, 27), "belly", of="head")
    g.paint((10, -2, 31), (11, 2, 31), "band", of="head")
    g.joint("head", pivot=(9, 0.5, 27.5), rotate=(3, 10, -14), parent="neck")
    # face, painted flat: piercing eyes (pale with the dark pupil to the inside), a heavy dark brow, a stern mouth
    g.set(15, -3, 30, "belly", part="head")
    g.set(15, -2, 30, "eye", part="head")
    g.box((15, -3, 31), (15, -1, 31), "eye", part="head")
    g.box((15, -2, 28), (15, 2, 28), "eye", part="head")
    # tongue: forked and red, flicking out
    g.box((16, 0, 28), (17, 0, 28), "tongue", part="tongue")
    g.box((17, -1, 28), (18, -1, 28), "tongue", part="tongue")
    g.joint("tongue", pivot=(16, 0.5, 28.5), rotate=(0, 8, 0), parent="head")
    g.mirror()
    g.box((17, 1, 28), (18, 1, 28), "tongue", part="tongue")
    # the tail: out of the bottom tier on the left side only (set after the mirror), banded, trailing behind
    g.box((-12, -7, 0), (-1, -5, 1), "scales", part="tail")
    for x in (-3, -7, -11):
        g.paint((x, -7, 0), (x, -5, 1), "band", of="tail")
    g.joint("tail", pivot=(0, -5.5, 1), rotate=(0, 0, 6), parent="body")
    g.box((-26, -6, 0), (-13, -5, 0), "scales", part="tail_tip")
    for x in (-15, -19, -23):
        g.paint((x, -6, 0), (x, -5, 0), "band", of="tail_tip")
    g.joint("tail_tip", pivot=(-12.5, -5.5, 0.5), rotate=(0, 0, -10), parent="tail")
