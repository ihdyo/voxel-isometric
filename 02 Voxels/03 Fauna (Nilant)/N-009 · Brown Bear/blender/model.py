"""N-009 · Brown Bear · voxel model for the Nilant videos: Nilant's bear (a deep brown coat, darker legs, a lighter
muzzle, the shoulder hump), built like the Voxel Fauna polar bear, standing square with the head straight ahead. Plain black square eyes, no expression.
Palette keys: fur, dark, muzzle, nose."""


def build(g):
    # lower body: the hindquarters and a stub of a tail
    g.box((0, -7, 9), (14, 7, 21), "fur", part="body")
    g.box((-1, -1, 18), (-1, 1, 19), "fur", part="body")
    # upper body: the shoulders, with the hump, the highest point; its own section turning at the waist
    g.box((15, -6, 9), (27, 6, 22), "fur", part="torso")
    g.box((16, -5, 23), (22, 5, 24), "fur", part="torso")
    g.joint("torso", pivot=(15, 0.5, 15), parent="body")
    # legs: thick 5 x 5 pillars with a knee, dark, three pale claws on the front of each paw
    for leg, shin, x, y, parent in (("leg_hl", "shin_hl", 2, -7, "body"), ("leg_fl", "shin_fl", 20, -6, "torso")):
        g.box((x, y, 5), (x + 4, y + 4, 8), "fur", part=leg)
        g.box((x, y, 0), (x + 4, y + 4, 4), "dark", part=shin)
        for c in (y, y + 2, y + 4):
            g.set(x + 4, c, 0, "muzzle", part=shin)
        g.joint(leg, pivot=(x + 2.5, y + 2.5, 9), parent=parent)
        g.joint(shin, pivot=(x + 2.5, y + 2.5, 5), parent=leg)
    # head: a broad box on the front of the shoulders
    g.box((28, -5, 10), (34, 5, 18), "fur", part="head")
    g.joint("head", pivot=(28, 0.5, 14), parent="torso")
    # face, painted flat on the front: plain black square eyes
    g.box((34, -4, 15), (34, -3, 16), "nose", part="head")
    # snout: the lighter muzzle, the big dark nose on its top front edge
    g.box((35, -3, 10), (38, 3, 14), "muzzle", part="snout")
    g.paint((35, -2, 14), (36, 2, 14), "fur", of="snout")
    g.paint((38, -1, 13), (38, 1, 14), "nose", of="snout")
    g.joint("snout", pivot=(35, 0.5, 12), parent="head")
    # small round ears
    g.box((29, -5, 19), (30, -4, 20), "fur", part="ear_l")
    g.set(29, -4, 19, "dark", part="ear_l")
    g.joint("ear_l", pivot=(29.5, -4, 19), rotate=(12, 0, 0), parent="head")
    g.mirror()
