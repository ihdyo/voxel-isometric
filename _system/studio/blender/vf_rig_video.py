"""Voxel Fauna (Nilant) · the video motions: the motion library of vf_rig.py plus the acts a Nilant shot needs, keyed
at the video's frame rate. One Blender run, exactly like vf_rig.py (the same job, written by scripts/vf.py rig):

    blender -b --factory-startup --python vf_rig_video.py -- <job.json>

vf_rig.py stays as approved and locked: this file only adds actions to its library and, for this one run, sets the
frame rate the actions are keyed at (job motion.fps; 60 for Nilant's 60 fps footage). Every loop keeps its length in
seconds: the frame counts of vf_standards.MOTION (written for 24 fps) are scaled by fps / 24, and every motion is a
function of t / N, so a loop at 60 fps is the same loop with more keys. Used by the categories whose
_system/data/categories.json entry names it as "motion_engine" (03 Fauna (Nilant)).

The added acts, named after nilant_live.creature's acts so a Nilant set can ask for the same names:
  graze  the head (and the neck) goes down to the grass, nibbles, comes up chewing and glances round   4 s
  trot   the walk's diagonal gait with longer strides at twice the cadence, the body bouncing          1 s, 2 strides
  peck   a bird's three quick dips to the ground, a glance to each side between them                   2 s
  look   the head turns to one side, holds, turns to the other, holds, comes back; ears follow        3 s
  paddle afloat: the feet paddle in turn, the body bobs and rolls, the head nods (a duck on a pond)  2 s, 2 strokes
(Nilant's other acts are in vf_rig.py already: walk, hop, swim, fly = flap, rest = idle; a bird's swim is paddle.)
PROPOSED 2026-12-06 for the Nilant video assets; not in the standards lock yet (the owner looks at the loops first).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import vf_rig as R  # noqa: E402
from vf_rig import TAU, Pose, _alive, _tail, bump, curve  # noqa: E402

BASE_FPS = 24                      # the frame counts of vf_standards.MOTION are written for 24 fps
VIDEO = dict(
    frames=dict(graze=96, trot=24, peck=48, look=72, paddle=48),   # at 24 fps, like vf_standards.MOTION.frames
    cycles=dict(trot=2, paddle=2),
    trot=dict(swing=1.4, fold=1.3, bounce=0.022),          # the walk's swings x1.4, knee folds x1.3; the bounce is
                                                           # a share of the posed length (voxels), twice a stride
)


def _counter(C, P, deg):
    """Keep the legs upright while the body pitches `deg` (nose down +): each leg turns back by the same angle."""
    for b in C.legs() + C.pair("leg"):
        C.add(P, b, C.E(b, 0, -deg, 0))


def _pluck(C, P, x):
    """An elephant feeds with its trunk, not its head: twice a loop the trunk uncurls down to the grass, holds, then
    curls up to the mouth and back (each segment a little later than the one above it); the head dips while the
    trunk reaches and lifts while it feeds. Returns the reach (0..1) for the rest of the body."""
    reach_amp, curl_amp = (18.0, 22.0, 22.0), (14.0, 30.0, 46.0)
    for i, b in enumerate(b for b in R.TRUNK if C.has(b)):
        s = (2 * x - 0.06 * i) % 1.0
        c = curve(s, [(0.0, 0.0), (0.28, -1.0), (0.42, -1.0), (0.68, 1.0), (0.8, 1.0), (1.0, 0.0)])
        C.add(P, b, C.E(b, 0, -(curl_amp[i] if c > 0 else reach_amp[i]) * c, 0))   # + uncurls (reach), - curls up
    s = (2 * x) % 1.0
    c = curve(s, [(0.0, 0.0), (0.28, -1.0), (0.42, -1.0), (0.68, 1.0), (0.8, 1.0), (1.0, 0.0)])
    C.add(P, "head", C.E("head", 0, 9 * max(0.0, -c) - 4 * max(0.0, c), 0))
    return max(0.0, -c)


def a_graze(C, t):
    """Down to the grass (the neck reaches forward and down, the head tips), nibbling; up again chewing, a glance to the
    side, then back to the front. Without a neck the head alone goes down. An elephant (a trunk) plucks with the trunk
    instead (_pluck) and fans its big ears."""
    P, N = Pose(C.I3), C.N
    x = (t % N) / N
    down = curve(x, [(0.0, 0.0), (0.06, 0.0), (0.2, 1.0), (0.6, 1.0), (0.74, 0.0), (1.0, 0.0)])
    nib = 0.5 + 0.5 * math.sin(TAU * 12 * x)                       # twelve nibbles a loop (seamless)
    chew = curve(x, [(0.0, 0.0), (0.62, 0.0), (0.7, 1.0), (0.9, 1.0), (0.98, 0.0), (1.0, 0.0)])
    glance = curve(x, [(0.0, 0.0), (0.74, 0.0), (0.8, 1.0), (0.9, 1.0), (0.97, 0.0), (1.0, 0.0)])
    trunk = C.has(R.TRUNK[0])
    if trunk:
        down = _pluck(C, P, x)
        glance = 0.0
    elif C.has("neck"):
        C.add(P, "neck", C.toward("neck", (1, 0, -1), 44 * down))
        C.add(P, "head", C.E("head", 0, 26 * down + 5 * nib * down, 0))
    elif C.has("head"):
        C.add(P, "head", C.E("head", 0, 40 * down + 5 * nib * down, 0))      # no neck: the head alone, deeper
    for b in ("muzzle", "snout", "nose", "jaw"):                    # the mouth works while it chews
        if C.has(b):
            C.add(P, b, C.E(b, 0, 4 * (0.5 + 0.5 * math.sin(TAU * 8 * x)) * (down + chew), 0))
    if C.has("head") and not trunk:
        C.add(P, "head", C.E("head", 4 * glance, 0, 22 * glance + 3 * chew * math.sin(TAU * 8 * x)))
    for b in C.pair("ear"):
        if C.info[b]["c"].length > 4.0:                              # big ears (elephant): a slow fan, out of step
            ph = 0.0 if C.info[b]["side"] == "l" else 0.3
            C.add(P, b, C.E(b, 0, 0, 9 * math.sin(TAU * (2 * x + ph))))
            continue
        C.add(P, b, C.toward(b, (0, -1, -0.3), 12 * down))          # ears droop a little while it eats, perk after
        C.add(P, b, C.toward(b, (-1, 0, 0), 14 * bump(x, 0.8, 0.04)))
    _tail(C, P, t, 9, k=2)
    _alive(C, P, t, 0.4, head=False, ears=False, tail=False)
    return P


def a_trot(C, t):
    """The walk's gait (diagonal pairs; two legs for a bird, a sprawl for a lizard) with longer strides at twice the
    cadence, the body bouncing twice a stride and riding a little nose down."""
    T = VIDEO["trot"]
    keys = ("leg_swing", "leg_swing_knee", "knee_fold", "leg_swing_biped", "knee_fold_biped")
    keep = {k: R.RIG[k] for k in keys}
    R.RIG.update(leg_swing=keep["leg_swing"] * T["swing"], leg_swing_knee=keep["leg_swing_knee"] * T["swing"],
                 knee_fold=keep["knee_fold"] * T["fold"], leg_swing_biped=keep["leg_swing_biped"] * T["swing"],
                 knee_fold_biped=keep["knee_fold_biped"] * T["fold"])
    try:
        P = R.a_walk(C, t)
    finally:
        R.RIG.update(keep)
    th0 = TAU * C.cyc * t / C.N
    P.hop += T["bounce"] * C.length * (0.5 + 0.5 * math.cos(2 * th0))
    for b in ("tail", "tail_tip"):
        if C.has(b):
            C.add(P, b, C.toward(b, (0, 0, 1), 6 * math.sin(2 * th0 - 0.6)))
    for b in C.pair("ear"):
        C.add(P, b, C.toward(b, (-1, 0, -0.2), 8 * math.sin(2 * th0 + 1.0)))
    return P


def a_peck(C, t):
    """Three quick dips to the ground (two close together, then one), the body tipping forward with each, the legs kept
    upright; a glance to one side and then the other between them."""
    P, N = Pose(C.I3), C.N
    x = (t % N) / N
    dip = sum(bump(x, c, 0.032) for c in (0.16, 0.3, 0.66))
    glance = curve(x, [(0.0, 0.0), (0.38, 0.0), (0.44, 1.0), (0.54, 1.0), (0.58, 0.0), (0.74, 0.0), (0.8, -1.0),
                       (0.92, -1.0), (0.98, 0.0), (1.0, 0.0)])
    tip = 14 * dip
    P.body = C.Eb(0, tip, 0)
    _counter(C, P, tip)
    if C.has("neck"):
        C.add(P, "neck", C.toward("neck", (1, 0, -1), 30 * dip))
        C.add(P, "head", C.E("head", 0, 24 * dip, 0))
    elif C.has("head"):
        C.add(P, "head", C.E("head", 0, 36 * dip, 0))
    if C.has("head"):
        C.add(P, "head", C.E("head", 6 * glance, 0, 26 * glance))
    for b in ("tail", "tail_tip"):
        if C.has(b):
            C.add(P, b, C.toward(b, (0, 0, 1), 12 * dip))
    for b in C.pair("wing"):
        if not C.spread(b):
            C.add(P, b, C.toward(b, (0, -1, 0.6), 8 * dip))
    _alive(C, P, t, 0.3, head=False)
    return P


def a_look(C, t):
    """A look round: the head (and the neck) turns to one side and holds, turns to the other side and holds, comes back
    to the front; it tilts towards where it looks, the ears perk at each turn, the tail sways."""
    P, N = Pose(C.I3), C.N
    x = (t % N) / N
    side = curve(x, [(0.0, 0.0), (0.06, 0.0), (0.18, 1.0), (0.4, 1.0), (0.54, -1.0), (0.78, -1.0), (0.9, 0.0),
                     (1.0, 0.0)])
    yaw, tilt = 34 * side, 7 * side
    lift = 4 * (bump(x, 0.18, 0.05) + bump(x, 0.54, 0.05))         # a small lift of the chin as it turns
    # a neck shares the turn; a lion's mane carries its head (the head is the mane's child), so the two turn together
    share = (("neck", 0.35), ("head", 0.65)) if C.has("neck") else \
        (("mane", 0.75), ("head", 0.25)) if C.has("mane") else (("head", 1.0),)
    for b, k in share:
        if C.has(b):
            C.add(P, b, C.E(b, tilt * k, -lift * k, yaw * k))
    if C.has("torso"):
        C.add(P, "torso", C.E("torso", 0, 0, 0.25 * yaw))
    for b in C.pair("ear"):
        perk = bump(x, 0.2, 0.05) + bump(x, 0.56, 0.05)
        C.add(P, b, C.toward(b, (-1, 0, 0), 16 * perk))
    R._trunk(C, P, t, curl=0.5, sway=0.8)
    _tail(C, P, t, 7)
    for b in C.pair("wing"):
        if not C.spread(b):
            C.add(P, b, C.toward(b, (0, -1, 0.6), 10 * bump(x, 0.54, 0.04)))
    return P


def a_paddle(C, t):
    """Afloat (a duck on a pond, Nilant's swim for a bird): the feet paddle in turn under the body, each folding on its
    way forward; the body bobs with each stroke and rolls slowly; the head nods with the strokes, the tail wags."""
    P, N = Pose(C.I3), C.N
    th = TAU * VIDEO["cycles"].get("paddle", 2) * t / N
    th1 = TAU * t / N
    for b in C.pair("leg"):
        ph = 0.0 if C.info[b]["side"] == "l" else math.pi
        C.add(P, b, C.E(b, 0, -26 * math.sin(th + ph), 0))
    for b in C.pair("foot"):
        ph = 0.0 if C.info[b]["side"] == "l" else math.pi
        C.add(P, b, C.E(b, 0, 24 * max(0.0, math.cos(th + ph)), 0))
    P.body = C.Eb(2.5 * math.sin(th1), 1.5 * math.sin(2 * th + 0.4), 3 * math.sin(th1 + 0.8))
    if C.has("head"):
        C.add(P, "head", C.E("head", 0, 4 * math.sin(2 * th + 0.9), 0))
    _tail(C, P, t, 10, k=2)
    _alive(C, P, t, 0.6, tail=False)
    return P


VIDEO_ACTIONS = dict(graze=a_graze, trot=a_trot, peck=a_peck, look=a_look, paddle=a_paddle)
ACTIONS = dict(R.ACTIONS, **VIDEO_ACTIONS)        # the whole library a video asset may ask for (vf.py check)
PLANS = R.PLANS


def setup(fps=None):
    """Add the video acts to vf_rig's library and key every action at `fps` (None: vf_standards.MOTION's 24)."""
    R.ACTIONS.update(VIDEO_ACTIONS)
    frames = dict(R.RIG["frames"], **VIDEO["frames"])
    R.RIG["cycles"] = dict(R.RIG.get("cycles", {}), **VIDEO["cycles"])
    k = float(fps or BASE_FPS) / BASE_FPS
    R.RIG["frames"] = {n: (v if n == "pose" else max(2, round(v * k))) for n, v in frames.items()}
    R.RIG["fps"] = int(fps or BASE_FPS)
    if k != 1.0:                                        # a per-animal motion.frames is written at 24 fps too
        build = R.build_rig

        def build_rig(grid, look_offset, motion):
            m = dict(motion)
            if m.get("frames"):
                m["frames"] = {n: max(2, round(v * k)) for n, v in m["frames"].items()}
            return build(grid, look_offset, m)
        R.build_rig = build_rig
    R.log(f"video motions: {', '.join(VIDEO_ACTIONS)} added; actions keyed at {R.RIG['fps']} fps")


def main():
    job = json.load(open(sys.argv[sys.argv.index("--") + 1], encoding="utf-8"))
    setup((job.get("motion") or {}).get("fps"))
    R.main()


if __name__ == "__main__":
    main()
