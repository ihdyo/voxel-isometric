"""000067 · Atlantic Puffin (Fratercula arctica) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: back, belly, face, beak, eye. Size: 15 x 12 x 17 voxels posed.
Personality: plucky and dapper, charming clown of the North Atlantic cliffs. Pose: standing upright on the bright orange
webbed feet, the chest puffed, the stubby wings out a little, the head cocked and turned to the camera with the big
striped triangular beak. Expression: soulful dark eyes in their orange eye rings on the pale grey cheeks, a cheeky
little grin at the beak's base, painted flat."""


def build(g):
    # legs: short and orange, wide webbed feet
    g.box((3, -2, 1), (3, -2, 1), "beak", part="leg_l")
    g.joint("leg_l", pivot=(3.5, -1.5, 2), parent="body")
    g.box((2, -3, 0), (5, -1, 0), "beak", part="foot_l")
    g.joint("foot_l", pivot=(3.5, -1.5, 1), parent="leg_l")
    # body: the black tuxedo back, the crisp white chest and belly, a black collar
    g.box((0, -4, 2), (7, 4, 10), "back", part="body")
    g.paint((7, -3, 2), (7, 3, 8), "belly", of="body")
    g.paint((1, -4, 2), (7, -4, 6), "belly", of="body")
    g.paint((1, -3, 2), (6, 3, 2), "belly", of="body")
    # wings: stubby black slabs, held out a little
    g.box((0, -5, 4), (6, -5, 9), "back", part="wing_l")
    g.joint("wing_l", pivot=(6, -4.5, 9), rotate=(-10, 0, 0), parent="body")
    # tail: short
    g.box((-2, -1, 3), (-1, 1, 4), "back", part="tail")
    g.joint("tail", pivot=(0, 0.5, 3.5), rotate=(0, 14, 0), parent="body")
    # head: the black crown, the pale grey cheeks
    g.box((3, -3, 10), (8, 3, 15), "back", part="head")
    g.paint((8, -3, 10), (8, 3, 13), "face", of="head")
    g.paint((5, -3, 10), (8, -3, 13), "face", of="head")
    g.joint("head", pivot=(4, 0.5, 11), rotate=(5, -4, -14), parent="body")
    # face, painted flat: dark eyes in a triangular orange eye ring, a cheeky grin at the beak's base
    g.set(8, -2, 13, "eye", part="head")
    g.set(8, -3, 13, "beak", part="head")
    g.set(8, -2, 12, "beak", part="head")
    g.box((8, -2, 10), (8, -1, 10), "eye", part="head")
    # beak: tall and triangular, orange with a pale grey groove across it
    g.box((9, -1, 10), (11, 1, 13), "beak", part="beak")
    g.box((12, -1, 10), (12, 1, 11), "beak", part="beak")
    g.paint((10, -1, 10), (10, 1, 13), "face", of="beak")
    g.joint("beak", pivot=(9, 0.5, 11.5), parent="head")
    g.mirror()
    # the head cocked: the right wing tucked in
    g.joint("wing_r", pivot=(6, 5.5, 9), rotate=(4, 0, 0), parent="body")
