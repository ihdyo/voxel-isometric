"""000038 · Bornean Orangutan (Pongo pygmaeus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, skin, beard, shade, white, eye. Size: 23 x 23 x 31 voxels posed.
Personality: gentle and thoughtful, red-haired sage of Borneo's treetops. Pose: on all four, knuckle-supported: the
extra-long arms (the front legs, an elbow each) planted wide and long, the short legs under the hips, the shoulders
high, the left hand reaching forward, the flanged head turned to the camera. Expression: kind dark eyes with the
pupils to the inside under brows lifting gently to the middle, a soft smile, the broad cheek pads framing the dark
face and the copper beard below, painted flat."""


def build(g):
    # body: the hips, low; the torso: the barrel chest and high shoulders, hinged at the waist
    g.box((0, -6, 8), (8, 6, 16), "coat", part="body")
    g.paint((0, -6, 8), (8, -6, 9), "shade", of="body")
    g.box((7, -7, 10), (15, 7, 23), "coat", part="torso")
    g.paint((15, -5, 11), (15, 5, 18), "skin", of="torso")
    g.paint((7, -7, 10), (15, -7, 12), "shade", of="torso")
    g.box((9, -8, 18), (14, -8, 22), "beard", part="torso")
    g.joint("torso", pivot=(7.5, 0.5, 13), rotate=(0, -6, 0), parent="body")
    # the short legs under the hips, dark feet
    g.box((1, -6, 0), (4, -3, 7), "coat", part="leg_hl")
    g.paint((1, -6, 0), (4, -3, 1), "skin", of="leg_hl")
    g.joint("leg_hl", pivot=(2.5, -4.5, 8), parent="body")
    # the extra-long arms: the upper arm with a shaggy fringe and the forearm on its knuckles
    g.box((11, -11, 11), (14, -8, 21), "coat", part="leg_fl")
    g.paint((11, -11, 11), (14, -11, 14), "beard", of="leg_fl")
    g.box((11, -11, 0), (14, -8, 10), "coat", part="shin_fl")
    g.paint((11, -11, 4), (11, -8, 9), "beard", of="shin_fl")
    g.paint((11, -11, 0), (14, -8, 1), "skin", of="shin_fl")
    g.joint("leg_fl", pivot=(12.5, -8.5, 21), parent="torso")
    g.joint("shin_fl", pivot=(12.5, -9.5, 11), parent="leg_fl")
    # head: a box on the front of the shoulders, the dark face, the broad cheek pads standing out on both sides,
    # the copper beard hanging under the chin
    g.box((14, -6, 20), (21, 6, 28), "coat", part="head")
    g.paint((21, -5, 20), (21, 5, 26), "skin", of="head")
    g.box((20, -8, 20), (21, -7, 26), "skin", part="head")         # the cheek pads, flush with the face: one wide disc
    g.box((18, -4, 17), (21, 4, 19), "beard", part="head")
    g.joint("head", pivot=(15, 0.5, 22), rotate=(3, 4, -14), parent="torso")
    # face, painted flat: white eyes with the dark pupils to the inside, brows lifting gently to the middle (kind),
    # the two nostrils and a soft smile
    g.box((21, -3, 23), (21, -3, 24), "white", part="head")
    g.box((21, -2, 23), (21, -2, 24), "eye", part="head")
    g.set(21, -4, 25, "shade", part="head")
    g.box((21, -3, 26), (21, -2, 26), "shade", part="head")
    g.set(21, -1, 21, "eye", part="head")
    g.box((21, -2, 20), (21, 2, 20), "shade", part="head")
    g.set(21, -3, 21, "shade", part="head")
    g.mirror()
    # the left hand reaching forward, the right arm planted back, the hips settled
    g.joint("leg_fl", pivot=(12.5, -8.5, 21), rotate=(0, -14, 0), parent="torso")
    g.joint("shin_fl", pivot=(12.5, -9.5, 11), rotate=(0, 14, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(12.5, 9.5, 21), rotate=(0, 10, 0), parent="torso")
    g.joint("leg_hl", pivot=(2.5, -4.5, 8), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 5.5, 8), rotate=(0, -12, 0), parent="body")
