"""N-007 · Turtle · voxel model for the Nilant videos: Nilant's land turtle (a domed lime shell with darker plates
and rim, green skin), in the Voxel Fauna style, standing square with the head straight ahead. Plain black square eyes, no expression.
Palette keys: shell, plate, skin, dark, eye."""


def build(g):
    # the shell: a domed stack of boxes, darker plates on top, a dark rim along the bottom edge
    g.box((0, -5, 3), (12, 5, 6), "shell", part="body")
    g.box((1, -4, 7), (11, 4, 8), "shell", part="body")
    g.box((3, -3, 9), (9, 3, 9), "shell", part="body")
    g.paint((0, -5, 3), (12, 5, 3), "dark", of="body")
    for x0, x1, y0, y1, z in ((4, 5, -2, 0, 9), (7, 8, -2, 0, 9), (2, 3, -4, -3, 8), (6, 7, -4, -3, 8),
                              (9, 10, -4, -3, 8), (2, 4, -5, -5, 5), (6, 8, -5, -5, 5), (10, 11, -5, -5, 5)):
        g.paint((x0, y0, z), (x1, y1, z), "plate", of="body")
    g.box((1, -4, 2), (11, 4, 2), "dark", part="body")
    # legs: four stubby pillars
    for name, x in (("leg_hl", 1), ("leg_fl", 8)):
        g.box((x, -5, 0), (x + 2, -3, 2), "skin", part=name)
        g.joint(name, pivot=(x + 1.5, -4, 3), parent="body")
    # head: a short neck and a rounded head reaching out of the shell
    g.box((13, -1, 3), (14, 1, 5), "skin", part="neck")
    g.joint("neck", pivot=(12.5, 0.5, 4), parent="body")
    g.box((15, -2, 4), (18, 2, 7), "skin", part="head")
    g.joint("head", pivot=(15, 0.5, 5), parent="neck")
    # face, painted flat on the front: plain black square eyes
    g.box((18, -2, 6), (18, -2, 6), "eye", part="head")
    # tail: a little point at the back
    g.box((-1, 0, 3), (-1, 0, 3), "skin", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 3.5), parent="body")
    g.mirror()
