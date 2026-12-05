"""000039 · Western Gorilla (Gorilla gorilla) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, silver, skin, chest, white, eye. Size: 27 x 25 x 35 voxels posed.
Personality: dignified and protective, calm guardian of the forest family. Pose: a powerful knuckle walk: the massive
shoulders hunched forward over the thick arms (the front legs, an elbow each), the left hand stepping forward, the
short sturdy legs under the silver saddle, the crested head turned to the camera. Expression: calm dark eyes with the
pupils to the inside under the heavy brow ridge, wide nostrils, a firm closed mouth, painted flat."""


def build(g):
    # body: the hips under the broad silver saddle
    g.box((0, -7, 8), (10, 7, 18), "coat", part="body")
    g.paint((0, -7, 13), (10, 7, 18), "silver", of="body")
    g.paint((0, -6, 8), (0, 6, 18), "silver", of="body")
    # torso: the massive shoulders and chest, hinged at the waist, the bare charcoal chest in front
    g.box((9, -8, 10), (19, 8, 25), "coat", part="torso")
    g.paint((9, -7, 20), (11, 7, 25), "silver", of="torso")
    g.paint((19, -6, 12), (19, 6, 22), "chest", of="torso")
    g.joint("torso", pivot=(9.5, 0.5, 14), rotate=(0, -6, 0), parent="body")
    # the short sturdy legs, dark feet
    g.box((1, -7, 0), (5, -3, 7), "coat", part="leg_hl")
    g.paint((1, -7, 0), (5, -3, 1), "skin", of="leg_hl")
    g.joint("leg_hl", pivot=(3, -5, 8), parent="body")
    # the thick arms: the upper arm and the forearm on its knuckles
    g.box((14, -12, 12), (18, -9, 22), "coat", part="leg_fl")
    g.box((14, -12, 0), (18, -9, 11), "coat", part="shin_fl")
    g.paint((14, -12, 0), (18, -9, 1), "skin", of="shin_fl")
    g.joint("leg_fl", pivot=(16, -9.5, 22), parent="torso")
    g.joint("shin_fl", pivot=(16, -10.5, 12), parent="leg_fl")
    # head: a box on the front of the shoulders, the tall sagittal crest on top, the dark face plate, the heavy
    # brow ridge a voxel proud
    g.box((17, -6, 22), (24, 6, 30), "coat", part="head")
    g.box((18, -2, 31), (22, 2, 33), "coat", part="head")
    g.paint((24, -5, 22), (24, 5, 28), "skin", of="head")
    g.box((25, -5, 27), (25, 5, 28), "skin", part="head")
    g.joint("head", pivot=(18, 0.5, 25), rotate=(3, 6, -14), parent="torso")
    # face, painted flat: white eyes with the dark pupils to the inside, under the brow ridge
    g.box((24, -3, 25), (24, -3, 26), "white", part="head")
    g.box((24, -2, 25), (24, -2, 26), "eye", part="head")
    # muzzle: the broad dark muzzle, the wide nostrils on top, a firm mouth line
    g.box((25, -3, 22), (26, 3, 24), "skin", part="muzzle")
    g.box((26, -2, 24), (26, -1, 24), "coat", part="muzzle")
    g.box((26, -2, 22), (26, 2, 22), "coat", part="muzzle")
    g.joint("muzzle", pivot=(25, 0.5, 23), parent="head")
    g.mirror()
    # the knuckle walk: the left hand stepping forward, the right arm planted back, the hips settled
    g.joint("leg_fl", pivot=(16, -9.5, 22), rotate=(0, -16, 0), parent="torso")
    g.joint("shin_fl", pivot=(16, -10.5, 12), rotate=(0, 12, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(16, 10.5, 22), rotate=(0, 10, 0), parent="torso")
    g.joint("leg_hl", pivot=(3, -5, 8), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 6, 8), rotate=(0, -10, 0), parent="body")
