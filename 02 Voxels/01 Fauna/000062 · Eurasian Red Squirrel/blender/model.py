"""000062 · Eurasian Red Squirrel (Sciurus vulgaris) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, belly, tuft, paw, eye. Size: 20 x 9 x 18 voxels posed.
Personality: nimble and spirited, acrobat of the pine canopy. Pose: crouched on all four, ready to bound: the hind
thighs on the flanks over the long feet, the delicate front paws together, the head up and turned to the camera with
the tall tufted ears, the huge fluffy tail curled up behind the back in an S. Expression: big glossy black eyes with
a white glint, brows lifting to the middle, a small happy smile, painted flat."""


def build(g):
    # body: a small chestnut box, the crisp white chest and belly
    g.box((0, -3, 3), (7, 3, 8), "coat", part="body")
    g.paint((7, -2, 3), (7, 2, 7), "belly", of="body")
    g.paint((1, -2, 3), (6, 2, 3), "belly", of="body")
    # hind legs: the thigh a slab on each flank (one voxel inside the body, one showing), the long foot on the ground
    g.box((0, -4, 2), (3, -3, 6), "coat", part="leg_hl")
    g.joint("leg_hl", pivot=(2, -3, 5), parent="body")
    g.box((-1, -4, 0), (3, -3, 1), "coat", part="shin_hl")
    g.paint((3, -4, 0), (3, -3, 0), "paw", of="shin_hl")
    g.joint("shin_hl", pivot=(0, -3.5, 2), parent="leg_hl")
    # front legs: slim, the delicate pale paws
    g.box((6, -2, 0), (7, -1, 2), "coat", part="leg_fl")
    g.paint((6, -2, 0), (7, -1, 0), "paw", of="leg_fl")
    g.joint("leg_fl", pivot=(6.5, -1.5, 3), parent="body")
    # head: a round box up on the front of the body
    g.box((6, -3, 7), (11, 3, 12), "coat", part="head")
    g.paint((10, -3, 7), (11, 3, 8), "belly", of="head")
    g.joint("head", pivot=(7, 0.5, 9), rotate=(3, -6, -14), parent="body")
    # face, painted flat: big glossy black eyes with a white glint, brows lifting to the middle
    g.box((11, -3, 9), (11, -2, 10), "eye", part="head")
    g.set(11, -2, 10, "belly", part="head")
    g.set(11, -2, 11, "tuft", part="head")
    # muzzle: pale, the dark nose, a small happy smile
    g.box((12, -1, 7), (13, 1, 9), "paw", part="muzzle")
    g.set(13, 0, 9, "eye", part="muzzle")
    g.set(13, 0, 7, "tuft", part="muzzle")
    g.joint("muzzle", pivot=(12, 0.5, 8), parent="head")
    # ears: upright, the long winter tufts on top
    g.box((7, -3, 13), (8, -2, 14), "coat", part="ear_l")
    g.box((7, -3, 15), (7, -3, 16), "tuft", part="ear_l")
    g.joint("ear_l", pivot=(7.5, -2.5, 13), rotate=(6, -4, 0), parent="head")
    # the huge fluffy tail: rising up behind the back, the end curling forward over it, the tip darker
    g.box((-4, -2, 4), (-1, 2, 12), "coat", part="tail")
    g.joint("tail", pivot=(-1, 0.5, 6), rotate=(0, -10, 0), parent="body")
    g.box((-4, -2, 13), (-1, 2, 17), "coat", part="tail_tip")
    g.paint((-4, -2, 16), (-1, 2, 17), "tuft", of="tail_tip")
    g.joint("tail_tip", pivot=(-2.5, 0.5, 12.5), rotate=(0, 34, 0), parent="tail")
    g.mirror()
    # ready to bound: the right ear swivelled back
    g.joint("ear_r", pivot=(7.5, 3.5, 13), rotate=(-14, 10, 0), parent="head")
