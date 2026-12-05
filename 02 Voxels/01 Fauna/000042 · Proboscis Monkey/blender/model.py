"""000042 · Proboscis Monkey (Nasalis larvatus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, face, pants, belly, white, eye. Size: 34 x 11 x 20 voxels posed.
Personality: quirky and noble, proud river-bank sentinel of Borneo. Pose: on all four pale legs with the round
pot-belly hanging below, the front left hand forward, the cinnamon-capped head turned to the camera with the big
pendulous nose drooping over the mouth, the long white tail curving down behind. Expression: calm dark eyes with the
pupils to the inside under a level russet brow, a wry little smile half hidden under the nose, painted flat."""


def build(g):
    # body: the cinnamon back and shoulders, the pale grey hindquarters, the creamy pot-belly bulging below
    g.box((0, -4, 8), (13, 4, 14), "coat", part="body")
    g.paint((0, -4, 8), (4, 4, 14), "pants", of="body")
    g.box((4, -4, 6), (11, 4, 9), "belly", part="body")
    g.paint((11, -3, 9), (13, 3, 10), "belly", of="body")
    # legs: pale grey 3 x 3 pillars
    for name, x in (("leg_hl", 1), ("leg_fl", 10)):
        g.box((x, -4, 0), (x + 2, -2, 7), "pants", part=name)
        g.joint(name, pivot=(x + 1.5, -3, 8), parent="body")
    # head: the cinnamon cap, the pink face in front framed by buff cheek fur
    g.box((13, -4, 12), (18, 4, 19), "coat", part="head")
    g.paint((18, -3, 12), (18, 3, 16), "face", of="head")
    g.paint((17, -4, 12), (18, -4, 16), "belly", of="head")
    g.joint("head", pivot=(14, 0.5, 15), rotate=(3, 4, -14), parent="body")
    # face, painted flat: white eyes with the dark pupils to the inside, a level russet brow
    g.set(18, -3, 15, "white", part="head")
    g.set(18, -2, 15, "eye", part="head")
    g.box((18, -3, 16), (18, -2, 16), "coat", part="head")
    g.box((18, -1, 12), (18, 0, 12), "eye", part="head")
    # nose: the big pendulous nose hanging from the middle of the face over the mouth
    g.box((19, -1, 11), (21, 1, 14), "face", part="nose")
    g.paint((21, -1, 11), (21, 1, 11), "belly", of="nose")
    g.joint("nose", pivot=(19, 0.5, 14), rotate=(0, 10, 0), parent="head")
    # ears: small, hidden in the cheek fur
    g.box((15, -5, 15), (16, -5, 16), "belly", part="ear_l")
    g.joint("ear_l", pivot=(15.5, -4, 15), parent="head")
    # the long white tail, curving down behind
    g.box((-7, -1, 11), (-1, 1, 12), "pants", part="tail")
    g.joint("tail", pivot=(0, 0.5, 12), rotate=(0, -30, 8), parent="body")
    g.box((-13, -1, 11), (-8, 1, 12), "pants", part="tail_tip")
    g.joint("tail_tip", pivot=(-7.5, 0.5, 11.5), rotate=(0, 24, 6), parent="tail")
    g.mirror()
    # a slow step: the front left hand forward, the hind left back
    g.joint("leg_fl", pivot=(11.5, -3, 8), rotate=(0, -16, 0), parent="body")
    g.joint("leg_fr", pivot=(11.5, 4, 8), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 8), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 8), rotate=(0, -14, 0), parent="body")
