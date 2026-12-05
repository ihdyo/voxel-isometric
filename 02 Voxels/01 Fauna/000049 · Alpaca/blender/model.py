"""000049 · Alpaca (Vicugna pacos) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: fleece, shade, face, nose, white, eye. Size: 24 x 13 x 35 voxels posed.
Personality: sweet-natured and fluffy, bouncing gently across Andean meadows. Pose: a light, bouncy step on fluffy legs
with knees, the front left foot forward, the cloud-like body and the thick woolly neck, the head turned to the camera
with its topknot puff, the short spear ears up, the fluffy stub tail up. Expression: big soulful dark eyes with a
white glint peeking out of the wool, a sweet little smile under the dark nose on the beige muzzle, painted flat."""


def build(g):
    # body: a big cloud of fleece, warm cream shading underneath
    g.box((0, -6, 9), (13, 6, 18), "fleece", part="body")
    g.paint((1, -5, 9), (12, 5, 9), "shade", of="body")
    g.paint((0, -6, 9), (13, -6, 10), "shade", of="body")
    # legs: fluffy 4 x 4, an upper leg and a shin each, dark toes
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 9)):
        g.box((x, -6, 5), (x + 3, -3, 8), "fleece", part=leg)
        g.box((x, -6, 0), (x + 3, -3, 4), "fleece", part=shin)
        g.paint((x, -6, 0), (x + 3, -3, 0), "nose", of=shin)
        g.joint(leg, pivot=(x + 2, -4.5, 9), parent="body")
        g.joint(shin, pivot=(x + 2, -4.5, 5), parent=leg)
    # neck: thick and woolly
    g.box((10, -4, 17), (15, 4, 25), "fleece", part="neck")
    g.paint((15, -3, 17), (15, 3, 20), "shade", of="neck")
    g.joint("neck", pivot=(12.5, 0.5, 18), rotate=(0, -4, 0), parent="body")
    # head: wool all round, the topknot puff on the crown, the beige face in front
    g.box((12, -4, 24), (18, 4, 29), "fleece", part="head")
    g.box((12, -3, 30), (16, 3, 32), "fleece", part="head")
    g.paint((18, -3, 24), (18, 3, 28), "face", of="head")
    g.joint("head", pivot=(13, 0.5, 25), rotate=(3, 4, -14), parent="neck")
    # face, painted flat: big dark eyes with a white glint on the top inner corner
    g.box((18, -3, 27), (18, -2, 28), "eye", part="head")
    g.set(18, -2, 28, "white", part="head")
    # muzzle: beige, the dark cleft nose on its top front edge, a sweet little smile
    g.box((19, -2, 24), (21, 2, 26), "face", part="muzzle")
    g.paint((21, -1, 26), (21, 1, 26), "nose", of="muzzle")
    g.set(21, 0, 25, "nose", part="muzzle")
    g.box((21, -1, 24), (21, 1, 24), "nose", part="muzzle")
    g.joint("muzzle", pivot=(19, 0.5, 25), parent="head")
    # ears: short, straight spear ears, beige inside
    g.box((14, -4, 30), (15, -4, 33), "fleece", part="ear_l")
    g.paint((15, -4, 31), (15, -4, 32), "face", of="ear_l")
    g.joint("ear_l", pivot=(14.5, -3.5, 30), rotate=(8, 0, 0), parent="head")
    # the fluffy stub tail, up
    g.box((-2, -1, 15), (-1, 1, 17), "fleece", part="tail")
    g.joint("tail", pivot=(0, 0.5, 16), rotate=(0, 24, 0), parent="body")
    g.mirror()
    # a bouncy step: the front left foot forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(11, -4.5, 9), rotate=(0, -16, 0), parent="body")
    g.joint("shin_fl", pivot=(11, -4.5, 5), rotate=(0, 22, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(11, 5.5, 9), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -4.5, 9), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -4.5, 5), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 5.5, 9), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(14.5, 4.5, 30), rotate=(-14, 4, 0), parent="head")
