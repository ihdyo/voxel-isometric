"""N-016 · Honey Bee · voxel model for the Nilant videos: Nilant's bee (a yellow body with black bands, a black
head with antennae, pale see-through-blue wings spread on top), in the Voxel Fauna style, standing on its six short
legs with the head straight ahead. The banded abdomen is the tail section, so it bobs; the wings flap to fly. Plain black square eyes, no expression.
Palette keys: yellow, black, wing, white."""


def build(g):
    # thorax: the fuzzy yellow middle, six short black legs under it
    g.box((5, -3, 3), (9, 3, 8), "yellow", part="body")
    for x in (5, 7, 9):
        g.box((x, -3, 0), (x, -3, 2), "black", part="body")
    # abdomen: the banded back half and the stinger
    g.box((-2, -3, 2), (4, 3, 7), "yellow", part="tail")
    for x in (-1, 1, 3):
        g.paint((x, -3, 2), (x, 3, 7), "black", of="tail")
    g.set(-3, 0, 4, "black", part="tail")
    g.joint("tail", pivot=(4.5, 0.5, 5), rotate=(0, -6, 0), parent="body")
    # head: black, the antennae; plain square eyes, in white because black would not show on it
    g.box((10, -3, 3), (13, 3, 7), "black", part="head")
    g.set(13, -2, 6, "white", part="head")
    g.box((12, -2, 8), (12, -2, 9), "black", part="head")
    g.set(13, -2, 9, "black", part="head")
    g.joint("head", pivot=(10, 0.5, 5), parent="body")
    # wings: pale slabs spread out on top of the thorax, a white edge
    g.box((4, -7, 9), (8, -3, 9), "wing", part="wing_l")
    g.paint((4, -7, 9), (4, -4, 9), "white", of="wing_l")
    g.joint("wing_l", pivot=(6.5, -2.5, 9), parent="body")
    g.mirror()
