"""000051 · Moose (Alces alces) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, antler, leg, muzzle, white, eye. Size: 39 x 26 x 37 voxels posed.
Personality: dignified and tranquil, lord of the misty northern marsh. Pose: a high-stepping wade on very long pale
legs with knees, the front left hoof lifted high with its knee folding, the tall humped shoulders, the head turned to
the camera under the huge palmate antlers tilted forward, the throat bell hanging. Expression: steady dark eyes with
the pupils to the inside under thick level brows, a mild closed mouth under the big overhanging muzzle, painted flat."""


def build(g):
    # body: a dark box on very long legs, the tall hump over the shoulders
    g.box((0, -7, 18), (23, 7, 27), "coat", part="body")
    g.box((14, -6, 28), (23, 6, 30), "coat", part="body")
    # legs: dark upper legs, the very long pale lower legs below the knee, dark hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 18)):
        g.box((x, -7, 10), (x + 3, -4, 17), "coat", part=leg)
        g.box((x, -7, 0), (x + 3, -4, 9), "leg", part=shin)
        g.paint((x, -7, 0), (x + 3, -4, 0), "muzzle", of=shin)
        g.joint(leg, pivot=(x + 2, -5, 18), parent="body")
        g.joint(shin, pivot=(x + 2, -5, 10), parent=leg)
    # head: long, on the front of the hump; the throat bell hanging under it
    g.box((23, -4, 21), (30, 4, 28), "coat", part="head")
    g.box((26, -1, 17), (27, 1, 20), "muzzle", part="head")
    g.joint("head", pivot=(24, 0.5, 24), rotate=(3, 8, -14), parent="body")
    # face, painted flat: white eyes with the dark pupils to the inside, thick level brows (steady)
    g.box((30, -4, 25), (30, -4, 26), "white", part="head")
    g.box((30, -3, 25), (30, -3, 26), "eye", part="head")
    g.box((30, -4, 27), (30, -3, 27), "muzzle", part="head")
    # muzzle: the long bulbous overhanging snout, big nostrils, a mild mouth line
    g.box((31, -3, 20), (35, 3, 25), "muzzle", part="muzzle")
    g.set(35, -2, 24, "eye", part="muzzle")
    g.box((35, -1, 21), (35, 1, 21), "eye", part="muzzle")
    g.joint("muzzle", pivot=(31, 0.5, 22.5), rotate=(0, 6, 0), parent="head")
    # ears: long, out to the sides
    g.box((25, -6, 28), (26, -4, 29), "coat", part="ear_l")
    g.joint("ear_l", pivot=(25.5, -4, 28.5), rotate=(10, 0, 0), parent="head")
    # the huge palmate antler: a short stem, a broad flat palm out to the side, tines along its top edge
    g.box((25, -4, 29), (26, -3, 30), "antler", part="horn_l")
    g.box((24, -11, 30), (26, -5, 34), "antler", part="horn_l")
    for y in (-11, -9, -7):
        g.box((24, y, 35), (26, y, 36), "antler", part="horn_l")
    g.joint("horn_l", pivot=(25.5, -3.5, 29), rotate=(12, 8, 0), parent="head")
    # the stubby tail
    g.box((-2, -1, 23), (-1, 1, 25), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 25), rotate=(0, -20, 0), parent="body")
    g.mirror()
    g.set(35, 2, 24, "eye", part="muzzle")
    # the high-stepping wade: the front left hoof lifted high with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(20, -5, 18), rotate=(0, -22, 0), parent="body")
    g.joint("shin_fl", pivot=(20, -5, 10), rotate=(0, 34, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(20, 6, 18), rotate=(0, 10, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -5, 18), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -5, 10), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 6, 18), rotate=(0, -12, 0), parent="body")
