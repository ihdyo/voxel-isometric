"""000092 · Walrus (Odobenus rosmarus) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: skin, fold, whisker, tusk, eye. Size: 41 x 25 x 18 voxels posed.
Personality: gruff yet sociable, a whiskered Arctic heavyweight. Pose: propped up on its front flippers, the bulky
wrinkled body behind, the hind flippers splayed back, the head lifted and turned to the camera, the two long ivory
tusks pointing down. Expression: small expressive eyes above the bushy cream moustache, a gruff brow, painted flat."""


def build(g):
    # body: bulky and barrel-shaped, thick folds of wrinkled skin round it
    g.box((0, -8, 0), (24, 8, 12), "skin", part="body")
    for x in (6, 12, 18):
        g.paint((x, -8, 1), (x, -8, 12), "fold", of="body")
        g.paint((x, -7, 12), (x, 7, 12), "fold", of="body")
    # front flippers: propping up the chest
    g.box((19, -11, 0), (22, -9, 4), "skin", part="flipper_l")
    g.box((18, -12, 0), (23, -9, 0), "fold", part="flipper_l")
    g.joint("flipper_l", pivot=(20.5, -8.5, 4.5), parent="body")
    # hind flippers: splayed back behind the body
    g.box((-5, -7, 0), (0, -4, 1), "fold", part="flipper_hl")
    g.joint("flipper_hl", pivot=(0, -5.5, 1.5), rotate=(0, 0, -16), parent="body")
    # head: lifted on the front of the body
    g.box((24, -6, 9), (30, 6, 16), "skin", part="head")
    g.joint("head", pivot=(25, 0.5, 12), rotate=(3, -10, -14), parent="body")
    # face, painted flat: small expressive eyes with a glint, a gruff brow
    g.set(30, -4, 14, "eye", part="head")
    g.set(30, -3, 14, "whisker", part="head")
    g.box((30, -5, 15), (30, -3, 15), "fold", part="head")
    # muzzle: broad, covered in the dense cream moustache, whisker dots in rows
    g.box((31, -5, 9), (33, 5, 13), "whisker", part="muzzle")
    for y in (-4, -2):
        for z in (10, 12):
            g.set(33, y, z, "fold", part="muzzle")
    g.joint("muzzle", pivot=(31, 0.5, 11), parent="head")
    # jaw: a small lower jaw under the moustache (the yawn opens it)
    g.box((30, -2, 7), (32, 2, 8), "fold", part="jaw")
    g.joint("jaw", pivot=(30, 0.5, 8.5), parent="head")
    # the two long ivory tusks, pointing down
    g.box((31, -4, 1), (32, -3, 8), "tusk", part="tusk_l")
    g.joint("tusk_l", pivot=(31.5, -3, 8.5), parent="muzzle")
    g.mirror()
