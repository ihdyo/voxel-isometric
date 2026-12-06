"""N-005 · Giraffe · voxel model for the Nilant videos: 000010 · Giraffe of Voxel Fauna in a neutral pose (standing square, the
head straight ahead, both sides alike, plain black square eyes, no expression) so a set can turn it any way; the motions come from the rig.
Palette keys: patch, base, mane, dark, eye."""

PATCHED = ("body", "neck", "leg_fl", "leg_hl", "leg_fr", "leg_hr")


def build(g):
    # legs: tall 3 x 3 pillars, dark hooves
    for leg, shin, x in (("leg_hl", "shin_hl", 1), ("leg_fl", "shin_fl", 13)):
        g.box((x, -4, 10), (x + 2, -2, 19), "base", part=leg)
        g.box((x, -4, 0), (x + 2, -2, 9), "base", part=shin)
        g.box((x, -4, 0), (x + 2, -2, 1), "dark", part=shin)
        g.joint(leg, pivot=(x + 1.5, -3, 20), parent="body")
        g.joint(shin, pivot=(x + 1.5, -3, 10), parent=leg)
    # body: one box, a step higher at the shoulders
    g.box((0, -4, 20), (16, 4, 29), "base", part="body")
    g.box((9, -4, 30), (16, 4, 31), "base", part="body")
    # neck: a tall block rising from the shoulders (about as long as the legs), the mane strip down its back
    g.box((12, -2, 32), (16, 2, 45), "base", part="neck")
    g.box((11, 0, 33), (11, 0, 45), "mane", part="neck")
    g.joint("neck", pivot=(14.5, 0.5, 31.5), rotate=(0, 10, 0), parent="body")
    # tail: a thin column with a dark tuft, swishing towards the camera
    g.box((-1, 0, 21), (-1, 0, 28), "base", part="tail")
    g.box((-1, -1, 19), (-1, 1, 20), "dark", part="tail")
    g.joint("tail", pivot=(-0.5, 0.5, 28.5), rotate=(0, 30, 0), parent="body")
    # head: a long box on top of the neck, a narrower, lower muzzle in front; cocked to one side
    g.box((12, -3, 46), (20, 3, 51), "base", part="head")
    g.box((21, -2, 46), (23, 2, 48), "base", part="head")
    g.joint("head", pivot=(14.5, 0.5, 46), parent="neck")
    # face, painted flat above the muzzle: plain black square eyes
    g.box((20, -3, 49), (20, -2, 50), "eye", part="head")
    # ossicones: thin cream horns with dark tufts
    g.box((14, -2, 52), (14, -2, 53), "base", part="head")
    g.set(14, -2, 54, "dark", part="head")
    # ears: small blocks sticking out sideways, drooping a little
    g.box((15, -4, 49), (17, -4, 50), "base", part="ear_l")
    g.joint("ear_l", pivot=(16, -3, 49.5), rotate=(20, 0, 0), parent="head")
    g.mirror()

    def net(a, b):
        return (a + 1) % 4 != 0 and (b + 1) % 4 != 0

    for p in PATCHED:
        for (x, y, z), c in list(g.parts()[p]):
            if c != "base" or z < 8:
                continue
            side = not g.has((x, y - 1, z), p) or not g.has((x, y + 1, z), p)
            front = not g.has((x + 1, y, z), p) or not g.has((x - 1, y, z), p)
            top = not g.has((x, y, z + 1), p)
            a, b = (x, z) if side else (y, z) if front else (x, y) if top else (x, z)
            if net(a, b):
                g.set(x, y, z, "patch", part=p)
