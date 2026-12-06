"""N-025 · Pig · voxel model for the Nilant videos: Nilant's pink farm pig (the hotter pink snout disc, dark hooves and
nostrils, ears flopping forward, a curly tail) on the shape of the Voxel Fauna hippo and wombat: a barrel body on
short thick legs, the big head on its front, the flat snout. Neutral: standing square, the head straight ahead, both
sides alike, plain black square eyes, no expression. Palette keys: pink, snout, dark, eye."""


def build(g):
    # body: one barrel box
    g.box((0, -6, 6), (19, 6, 15), "pink", part="body")
    # legs: short thick pillars, dark hooves
    for name, x in (("leg_hl", 2), ("leg_fl", 15)):
        g.box((x, -5, 0), (x + 2, -3, 5), "pink", part=name)
        g.paint((x, -5, 0), (x + 2, -3, 0), "dark", of=name)
        g.joint(name, pivot=(x + 1.5, -4, 6), parent="body")
    # head: a big box on the front of the body
    g.box((19, -5, 7), (24, 5, 15), "pink", part="head")
    g.joint("head", pivot=(20, 0.5, 11), parent="body")
    # face, painted flat on the front: plain black square eyes
    g.box((24, -4, 12), (24, -3, 13), "eye", part="head")
    # snout: the flat disc in front, the two dark nostrils
    g.box((25, -3, 8), (26, 3, 11), "snout", part="snout")
    g.box((26, -2, 9), (26, -2, 10), "dark", part="snout")
    g.joint("snout", pivot=(25, 0.5, 9.5), parent="head")
    # ears: flat flaps on the top corners of the head, pointing forward and flopping down at the front
    g.box((20, -5, 16), (23, -3, 16), "snout", part="ear_l")
    g.joint("ear_l", pivot=(20, -4, 16.5), rotate=(0, 20, 0), parent="head")
    # tail: a little curl at the back
    g.box((-2, 0, 11), (-1, 0, 11), "pink", part="tail")
    g.box((-2, 0, 12), (-2, 0, 13), "pink", part="tail")
    g.set(-1, 0, 13, "pink", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 11.5), parent="body")
    g.mirror()
