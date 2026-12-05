"""000056 · Common Wombat (Vombatus ursinus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, shade, nose, ear, white, eye. Size: 27 x 15 x 16 voxels posed.
Personality: sturdy and stubborn, the cuddly tank of the bush. Pose: a low waddling stride on stubby legs, the front
left paw forward, the barrel body close to the ground, the broad head held up and turned to the camera, the big black
nose sniffing the air, the short round ears up. Expression: round dark eyes with the pupils to the inside under level
brows, a tiny tucked smile under the big black nose, painted flat."""


def build(g):
    # body: a chunky barrel, the darker rump plate at the back
    g.box((0, -6, 4), (17, 6, 12), "coat", part="body")
    g.paint((0, -6, 4), (2, 6, 12), "shade", of="body")
    # legs: stubby 4 x 4 pillars, strong dark claws in front
    for name, x in (("leg_hl", 1), ("leg_fl", 13)):
        g.box((x, -6, 0), (x + 3, -3, 3), "coat", part=name)
        g.paint((x + 3, -6, 0), (x + 3, -3, 0), "nose", of=name)
        g.joint(name, pivot=(x + 2, -4.5, 4), parent="body")
    # head: broad and blocky, wider than tall
    g.box((17, -6, 5), (23, 6, 12), "coat", part="head")
    g.joint("head", pivot=(18, 0.5, 8), rotate=(3, -6, -14), parent="body")
    # face, painted flat: white eyes with the dark pupils to the inside, level brows (stubborn)
    g.box((23, -4, 10), (23, -4, 11), "white", part="head")
    g.box((23, -3, 10), (23, -3, 11), "eye", part="head")
    g.box((23, -4, 12), (23, -3, 12), "shade", part="head")
    # snout: the big bare black nose on top, a tiny tucked smile under it
    g.box((24, -3, 5), (25, 3, 9), "coat", part="snout")
    g.paint((24, -2, 8), (25, 2, 9), "nose", of="snout")
    g.box((25, -1, 6), (25, 1, 6), "shade", part="snout")
    g.joint("snout", pivot=(24, 0.5, 7), parent="head")
    # ears: short and rounded, pale inside
    g.box((19, -6, 13), (20, -5, 14), "coat", part="ear_l")
    g.set(20, -5, 13, "ear", part="ear_l")
    g.joint("ear_l", pivot=(19.5, -5, 13), rotate=(10, 0, 0), parent="head")
    g.mirror()
    # the waddle: the front left paw forward, the hind left back
    g.joint("leg_fl", pivot=(15, -4.5, 4), rotate=(0, -18, 0), parent="body")
    g.joint("leg_fr", pivot=(15, 5.5, 4), rotate=(0, 12, 0), parent="body")
    g.joint("leg_hl", pivot=(3, -4.5, 4), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hr", pivot=(3, 5.5, 4), rotate=(0, -12, 0), parent="body")
    g.joint("ear_r", pivot=(19.5, 6, 13), rotate=(-14, 8, 0), parent="head")
