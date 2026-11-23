"""000091 · West Indian Manatee (Trichechus manatus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, shade, snout, nail, eye. Size: 46 x 22 x 11 voxels posed.
Personality: gentle and placid, a slow-drifting sea cow. Pose: floating serenely, the plump barrel body, the wrinkled
neck folds, the small paddle flippers tucked forward, the head turned to the camera with the chubby whiskered snout,
the broad rounded spoon-shaped tail curving. Expression: small gentle eyes, the whisker dots and a contented little
mouth on the chubby snout, painted flat."""


def build(g):
    # body: a plump grey-brown barrel, the darker belly, wrinkled folds round the neck
    g.box((0, -7, 0), (20, 7, 10), "skin", part="body")
    g.paint((0, -7, 0), (20, 7, 1), "shade", of="body")
    for x in (17, 19):
        g.paint((x, -7, 2), (x, -7, 9), "shade", of="body")
        g.paint((x, -6, 10), (x, 6, 10), "shade", of="body")
    # flippers: small paddles tucked forward, tiny pale nails
    g.box((18, -10, 1), (22, -8, 2), "skin", part="flipper_l")
    for y in (-10, -8):
        g.set(22, y, 1, "nail", part="flipper_l")
    g.joint("flipper_l", pivot=(19.5, -7.5, 1.5), rotate=(10, 0, 16), parent="body")
    # head: rounded, on the front of the body
    g.box((21, -5, 1), (26, 5, 8), "skin", part="head")
    g.joint("head", pivot=(21, 0.5, 4.5), rotate=(3, -2, -14), parent="body")
    # face, painted flat: small gentle eyes with a pale glint
    g.set(26, -4, 6, "eye", part="head")
    g.set(26, -4, 7, "snout", part="head")
    # snout: chubby and whiskered, the nostrils on top, a contented little mouth
    g.box((27, -4, 1), (30, 4, 5), "snout", part="snout")
    for y, z in ((-3, 3), (-1, 4), (-3, 1)):
        g.set(30, y, z, "shade", part="snout")
    g.set(30, -2, 5, "eye", part="snout")
    g.box((30, -1, 2), (30, 1, 2), "eye", part="snout")
    g.joint("snout", pivot=(27, 0.5, 3), parent="head")
    # tail: the tail stock and the broad flat spoon-shaped paddle, rounded at the corners
    g.box((-6, -4, 2), (-1, 4, 6), "skin", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4), rotate=(0, 6, 0), parent="body")
    g.box((-14, -7, 3), (-7, 7, 4), "skin", part="flukes")
    g.carve((-14, -7, 3), (-13, -6, 4))
    g.carve((-14, 6, 3), (-13, 7, 4))
    g.joint("flukes", pivot=(-6.5, 0.5, 3.5), rotate=(0, 10, 0), parent="tail")
    g.mirror()
    g.set(30, 2, 5, "eye", part="snout")
