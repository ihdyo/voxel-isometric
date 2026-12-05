"""000034 · Sea Otter (Enhydra lutris) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, head, paw, nose, white, eye. Size: 34 x 12 x 15 voxels posed.
Personality: playful and resourceful, cozy in the kelp beds. Pose: a low, sleek waddle along the shore, the black
mitten front paw lifted, the wide webbed hind feet splayed, the pale head turned to the camera and lifted, the flat
rudder tail a little up. Expression: round dark eyes with a white glint, the broad black nose and a wide happy smile
on the pale whisker cheeks, painted flat."""


def build(g):
    # body: a long low dark-brown box, the pale chest and neck
    g.box((0, -4, 3), (15, 4, 9), "coat", part="body")
    g.paint((13, -4, 3), (15, 4, 9), "head", of="body")
    # front legs: short stubs with black mitten paws; hind legs: short, the wide webbed feet splayed
    g.box((12, -4, 0), (14, -2, 2), "coat", part="leg_fl")
    g.paint((12, -4, 0), (14, -2, 1), "paw", of="leg_fl")
    g.joint("leg_fl", pivot=(13.5, -3, 3), parent="body")
    g.box((1, -4, 0), (3, -2, 2), "coat", part="leg_hl")
    g.box((0, -5, 0), (4, -2, 0), "paw", part="leg_hl")
    g.joint("leg_hl", pivot=(2.5, -3, 3), parent="body")
    # head: the pale silver-cream head, as wide as the body
    g.box((15, -4, 6), (21, 4, 12), "head", part="head")
    g.joint("head", pivot=(16, 0.5, 8), rotate=(3, -8, -14), parent="body")
    # face, painted flat: round dark eyes with a white glint on the top inner corner
    g.box((21, -3, 10), (21, -2, 11), "eye", part="head")
    g.set(21, -2, 11, "white", part="head")
    # muzzle: the broad whisker cheeks, the black diamond nose on top, a wide happy smile
    g.box((22, -3, 6), (23, 3, 9), "head", part="muzzle")
    g.paint((23, -1, 9), (23, 1, 9), "nose", of="muzzle")
    g.set(23, 0, 8, "nose", part="muzzle")
    g.box((23, -1, 6), (23, 1, 6), "nose", part="muzzle")
    g.set(23, -2, 7, "nose", part="muzzle")
    g.joint("muzzle", pivot=(22, 0.5, 7.5), parent="head")
    # ears: tiny dark nubs on the sides of the head
    g.box((17, -5, 11), (17, -5, 11), "coat", part="ear_l")
    g.joint("ear_l", pivot=(17.5, -4, 11), parent="head")
    # the flat rudder tail in two blocks
    g.box((-6, -2, 4), (-1, 2, 5), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 5), rotate=(0, 10, 8), parent="body")
    g.box((-9, -1, 4), (-7, 1, 5), "coat", part="tail_tip")
    g.joint("tail_tip", pivot=(-6.5, 0.5, 4.5), rotate=(0, 8, 6), parent="tail")
    g.mirror()
    # the other corner of the smile (the mirror copies y < 0 only)
    g.set(23, 2, 7, "nose", part="muzzle")
    # the waddle: the front left mitten lifted, the webbed hind feet splayed out
    g.joint("leg_fl", pivot=(13.5, -3, 3), rotate=(0, -30, 0), parent="body")
    g.joint("leg_fr", pivot=(13.5, 4, 3), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 3), rotate=(0, 16, -14), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 3), rotate=(0, -8, 14), parent="body")
