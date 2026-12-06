"""N-020 · Horse · voxel model for the Nilant videos: Nilant's farm horse (a chestnut coat, a near-black mane and
tail, dark hooves, a pale blaze), built like the Nilant zebra on 000025 · Plains Zebra of Voxel Fauna: a long body on
tall legs with knees, a straight upright neck out of the shoulders, the head held level in front of its top; the mane
after the fauna zebra and hyena (owner 2026-12-06: "the horse and zebra hair is ugly formatted"): a slim dark crest
three voxels wide lying along the back and top of the neck, running on over the poll to a forelock; the tail a
dark dock and a fuller fall. Neutral: standing square, the head straight ahead, both sides alike, plain black square
eyes, no expression. Palette keys: coat, mane, hoof, blaze, eye."""


def build(g):
    # legs: tall 3 x 3 pillars with a knee, dark hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 2), ("leg_fl", "shin_fl", 18)):
        g.box((x, -5, 8), (x + 2, -3, 14), "coat", part=leg)
        g.box((x, -5, 0), (x + 2, -3, 7), "coat", part=shin)
        g.box((x, -5, 0), (x + 2, -3, 1), "hoof", part=shin)
        g.joint(leg, pivot=(x + 1.5, -4, 15), parent="body")
        g.joint(shin, pivot=(x + 1.5, -4, 8), parent=leg)
    # body: one long box
    g.box((0, -5, 15), (21, 5, 24), "coat", part="body")
    # neck: straight up out of the front of the shoulders, a little narrower than the head
    g.box((18, -2, 25), (22, 2, 32), "coat", part="neck")
    # the mane: lying on the neck, not standing up like the zebra's: a slim dark crest three voxels wide down the back
    # of the neck and along its top (as the fauna hyena's), the hair falling over the neck's back edge on both sides
    g.paint((18, -2, 25), (18, 2, 32), "mane", of="neck")
    g.box((17, -1, 25), (17, 1, 33), "mane", part="neck")
    g.box((18, -1, 33), (21, 1, 33), "mane", part="neck")
    g.joint("neck", pivot=(20, 0.5, 24.5), parent="body")
    # head: a long box held level in front of the top of the neck; the mane runs on over the poll to the forelock
    g.box((22, -3, 30), (29, 3, 35), "coat", part="head")
    g.box((22, -1, 36), (26, 1, 36), "mane", part="head")
    # the blaze: pale, down the middle of the face from the forehead over the muzzle to the snip
    g.paint((27, -1, 35), (29, 1, 35), "blaze", of="head")
    g.paint((29, -1, 33), (29, 1, 35), "blaze", of="head")
    g.joint("head", pivot=(22, 0.5, 32), parent="neck")
    # face, painted flat on the front above the muzzle: plain black square eyes either side of the blaze
    g.box((29, -3, 33), (29, -2, 34), "eye", part="head")
    # muzzle: the long nose on the lower front of the head, the blaze down its top and front
    g.box((30, -2, 30), (32, 2, 32), "coat", part="muzzle")
    g.paint((30, -1, 32), (32, 1, 32), "blaze", of="muzzle")
    g.paint((32, -1, 30), (32, 1, 32), "blaze", of="muzzle")
    g.joint("muzzle", pivot=(30, 0.5, 31), parent="head")
    # ears: upright, pointed, either side of the forelock
    g.box((24, -3, 36), (25, -2, 38), "coat", part="ear_l")
    g.joint("ear_l", pivot=(24.5, -2.5, 36), rotate=(10, 0, 0), parent="head")
    # tail: a dark dock off the rump and a fuller fall below it
    g.box((-1, -1, 19), (-1, 1, 23), "mane", part="tail")
    g.box((-2, -1, 11), (-1, 1, 18), "mane", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 23.5), rotate=(0, 14, 0), parent="body")
    g.mirror()
