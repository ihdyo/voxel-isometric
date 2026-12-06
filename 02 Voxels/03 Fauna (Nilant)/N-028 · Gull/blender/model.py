"""N-028 · Gull · voxel model for the Nilant videos: the gulls circling over Nilant's sets (white, grey wings with
black tips, a yellow bill with the red spot), built like the Voxel Fauna birds and posed in flight: the wings spread
straight out, the feet tucked, the head straight ahead. It flies (flap) and glides (idle).
Palette keys: white, wing, tip, beak, spot, feet, eye."""


def build(g):
    # body: a long white box, the pink feet tucked under the tail
    g.box((0, -2, 0), (10, 2, 4), "white", part="body")
    g.paint((0, -1, 0), (1, -1, 0), "feet", of="body")
    # wings spread straight out: grey, the black tips with a white spot
    g.box((3, -11, 4), (7, -3, 4), "wing", part="wing_l")
    g.paint((3, -11, 4), (7, -10, 4), "tip", of="wing_l")
    g.set(4, -11, 4, "white", part="wing_l")
    g.joint("wing_l", pivot=(5, -2.5, 4.5), parent="body")
    # tail: a short white fan
    g.box((-3, -2, 2), (-1, 2, 3), "white", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 2.5), parent="body")
    # head: on the front of the body
    g.box((11, -2, 2), (14, 2, 6), "white", part="head")
    g.joint("head", pivot=(11, 0.5, 3.5), parent="body")
    # face, painted flat: plain dark eyes
    g.set(14, -2, 5, "eye", part="head")
    # bill: yellow, the red spot near the tip of the lower half
    g.box((15, 0, 3), (17, 0, 4), "beak", part="beak")
    g.set(16, 0, 3, "spot", part="beak")
    g.joint("beak", pivot=(15, 0.5, 3.5), parent="head")
    g.mirror()
