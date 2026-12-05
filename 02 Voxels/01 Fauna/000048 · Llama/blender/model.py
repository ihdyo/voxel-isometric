"""000048 · Llama (Lama glama) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, patch, face, pad, white, eye. Size: 26 x 12 x 37 voxels posed.
Personality: proud and composed, steady-footed pack companion of the high Andes. Pose: an upright, confident stride on
long legs with knees, the front left foot forward with its knee folding, the level back, the tall woolly neck held
straight, the head turned to the camera, the curved banana ears perked and leaning in, the short tail up. Expression:
large dark eyes with the pupils to the inside under a level chestnut brow (composed), a little smile on the dark
muzzle, painted flat."""


def build(g):
    # body: woolly cream, a big chestnut saddle patch over the back and down the flank
    g.box((0, -5, 12), (15, 5, 19), "coat", part="body")
    g.paint((3, -5, 15), (10, -5, 19), "patch", of="body")
    g.paint((3, -5, 19), (10, 5, 19), "patch", of="body")
    # legs: woolly upper legs and slim dark shins with knees, leathery pads
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 12)):
        g.box((x, -5, 6), (x + 2, -3, 11), "coat", part=leg)
        g.box((x, -5, 0), (x + 2, -3, 5), "face", part=shin)
        g.paint((x, -5, 0), (x + 2, -3, 0), "pad", of=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 12), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 6), parent=leg)
    # neck: tall, straight and woolly, a chestnut patch down its front
    g.box((12, -3, 18), (16, 3, 28), "coat", part="neck")
    g.paint((16, -2, 20), (16, 2, 24), "patch", of="neck")
    g.joint("neck", pivot=(14, 0.5, 19), rotate=(0, -2, 0), parent="body")
    # head: a cream box on the neck
    g.box((13, -4, 27), (20, 4, 32), "coat", part="head")
    g.joint("head", pivot=(14, 0.5, 28), rotate=(3, 2, -14), parent="neck")
    # face, painted flat: white eyes with the dark pupils to the inside, a level chestnut brow (composed)
    g.box((20, -3, 30), (20, -3, 31), "white", part="head")
    g.box((20, -2, 30), (20, -2, 31), "eye", part="head")
    g.box((20, -3, 32), (20, -2, 32), "patch", part="head")
    # muzzle: short-haired dark grey, the split lip, a little smile
    g.box((21, -2, 27), (23, 2, 29), "face", part="muzzle")
    g.paint((23, -1, 29), (23, 1, 29), "eye", of="muzzle")
    g.box((23, -1, 27), (23, 1, 27), "eye", part="muzzle")
    g.set(23, -2, 28, "eye", part="muzzle")
    g.joint("muzzle", pivot=(21, 0.5, 28), parent="head")
    # the curved banana ears, tips leaning in
    g.box((15, -3, 33), (16, -2, 35), "coat", part="ear_l")
    g.box((15, -2, 36), (16, -1, 36), "coat", part="ear_l")
    g.paint((16, -3, 33), (16, -3, 34), "patch", of="ear_l")
    g.joint("ear_l", pivot=(15.5, -2, 33), rotate=(4, -4, 0), parent="head")
    # the short tail, up
    g.box((-2, -1, 16), (-1, 1, 18), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 17), rotate=(0, 22, 0), parent="body")
    g.mirror()
    g.set(23, 2, 28, "eye", part="muzzle")
    # the confident stride: the front left foot forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(13.5, -4, 12), rotate=(0, -16, 0), parent="body")
    g.joint("shin_fl", pivot=(13.5, -4, 6), rotate=(0, 24, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(13.5, 5, 12), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -4, 12), rotate=(0, 14, 0), parent="body")
    g.joint("shin_hl", pivot=(2.5, -4, 6), rotate=(0, -10, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(2.5, 5, 12), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(15.5, 3, 33), rotate=(-10, 6, 0), parent="head")
