"""000032 · Arctic Fox (Vulpes lagopus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: coat, shade, nose, pad, white, eye. Size: 30 x 13 x 18 voxels posed.
Personality: plucky and cozy, wrapped in a thick winter coat. Pose: a brisk trot on short furry legs, the front left
paw forward, the round head turned to the camera, the small rounded ears perked, the big bottle-brush tail held out
behind and a little up. Expression: bright golden-amber eyes with black pupils to the inside under faint grey brows,
a cheerful smile under the black button nose, painted flat."""


def build(g):
    # body: a puffy white box, cool grey shading underneath
    g.box((0, -4, 4), (11, 4, 10), "coat", part="body")
    g.paint((1, -3, 4), (10, 3, 4), "shade", of="body")
    g.paint((0, -4, 4), (11, -4, 5), "shade", of="body")
    # legs: short 3 x 3 pillars, furry grey soles
    for name, x in (("leg_hl", 1), ("leg_fl", 8)):
        g.box((x, -4, 0), (x + 2, -2, 3), "coat", part=name)
        g.paint((x, -4, 0), (x + 2, -2, 0), "pad", of=name)
        g.joint(name, pivot=(x + 1.5, -3, 4), parent="body")
    # head: a big round box, wider than the body, a grey chin
    g.box((11, -5, 7), (17, 5, 14), "coat", part="head")
    g.paint((15, -5, 7), (17, 5, 7), "shade", of="head")
    g.joint("head", pivot=(12, 0.5, 10), rotate=(3, 4, -14), parent="body")
    # face, painted flat: amber eyes with the black pupils to the inside, faint grey level brows
    g.box((17, -4, 10), (17, -4, 11), "eye", part="head")
    g.box((17, -3, 10), (17, -3, 11), "nose", part="head")
    g.set(17, -4, 11, "white", part="head")
    g.box((17, -4, 12), (17, -3, 12), "shade", part="head")
    # muzzle: short, the black button nose on its top front edge, a cheerful U smile
    g.box((18, -2, 7), (19, 2, 9), "coat", part="muzzle")
    g.paint((19, -1, 9), (19, 1, 9), "nose", of="muzzle")
    g.box((19, -1, 7), (19, 1, 7), "nose", part="muzzle")
    g.set(19, -2, 8, "nose", part="muzzle")
    g.joint("muzzle", pivot=(18, 0.5, 8), parent="head")
    # ears: small rounded blocks, grey inside
    g.box((13, -4, 15), (14, -3, 16), "coat", part="ear_l")
    g.paint((14, -3, 15), (14, -3, 15), "shade", of="ear_l")
    g.joint("ear_l", pivot=(13.5, -3, 15), rotate=(10, 0, 0), parent="head")
    # the big bottle-brush tail: two thick blocks held out behind
    g.box((-5, -2, 6), (-1, 2, 10), "coat", part="tail")
    g.paint((-5, -2, 6), (-1, 2, 6), "shade", of="tail")
    g.joint("tail", pivot=(0, 0.5, 8), rotate=(0, 12, 12), parent="body")
    g.box((-9, -2, 6), (-6, 2, 9), "coat", part="tail_tip")
    g.joint("tail_tip", pivot=(-5.5, 0.5, 7.5), rotate=(0, 14, 8), parent="tail")
    g.mirror()
    # the other corner of the smile, the right ear tipped back a little (lopsided and cheerful)
    g.set(19, 2, 8, "nose", part="muzzle")
    g.joint("ear_r", pivot=(13.5, 4, 15), rotate=(-14, 10, 0), parent="head")
    # a brisk trot: the front left paw forward, the hind left back
    g.joint("leg_fl", pivot=(9.5, -3, 4), rotate=(0, -20, 0), parent="body")
    g.joint("leg_fr", pivot=(9.5, 4, 4), rotate=(0, 14, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 4), rotate=(0, 16, 0), parent="body")
    g.joint("leg_hr", pivot=(2.5, 4, 4), rotate=(0, -14, 0), parent="body")
