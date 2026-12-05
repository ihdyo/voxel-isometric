"""000095 · Ocellaris Clownfish (Amphiprion ocellaris) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: body, stripe, outline, iris, eye. Size: 16 x 10 x 11 voxels posed.
Personality: lively and plucky, a colorful reef guardian. Pose: darting forward, the rounded pectoral fins flared, the
notched two-part dorsal fin up, the head turned to the camera, the rounded fan tail curving. Expression: bright
orange-rimmed eyes with a dark pupil to the inside, a cheerful little open mouth, painted flat."""


def build(g):
    # body: vivid orange, two of the three white bands (the middle and the tail one), each edged in thin black, the
    # notched two-part dorsal fin with black tips, a small fin below
    g.box((0, -2, 1), (5, 2, 8), "body", part="body")
    g.paint((2, -2, 1), (3, 2, 8), "stripe", of="body")
    g.paint((1, -2, 1), (1, 2, 8), "outline", of="body")
    g.paint((4, -2, 1), (4, 2, 8), "outline", of="body")
    g.box((0, 0, 9), (1, 0, 9), "body", part="body")
    g.box((3, 0, 9), (5, 0, 10), "body", part="body")
    g.paint((3, 0, 10), (5, 0, 10), "outline", of="body")
    g.box((2, 0, 0), (3, 0, 0), "outline", part="body")
    # pectoral fins: rounded paddles, edged in black, flared
    g.box((4, -4, 3), (6, -3, 5), "body", part="flipper_l")
    g.paint((6, -4, 3), (6, -4, 5), "outline", of="flipper_l")
    g.joint("flipper_l", pivot=(5, -2.5, 4), rotate=(0, 0, 20), parent="body")
    # head: orange, the white head band edged in black behind the eyes
    g.box((6, -2, 2), (10, 2, 8), "body", part="head")
    g.paint((7, -2, 2), (7, 2, 8), "stripe", of="head")
    g.paint((6, -2, 2), (6, 2, 8), "outline", of="head")
    g.paint((8, -2, 2), (8, 2, 8), "outline", of="head")
    g.joint("head", pivot=(6, 0.5, 5), rotate=(3, 0, -14), parent="body")
    # face, painted flat: orange-rimmed eyes with the dark pupil to the inside, a cheerful little open mouth
    g.box((10, -2, 5), (10, -2, 6), "iris", part="head")
    g.box((10, -1, 5), (10, -1, 6), "eye", part="head")
    g.set(10, 0, 3, "outline", part="head")
    # tail: the stock with the white tail band, and the rounded fan, edged black
    g.box((-2, -1, 2), (-1, 1, 7), "stripe", part="tail")
    g.paint((-1, -1, 2), (-1, 1, 7), "outline", of="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 4.5), rotate=(0, 0, 10), parent="body")
    g.box((-5, 0, 1), (-3, 0, 8), "body", part="tail_tip")
    g.paint((-5, 0, 1), (-5, 0, 8), "outline", of="tail_tip")
    g.joint("tail_tip", pivot=(-2.5, 0.5, 4.5), rotate=(0, 0, 12), parent="tail")
    g.mirror()
