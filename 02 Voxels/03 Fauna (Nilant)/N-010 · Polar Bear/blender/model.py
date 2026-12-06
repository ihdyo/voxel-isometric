"""N-010 · Polar Bear · voxel model for the Nilant videos: 000009 · Polar Bear of Voxel Fauna in a neutral pose (standing square, the
head straight ahead, both sides alike, plain black square eyes, no expression) so a set can turn it any way; the motions come from the rig.
Palette keys: fur, dark."""


def build(g):
    # lower body: the heavy hindquarters (the highest point) and a stub of a tail
    g.box((0, -7, 9), (14, 7, 23), "fur", part="body")
    g.box((-1, -1, 19), (-1, 1, 20), "fur", part="body")
    # upper body: the slightly lower shoulders, their own section turning at the waist
    g.box((15, -6, 9), (27, 6, 21), "fur", part="torso")
    g.joint("torso", pivot=(15, 0.5, 15), rotate=(0, 4, 0), parent="body")
    # legs: thick 5 x 5 pillars with a knee, three dark claws on the front of each paw; the hind legs hang from the
    # lower body, the front legs from the upper body
    for leg, shin, x, y, parent in (("leg_hl", "shin_hl", 2, -7, "body"), ("leg_fl", "shin_fl", 20, -6, "torso")):
        g.box((x, y, 5), (x + 4, y + 4, 8), "fur", part=leg)
        g.box((x, y, 0), (x + 4, y + 4, 4), "fur", part=shin)
        for c in (y, y + 2, y + 4):
            g.set(x + 4, c, 0, "dark", part=shin)
        g.joint(leg, pivot=(x + 2.5, y + 2.5, 9), parent=parent)
        g.joint(shin, pivot=(x + 2.5, y + 2.5, 5), parent=leg)
    # head: a long box straight on the front of the shoulders, carried low, the nose lifted, turned to the camera
    g.box((28, -5, 9), (34, 5, 17), "fur", part="head")
    g.joint("head", pivot=(28, 0.5, 13), parent="torso")
    # face, painted flat on the front: plain black square eyes
    g.box((34, -4, 14), (34, -3, 15), "dark", part="head")
    # long snout, the big black nose on its top front edge
    g.box((35, -3, 9), (38, 3, 13), "fur", part="snout")
    g.paint((38, -1, 12), (38, 1, 13), "dark", of="snout")
    g.joint("snout", pivot=(35, 0.5, 11), parent="head")
    # small round ears
    g.box((29, -5, 18), (30, -4, 19), "fur", part="ear_l")
    g.joint("ear_l", pivot=(29.5, -4, 18), rotate=(12, 0, 0), parent="head")
    g.mirror()
