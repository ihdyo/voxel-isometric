"""000053 · American Bison (Bison bison) · voxel model, bulky blocky-mob style.
Built from docs/voxel-model.md. Palette keys: shag, coat, horn, hoof, white, eye. Size: 41 x 17 x 31 voxels posed.
Personality: mighty and grounded, thunder of the open prairie. Pose: a heavy forward stance in two sections: the
golden-brown hindquarters and the towering shaggy hump and cape over the shoulders, the front left hoof stepping
forward, the huge bearded head lowered and turned to the camera, the short curved horns, the tufted tail flicking.
Expression: determined white eyes with the pupils to the inside peeking out under the woolly brow, painted flat."""


def build(g):
    # body: the shorter golden-brown hindquarters
    g.box((0, -6, 11), (14, 6, 20), "coat", part="body")
    # torso: the towering shaggy hump and woolly cape over the shoulders, hinged at the waist
    g.box((13, -8, 10), (27, 8, 27), "shag", part="torso")
    g.box((15, -6, 28), (22, 6, 29), "shag", part="torso")
    g.joint("torso", pivot=(13.5, 0.5, 15), rotate=(0, -4, 0), parent="body")
    # legs: an upper leg and a shin each, the shaggy chaps on the front legs, cloven hooves
    g.box((1, -6, 5), (4, -3, 10), "coat", part="leg_hl")
    g.box((1, -6, 0), (4, -3, 4), "coat", part="shin_hl")
    g.paint((1, -6, 0), (4, -3, 0), "hoof", of="shin_hl")
    g.joint("leg_hl", pivot=(3, -4.5, 11), parent="body")
    g.joint("shin_hl", pivot=(3, -4.5, 5), parent="leg_hl")
    g.box((21, -7, 5), (24, -4, 9), "shag", part="leg_fl")
    g.box((21, -7, 0), (24, -4, 4), "coat", part="shin_fl")
    g.paint((21, -7, 0), (24, -4, 0), "hoof", of="shin_fl")
    g.joint("leg_fl", pivot=(23, -5.5, 10), parent="torso")
    g.joint("shin_fl", pivot=(23, -5.5, 5), parent="leg_fl")
    # head: huge and woolly, carried low on the front of the cape, the beard hanging under the chin
    g.box((26, -5, 9), (33, 5, 19), "shag", part="head")
    g.box((28, -2, 6), (32, 2, 8), "shag", part="head")
    g.joint("head", pivot=(27, 0.5, 15), rotate=(3, 14, -14), parent="torso")
    # face, painted flat: white eyes with the dark pupils to the inside, peeking under the woolly brow; the grey
    # nostrils on the broad muzzle
    g.box((33, -4, 14), (33, -4, 15), "white", part="head")
    g.box((33, -3, 14), (33, -3, 15), "eye", part="head")
    g.box((34, -3, 9), (35, 3, 13), "shag", part="muzzle")
    g.set(35, -2, 12, "horn", part="muzzle")
    g.box((35, -1, 10), (35, 1, 10), "horn", part="muzzle")
    g.joint("muzzle", pivot=(34, 0.5, 11), parent="head")
    # the short curved horns, black-tipped
    g.box((29, -7, 17), (30, -6, 18), "horn", part="horn_l")
    g.box((29, -7, 19), (30, -7, 20), "horn", part="horn_l")
    g.set(30, -7, 20, "hoof", part="horn_l")
    g.joint("horn_l", pivot=(29.5, -5.5, 17.5), rotate=(0, -10, 0), parent="head")
    # the tail with its dark tuft, flicking
    g.box((-3, 0, 17), (-1, 0, 18), "coat", part="tail")
    g.joint("tail", pivot=(0, 0.5, 18), rotate=(0, -30, 14), parent="body")
    g.box((-5, -1, 16), (-4, 1, 18), "shag", part="tail_tip")
    g.joint("tail_tip", pivot=(-3.5, 0.5, 17), rotate=(0, 14, 10), parent="tail")
    g.mirror()
    g.set(35, 2, 12, "horn", part="muzzle")
    # the heavy step: the front left hoof forward with its knee folding, the hind left back
    g.joint("leg_fl", pivot=(23, -5.5, 10), rotate=(0, -16, 0), parent="torso")
    g.joint("shin_fl", pivot=(23, -5.5, 5), rotate=(0, 22, 0), parent="leg_fl")
    g.joint("leg_fr", pivot=(23, 6.5, 10), rotate=(0, 10, 0), parent="torso")
    g.joint("leg_hl", pivot=(3, -4.5, 11), rotate=(0, 12, 0), parent="body")
    g.joint("shin_hl", pivot=(3, -4.5, 5), rotate=(0, -8, 0), parent="leg_hl")
    g.joint("leg_hr", pivot=(3, 5.5, 11), rotate=(0, -12, 0), parent="body")
