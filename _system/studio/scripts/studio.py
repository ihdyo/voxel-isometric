"""Voxel Isometric · studio: the one program behind _for human_/voxel.bat (build, render, package, copy out, approve, check,
set up). The look of Nilant's footage_cli: an ASCII header, boxes, bars, single-key hotkeys.

Press the key shown in [brackets] on the home screen (no Enter needed; Settings > K rebinds every key):

    RENDER    B build .blend      L LOW previews + rigs + loops      U ULTRA masters + loop      R rig + GIF loops
    PUBLISH   P package (GIF, cards, stock JPEG, CSVs, zip)          E export: copy the chosen files to a folder
    MANAGE    A approve previews / finals     N new animal     1 one animal, any step
    CHECK     D dashboard of every animal     F one animal's files     V verify everything
    TOOLS     T tools (doctor, registry, lineups, selftest, any vf.py command)     O open a folder
              S settings (paths, export folder, look, hotkeys)     H help     Q quit

Every job opens the same screen: WHICH animals (the ones that still need it, all of them, or a hand-picked list:
numbers, ranges, codes, names, filters) and WHAT (checkboxes; force, LOW, jobs, shut down when finished). The choices
are remembered in _for human_/module/options.json, every variable you set in _for human_/module/settings.json (both
this PC's, git-ignored); the ASCII header is _for human_/module/header.txt (edit it, it is only text).

Without the menu (every option on the command line; `voxel.bat <command> --help`):
    voxel.bat status | files <code> | verify | doctor | new "<Common>" "<Genus species>"
    voxel.bat build   [codes|ranges|all] [--force]
    voxel.bat preview [codes|ranges|all] [--stills] [--force] [--rig-force] [--jobs N]
    voxel.bat final   [codes|ranges|all] [--parts dyn,block,loop] [--low] [--force]
    voxel.bat package [codes|ranges|all] [--preset full|stock|pdf|gif|gumroad | --parts gif,card_en,card_id,stock,csv,zip,registry]
                      [--low] [--force]
    voxel.bat rig     [codes|ranges|all] [--force] [--no-preview] [--jobs N] [--lineups]
    voxel.bat collect [codes|ranges|all] [--to DIR] [--preset all|stock|pdf|gif|gumroad|masters | --parts dyn,block,gif,stock,card_en,card_id,zip,csv]
                      [--layout animal|flat|type] [--overwrite newer|always|never] [--open]
    voxel.bat approve [codes|ranges|all] [--stage preview|final]
    voxel.bat set [key [value]] | get [key]            (every setting; `set` alone lists them)
    voxel.bat vf <anything>                            (passes the rest to vf.py)
    voxel.bat <code> [preview|final|package]           (the older short form)
Without codes a command takes the animals that still need it; `all` takes every animal it can run on.

Blender renders (and Pillow lays the cards). No internet. Pause any time with Ctrl+C or by closing the window:
finished images are kept, and the next run skips them.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vflib as VL  # noqa: E402
import vf  # noqa: E402
import render_art as ART  # noqa: E402
import render_jobs as RJ  # noqa: E402

try:
    import msvcrt                                           # single key presses (Windows console)
except ImportError:                                         # pragma: no cover
    msvcrt = None

ST = VL.ST
OPTIONS_FILE = os.path.join(VL.MODULE, "options.json")
HEADER_FILE = os.path.join(VL.MODULE, "header.txt")
GUIDE_FILE = os.path.join(VL.HUMAN, "Voxel Isometric · How to Use.md")
VF_PY = os.path.join(VL.HERE, "vf.py")


# ---- every variable: the settings (this table is the one place that defines them) --------------------------------------
# (key, group, label, kind, default, hint, choices)   kind: path (a file), dir (a folder), bool, choice, text
# Stored flat in _for human_/module/settings.json; paths.python lives in module/python_path.txt (voxel.bat reads it first).
SETTINGS = (
    ("paths.voxels", "Paths", "Voxels folder (02 Voxels)", "dir", "", "empty = 02 Voxels beside the scripts; applies next start", None),
    ("paths.blender", "Paths", "Blender (blender.exe)", "path", "", "empty = found automatically (regular installs)", None),
    ("paths.python", "Paths", "Python (python.exe)", "path", "", "needs Pillow, openpyxl, PyMuPDF; voxel.bat finds one itself", None),
    ("paths.export", "Export copy", "Copy files to", "dir", "", "empty or not reachable = the _temp folder in this project", None),
    ("collect.layout", "Export copy", "Folder layout", "choice", "animal", "",
     [("animal", "one folder per animal"), ("flat", "everything in one folder"), ("type", "one folder per kind (gif, pdf, ...)")]),
    ("collect.overwrite", "Export copy", "When a file is already there", "choice", "newer", "",
     [("newer", "replace if different"), ("always", "always replace"), ("never", "keep what is there")]),
    ("collect.after_package", "Export copy", "Copy right after Package", "bool", False, "uses the same folder and layout", None),
    ("collect.open", "Export copy", "Open the folder when copied", "bool", True, "", None),
    ("render.jobs", "Render", "Rigs at the same time", "choice", 3, "more is faster, and heavier on the PC",
     [(1, "1"), (2, "2"), (3, "3"), (4, "4"), (6, "6")]),
    ("render.confirm", "Render", "Ask before a bigger batch than", "choice", 3, "",
     [(0, "never ask"), (1, "1 animal"), (3, "3 animals"), (5, "5 animals"), (10, "10 animals")]),
    ("ui.color", "Look", "Colours", "choice", "auto", "turn off if the window shows odd characters",
     [("auto", "automatic"), ("on", "always"), ("off", "never")]),
    ("ui.header", "Look", "ASCII header", "choice", "home", "art: module/header.txt",
     [("big", "on every screen"), ("home", "home screen only"), ("bar", "a thin bar only"), ("off", "none")]),
    ("ui.splash", "Look", "Cover (the pixel fox) at start", "bool", True, "", None),
    ("ui.keys", "Look", "Menu keys", "choice", "instant", "",
     [("instant", "one key, no Enter"), ("enter", "type the key, then Enter")]),
    ("ui.pause", "Look", "Wait for Enter after a step", "bool", True, "", None),
)
SETTING = {s[0]: s for s in SETTINGS}
PYTHON_TXT = "python_path.txt"

# the hotkeys: (action, default key, label, group). Rebind in Settings > K (stored as hotkey.<action>).
ACTIONS = (
    ("build", "B", "Build .blend files", "RENDER"),
    ("preview", "L", "LOW previews, rigs, loops", "RENDER"),
    ("final", "U", "ULTRA masters + loop", "RENDER"),
    ("rig", "R", "Rig + GIF loops", "RENDER"),
    ("package", "P", "Package: GIF, cards, stock", "PUBLISH"),
    ("collect", "E", "Export: copy files out", "PUBLISH"),
    ("approve", "A", "Approve previews / finals", "MANAGE"),
    ("new", "N", "New item", "MANAGE"),
    ("one", "1", "One animal, any step", "MANAGE"),
    ("status", "D", "Dashboard: every animal", "CHECK"),
    ("files", "F", "One animal's files", "CHECK"),
    ("verify", "V", "Verify everything", "CHECK"),
    ("tools", "T", "Tools: doctor, registry...", "TOOLS"),
    ("open", "O", "Open a folder", "TOOLS"),
    ("settings", "S", "Settings", "TOOLS"),
    ("help", "H", "Help and hotkeys", "TOOLS"),
    ("quit", "Q", "Quit", "TOOLS"),
)
ACTION = {a[0]: a for a in ACTIONS}


def cfg(key):
    """A setting's value: what settings.json holds, else the default."""
    kind, default = SETTING[key][3], SETTING[key][4]
    if key == "paths.python":
        return VL.read_text(PYTHON_TXT)
    v = VL.read_settings().get(key, default)
    choices = SETTING[key][6]
    if kind == "choice" and v not in [x for x, _ in choices]:
        return default
    if kind == "bool":
        return bool(v)
    return v if v is not None else default


def set_cfg(key, value):
    """Stores one setting ('' or None = back to the default)."""
    if key == "paths.python":
        os.makedirs(VL.MODULE, exist_ok=True)
        open(os.path.join(VL.MODULE, PYTHON_TXT), "w", encoding="utf-8").write((value or "") + "\n")
        return
    data = VL.read_settings()
    if value in ("", None):
        data.pop(key, None)
    else:
        data[key] = value
    VL.write_settings(data)


def hotkey(action):
    v = str(VL.read_settings().get("hotkey." + action) or "").strip()
    return (v if len(v) == 1 else ACTION[action][1]).upper()


def key_map():
    return {hotkey(a[0]).lower(): a[0] for a in ACTIONS}


_RUN_DEST = [None]                                           # --to DIR on the command line: this run only


def set_run_dest(path):
    _RUN_DEST[0] = os.path.abspath(path.strip('"'))


def export_dir(create=True):
    """(folder, note): the folder the export copy writes to. paths.export when it can be made, else _temp in the project.
    `create=False` only looks (the screens ask often): nothing is made."""
    want = _RUN_DEST[0] or str(cfg("paths.export") or "").strip().strip('"')
    note = ""
    if want:
        want = os.path.abspath(want)
        if not create:
            if os.path.isdir(want) or os.path.isdir(os.path.dirname(want)):
                return want, ""
            return VL.TEMP_DIR, ""
        try:
            os.makedirs(want, exist_ok=True)
            return want, ""
        except OSError as e:
            note = f"{want} is not reachable ({e.strerror or e}): using the _temp folder instead"
    if create:
        os.makedirs(VL.TEMP_DIR, exist_ok=True)
    return VL.TEMP_DIR, note


def _open_path(path):
    """Opens a folder (or file) in Explorer; quietly does nothing where that is not possible."""
    try:
        os.startfile(path)                                  # noqa: windows only
    except (AttributeError, OSError):
        pass


def _width():
    return max(80, min(100, shutil.get_terminal_size((100, 40)).columns - 1))


W = _width()                                               # the width everything is laid out to


def _vt():
    """Turns on ANSI colours in the Windows console; False when the output cannot show them."""
    if os.name != "nt":
        return sys.stdout.isatty()
    try:
        import ctypes
        k = ctypes.windll.kernel32
        h = k.GetStdHandle(-11)
        mode = ctypes.c_ulong()
        if not k.GetConsoleMode(h, ctypes.byref(mode)):
            return False
        return bool(k.SetConsoleMode(h, mode.value | 0x0004))
    except Exception:
        return False


COLOR = _vt()
if cfg("ui.color") == "off":
    COLOR = False
elif cfg("ui.color") == "on":
    COLOR = True
try:
    "█░●✓▶─╭╮╰╯│".encode(sys.stdout.encoding or "utf-8")
    BLOCK, SHADE, DOT, TICK, PLAY, LINE = "█", "░", "●", "✓", "▶", "─"
    BOX = dict(tl="╭", tr="╮", bl="╰", br="╯", h="─", v="│")
    ON, OFF, RADIO = "[x]", "[ ]", "◉"
except Exception:
    BLOCK, SHADE, DOT, TICK, PLAY, LINE = "#", ".", "o", "+", ">", "-"
    BOX = dict(tl="+", tr="+", bl="+", br="+", h="-", v="|")
    ON, OFF, RADIO = "[x]", "[ ]", "(o)"

_CODES = {"b": "1", "red": "31", "green": "32", "yellow": "33", "blue": "34", "magenta": "35", "cyan": "36",
          "white": "97", "grey": "90", "bgblue": "44"}


def c(text, *styles):
    if not COLOR or not styles:
        return text
    return "\x1b[" + ";".join(_CODES[s] for s in styles) + "m" + text + "\x1b[0m"


def _plain(s):
    return re.sub(r"\x1b\[[0-9;]*m", "", s)


def pad(s, width):
    """Pads coloured text to a visible width."""
    return s + " " * max(0, width - len(_plain(s)))


def clip(s, width):
    """Cuts plain text to a width with an ellipsis."""
    return s if len(s) <= width else s[:max(0, width - 1)] + "…"


def bar(frac, width=26, colour="green"):
    n = int(round(max(0.0, min(1.0, frac)) * width))
    return c(BLOCK * n, colour) + c(SHADE * (width - n), "grey")


def cls():
    os.system("cls" if os.name == "nt" else "clear")


def rule():
    print("  " + c(LINE * (W - 2), "grey"))


def say(text, colour=None):
    print("  " + (c(text, colour) if colour else text))


def box(title, body, width, colour="cyan"):
    """A rounded box with a coloured title in its top edge: [lines]."""
    h, v = BOX["h"], BOX["v"]
    t = f" {title} " if title else ""
    top = c(BOX["tl"] + h, colour) + c(t, colour, "b") + c(h * max(0, width - 3 - len(t)) + BOX["tr"], colour)
    lines = [top]
    for ln in body:
        lines.append(c(v, colour) + " " + pad(ln, width - 4) + " " + c(v, colour))
    lines.append(c(BOX["bl"] + h * (width - 2) + BOX["br"], colour))
    return lines


def side_by_side(left, right, gap=2):
    """Two boxes (lists of lines) next to each other, the shorter one padded."""
    lw = max(len(_plain(x)) for x in left)
    out = []
    for i in range(max(len(left), len(right))):
        a = left[i] if i < len(left) else " " * lw
        b = right[i] if i < len(right) else ""
        out.append("  " + pad(a, lw) + " " * gap + b)
    return out


_BLENDER = []


def blender_label():
    if not _BLENDER:
        try:
            _BLENDER.append(os.path.basename(os.path.dirname(VL.blender_exe())).replace("blender-", "").split("-windows")[0])
        except SystemExit:
            _BLENDER.append("Blender not found")
        except Exception:
            _BLENDER.append("Blender")
    return _BLENDER[0]


def banner_lines():
    """The ASCII header (_for human_/module/header.txt, any text you like) in a gradient from orange to teal, centred."""
    try:
        raw = [ln.rstrip() for ln in open(HEADER_FILE, encoding="utf-8").read().splitlines()]
    except OSError:
        raw = ["VOXEL ISOMETRIC"]
    while raw and not raw[0]:
        raw.pop(0)
    while raw and not raw[-1]:
        raw.pop()
    if not raw:
        return []
    w = max(len(x) for x in raw)
    a, b = (255, 160, 60), (45, 212, 191)
    out = []
    for ln in raw:
        if COLOR:
            s = "".join(ART._paint(ch, ART._mix(a, b, min(1.0, max(0.0, (i / max(1, w - 1) - 0.35) / 0.3))), True) if ch != " " else " "
                        for i, ch in enumerate(ln))
        else:
            s = ln
        out.append(" " * max(0, (W - w) // 2) + s)
    return out


_HH = [0]                                                   # lines the last header() drew (the pickers size their pages by it)


def header(title="", home=False):
    """Clears the screen and draws the ASCII header (ui.header: big = every screen, home = the home screen) and the bar."""
    cls()
    mode = cfg("ui.header")
    drawn = 0
    if mode == "big" or (mode == "home" and home):
        for ln in banner_lines():
            print(ln)
            drawn += 1
        tag = "isometric voxel art  ·  fauna, flora and more  ·  built, rigged and animated in Blender  ·  offline  ·  powered by ihdyo"
        print(" " * max(0, (W - len(tag)) // 2) + c(tag, "grey"))
        drawn += 1
    if mode != "off":
        left = "  VOXEL ISOMETRIC" + (f"  {PLAY}  {title}" if title else "")
        right = f"{blender_label()}  offline  "
        left = left[:W - len(right) - 2]                   # a long title never runs into the right-hand label
        print(c(left.ljust(W - len(right)) + right, "b", "white", "bgblue"))
        drawn += 1
    elif title:
        print("  " + c(title, "b"))
        drawn += 1
    print()
    _HH[0] = drawn + 1


def ask(prompt, default=""):
    try:
        v = input("  " + c(prompt, "b") + " ").strip()
    except EOFError:
        print("\n  (no more input: quitting)")
        raise SystemExit(0)
    return v or default


def getkey(prompt):
    """One key press without Enter (ui.keys = instant, in a real console); otherwise a typed line. Lower case; '' = Enter."""
    if cfg("ui.keys") != "instant" or msvcrt is None or not sys.stdin.isatty():
        return ask(prompt)[:1].lower() if False else ask(prompt).lower()
    sys.stdout.write("  " + c(prompt, "b") + " ")
    sys.stdout.flush()
    while True:
        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):                          # arrows, function keys: a second code follows; ignore
            msvcrt.getwch()
            continue
        if ch == "\x03":
            raise KeyboardInterrupt
        if ch == "\x1a":
            raise SystemExit(0)
        if ch == "\r":
            print()
            return ""
        if ch.isprintable():
            print(ch)
            return ch.lower()


def wait(text="Enter to go back"):
    if cfg("ui.pause"):
        ask(c(text, "grey"))


def hm(sec):
    return f"{sec / 3600:.1f} h" if sec >= 5400 else f"{max(1, round(sec / 60))} min" if sec >= 45 else f"{max(1, round(sec))} s"


# ---- remembered choices ----------------------------------------------------------------------------------------------
def load_options():
    try:
        return json.load(open(OPTIONS_FILE, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_options(job, values):
    data = load_options()
    data[job.key] = {k: v for k, v in values.items() if k in {o["id"] for o in job.options}}
    try:
        os.makedirs(VL.MODULE, exist_ok=True)
        with open(OPTIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=1)
    except OSError:
        pass


# ---- what every animal looks like right now ---------------------------------------------------------------------------
def n_items():
    import package as PK
    return len(PK.EXPORT["items"])


def state(d):
    an = VL.load(d)
    has_model = os.path.exists(os.path.join(d, "blender", "model.py"))
    bs = vf.build_state(d, an)[0] if has_model else "no model"
    low = sum(os.path.exists(t["final"]) for t in vf.targets(an, "LOW", d)[0])
    import package as PK
    ult = sum(os.path.exists(PK.export_file(d, an["code"], s)) for s, _, _ in PK.EXPORT["items"])
    ap = an.get("approvals") or {}                 # ult: the items of the export package (masters, GIF, cards)
    return an, bs, low, ult, ap


def colour_of(bs, low, ult, ap):
    if bs in ("missing", "no model"):
        return "grey"
    if bs == "stale":
        return "red"
    if ap.get("final") and ult == n_items():
        return "green"
    if ap.get("preview"):
        return "yellow" if ult < n_items() else "green"
    return "blue" if low == 6 else "cyan"


def collect(show=True, label="Reading animals"):
    """Every animal's state, with a 'reading' counter on one line (it takes a few seconds: it hashes the models)."""
    dirs, rows = VL.animal_dirs(), []
    for i, d in enumerate(dirs, 1):
        if show:
            sys.stdout.write(f"\r\x1b[2K  {c(VL.SPIN[i % len(VL.SPIN)], 'magenta')} {c(label, 'b')} "
                             f"{bar(i / len(dirs), 14)} {i}/{len(dirs)}")
            sys.stdout.flush()
        rows.append((d, *state(d)))
    if show:
        sys.stdout.write("\r\x1b[2K")
    return rows


def package_pending(rows):
    """(animals, seconds) the offline package still has to build: rendered, and an output missing or out of date."""
    n = sum(vf.package_state(d, an) == "todo" for d, an, *_ in rows)
    return n, n * sum(sec for _, sec in vf.PACKAGE_STEPS)


def pending(rows, profile):
    """(images, seconds) still to render at a profile, from the same rule the renderer uses."""
    n, secs = 0, 0.0
    for d, an, bs, low, ult, ap in rows:
        if bs != "current" or (profile == "ULTRA" and not ap.get("preview")):
            continue
        if profile == "ULTRA":                     # the two 4096 masters and the loop, by the rule `final` uses
            plan = vf.final_plan(d, an)
            n, secs = n + len(plan), secs + sum(sec for _, sec in plan)
            continue
        try:
            ests = vf.todo_of(d, an, profile)[1]
        except OSError:
            continue
        n, secs = n + len(ests), secs + sum(ests)
    return n, secs


def summary(rows):
    n = max(1, len(rows))
    built = sum(r[2] == "current" for r in rows)
    stale = sum(r[2] == "stale" for r in rows)
    prev = sum(r[3] == 6 for r in rows)
    appr = sum(bool(r[5].get("preview")) for r in rows)
    fin = sum(r[4] == n_items() for r in rows)
    print(f"  {c('Animals', 'b')}    {bar(built / n)}  {c(f'{built} of {len(rows)}', 'b')} built"
          + (c(f", {stale} stale: choose 1", "red", "b") if stale else ""))
    print(f"  {c('Previews', 'b')}   {bar(prev / n, colour='blue')}  {c(f'{prev} of {len(rows)}', 'b')} with six LOW images"
          f"  {c(f'({appr} approved)', 'grey')}")
    print(f"  {c('Finals', 'b')}     {bar(fin / n, colour='magenta')}  {c(f'{fin} of {len(rows)}', 'b')} with the whole export package"
          f"  {c('(masters 4096 px, loop, cards)', 'grey')}")
    ult_n, ult_s = pending(rows, "ULTRA")
    pkg_n, pkg_s = package_pending(rows)
    if ult_n:
        print(f"  {c('Next', 'b')}       {c(f'{ult_n} ULTRA render(s)', 'yellow')} waiting for approved animals, "
              f"{c('roughly ' + hm(ult_s * 1.0), 'yellow')}")
    elif appr and pkg_n == 0:
        print(f"  {c('Next', 'b')}       {c(TICK + ' every approved animal has its export package', 'green')}")
    elif appr:
        print(f"  {c('Next', 'b')}       {c(TICK + ' every approved animal is rendered', 'green')}")
    else:
        print(f"  {c('Next', 'b')}       {c('approve a preview (vf.py approve <code> preview) before an ULTRA render', 'grey')}")
    if pkg_n:
        print(f"  {c('Package', 'b')}    {c(f'{pkg_n} animal(s) rendered', 'yellow')}, ready for the loop GIF, cards and stock JPEG, "
              f"{c('roughly ' + hm(pkg_s) + ': press P', 'yellow')}")
    print()


def legend():
    items = (("done", "green"), ("approved, final to render", "yellow"), ("LOW preview", "blue"), ("built", "cyan"),
             ("stale: build again", "red"), ("not built", "grey"))
    print("  " + "   ".join(c(f"{DOT} {t}", col) for t, col in items))


def screen_status(rows=None):
    header("Animal status")
    rows = rows or collect()
    legend()
    rule()
    print(c(f"    {'code':<7} {'animal':<20} {'.blend':<8} {'LOW':<4} {'approved':<11} {'export'}", "grey"))
    for d, an, bs, low, ult, ap in rows:
        col = colour_of(bs, low, ult, ap)
        ub = c(BLOCK * ult, "green") + c(SHADE * (n_items() - ult), "grey")
        print(f"  {c(DOT, col)} {an['code']:<7} {an['common'][:20]:<20} {pad(c(bs, col), 8)} {low}/6  "
              f"{(ap.get('preview') or '-'):<11} {ub} {ult}/{n_items()}"
              + (c(f"  final {ap['final']}", "green") if ap.get("final") else ""))
    rule()
    say(c("Colours show each animal's state. Choose 'One animal's files' for its files.", "grey"))
    vf.write_render_readme()


def files_of(code=None):
    header("One animal's files")
    d = VL.find(code or ask("Animal code (e.g. 000001):"))
    an, bs, low, ult, ap = state(d)
    col = colour_of(bs, low, ult, ap)
    say(f"{c(an['code'] + ' · ' + an['common'], 'b')} {c('(' + an['scientific'] + ')', 'grey')}   "
        f"status {c(an['status'], col)}, .blend {c(bs, col)}")
    rule()
    import package as PK
    import stock as SK
    files = [(PK.export_file(d, an["code"], s), what) for s, _, what in PK.EXPORT["items"]]
    files.append((SK.stock_file(d, an["code"]), "stock JPEG: the dynamic master for stock sites"))
    files.append((SK.zip_file(d, an), "Gumroad zip"))
    for p, what in files:
        ok = os.path.exists(p)
        size = f", {os.path.getsize(p) // 1024:,} KB" if ok else ""
        say(f"{c(TICK if ok else DOT, 'green' if ok else 'grey')} {os.path.basename(p)}{c('  ' + what + size, 'grey')}")
    rule()
    say(c("LOW preview: " + VL.rel(os.path.join(VL.CACHE, "preview", an["code"])), "grey"))


# ---- running things ---------------------------------------------------------------------------------------------------
def run(label, fn):
    t = time.time()
    try:
        fn()
        say(f"{c(TICK, 'green')} {label}: done in {c(VL.hms(time.time() - t), 'b')}")
        return True
    except KeyboardInterrupt:
        VL.LIVE.stop()
        print()
        say(f"{label}: paused (finished images are kept; run it again to carry on)", "yellow")
    except SystemExit as e:
        VL.LIVE.stop()
        say(f"{label}: {e}", "red")
    return False


# ---- the jobs: what each step asks and does ---------------------------------------------------------------------------
def _has_model(d):
    return os.path.exists(os.path.join(d, "blender", "model.py"))


def _rig_current(d, an):
    try:
        return vf.rig_state(d, an)[0] == "current"
    except Exception:
        return False


def _opt(id_, label, hint="", default=False, kind="check", choices=None, group="Options"):
    return dict(id=id_, label=label, hint=hint, default=default, kind=kind, choices=choices or [], group=group)


def _parts_of(values, ids):
    return [i for i in ids if values.get(i)]


class Job:
    """One render step: its options, who can run it, who still needs it, how long it takes and what it runs."""

    def __init__(self, key, title, blurb, options, classify, estimate, runner, presets=(), info=None, confirm=None):
        self.key, self.title, self.blurb, self.options = key, title, blurb, options
        self.classify, self.estimate, self.runner, self.presets = classify, estimate, runner, presets
        self.info = info                                    # values -> [lines] shown under the animals (the export folder)
        self.confirm = confirm                              # a word the human must type before it runs (approvals)

    def defaults(self):
        saved = load_options().get(self.key, {})
        vals = {}
        for o in self.options:
            v = saved.get(o["id"], o["default"])
            if o["kind"] == "choice" and v not in [x for x, _ in o["choices"]]:
                v = o["default"]
            vals[o["id"]] = v
        return vals


SHUTDOWN = _opt("shutdown", "Shut this PC down when it finishes", "60 seconds to cancel: shutdown /a", False,
                group="When it finishes")


def _build_job():
    def classify(r, v):
        d, an, bs = r[0], r[1], r[2]
        if not _has_model(d):
            return "blocked", "no model.py"
        return ("todo", bs) if bs in ("missing", "stale") or v["force"] else ("done", "built")

    def estimate(rows, v):
        return sum(30 for r in rows if classify(r, v)[0] == "todo") + 2 * len(rows)

    def runner(rows, v):
        return RJ.build_many(rows, force=v["force"])
    return Job("build", "Build .blend", "model.py to the editable .blend, with its six LOW-review scenes.",
               [_opt("force", "Rebuild even if current", "ignores the build stamp")], classify, estimate, runner)


def _preview_job():
    def classify(r, v):
        d, an, bs, low = r[0], r[1], r[2], r[3]
        if not _has_model(d):
            return "blocked", "no model.py"
        if v["force"] or bs != "current" or low < 6 or (not v["stills"] and not _rig_current(d, an)):
            return "todo", "needs it"
        return "done", "previewed"

    def estimate(rows, v):
        t = 0.0
        for r in rows:
            try:
                t += sum(vf.todo_of(r[0], r[1], "LOW", v["force"])[1])
            except OSError:
                t += 25
            if not v["stills"]:
                t += 90 / max(1, int(v["jobs"]))
        return t

    def runner(rows, v):
        return RJ.preview_many(rows, force=v["force"], stills=v["stills"], rig_force=v["rig_force"], jobs=int(v["jobs"]))
    return Job("preview", "LOW previews", "Six LOW review images and a contact sheet, then the rig, the rig check and the loops.",
               [_opt("stills", "Stills only", "skip the rig and the GIF loops"),
                _opt("force", "Render again even if current"),
                _opt("rig_force", "Rig again even if current", "rebuilds the rig and the GIF loops"),
                _opt("jobs", "Rigs at the same time", "more is faster, and heavier on the PC", cfg("render.jobs"), "choice",
                     [(1, "1"), (2, "2"), (3, "3"), (4, "4"), (6, "6")])],
               classify, estimate, runner)


def _rig_job():
    def classify(r, v):
        d, an = r[0], r[1]
        if not _has_model(d):
            return "blocked", "no model.py"
        return ("done", "rig current") if _rig_current(d, an) and not v["force"] else ("todo", "needs it")

    def estimate(rows, v):
        n = sum(classify(r, v)[0] == "todo" for r in rows)
        return n * 90 / max(1, int(v["jobs"]))

    def runner(rows, v):
        return RJ.rig_many(rows, force=v["force"], no_preview=v["no_preview"], jobs=int(v["jobs"]), lineups=v["lineups"])
    return Job("rig", "Rig + GIF loops", "The armature, the rig check and the looping previews.",
               [_opt("force", "Rig again even if current"),
                _opt("no_preview", "No GIF loops", "the rig and its check only"),
                _opt("lineups", "Redraw the lineup sheets", "T-pose and motion sheets in 02 Voxels/01 Fauna/_preview"),
                _opt("jobs", "Rigs at the same time", "", cfg("render.jobs"), "choice", [(1, "1"), (2, "2"), (3, "3"), (4, "4"), (6, "6")])],
               classify, estimate, runner)


def _final_job():
    ids = [p[0] for p in RJ.FINAL_PARTS]

    def parts(v):
        return _parts_of(v, ids)

    def classify(r, v):
        d, an = r[0], r[1]
        if not _has_model(d):
            return "blocked", "no model.py"
        if not v["low"] and not (an.get("approvals") or {}).get("preview"):
            return "blocked", "no preview approval"
        if not parts(v):
            return "done", "nothing chosen"
        plan = vf.final_plan(d, an, low=v["low"], force=v["force"], parts=parts(v))
        return ("todo", ", ".join(w for w, _ in plan)) if plan else ("done", "rendered")

    def estimate(rows, v):
        return sum(sec for r in rows if classify(r, v)[0] == "todo"
                   for _, sec in vf.final_plan(r[0], r[1], low=v["low"], force=v["force"], parts=parts(v)))

    def runner(rows, v):
        return RJ.final_many(rows, parts=parts(v), low=v["low"], force=v["force"])
    opts = [_opt(p[0], p[1], p[2], True, group="What to render") for p in RJ.FINAL_PARTS]
    opts += [_opt("force", "Render again even if current"),
             _opt("low", "LOW test render", "same set at LOW into the cache: layout tests, no approval needed")]
    presets = (("full", "all three", ids), ("masters", "the two masters", ("dyn", "block")), ("loop", "the loop frames", ("loop",)))
    return Job("final", "ULTRA renders", "The two 4096 masters and the frames of the loop (the GPU part: the RTX 3050).",
               opts, classify, estimate, runner, presets)


def _package_job():
    ids = list(RJ.PART_IDS)

    def parts(v):
        return _parts_of(v, ids)

    def classify(r, v):
        d, an = r[0], r[1]
        if not parts(v):
            return "done", "nothing chosen"
        st = RJ.package_state(d, an, parts(v), v["low"])
        if st == "not rendered":
            return "blocked", "not rendered yet"
        return ("todo", "needs it") if st == "todo" or v["force"] else ("done", "current")

    def estimate(rows, v):
        n = sum(classify(r, v)[0] == "todo" for r in rows)
        return n * RJ.package_seconds([p for p in parts(v) if not v["low"] or p in RJ.LOW_PARTS])

    def runner(rows, v):
        return RJ.package_many(rows, parts=parts(v), low=v["low"], force=v["force"])
    opts = [_opt(p[0], p[1], p[2], True, group="What to build") for p in RJ.PACKAGE_PARTS]
    opts += [_opt("force", "Build again even if current", "otherwise only what is missing or older than its source"),
             _opt("low", "LOW test set", "the GIF and cards from the LOW renders, in the cache (not exported)")]
    presets = tuple((name, label, parts_) for name, label, parts_ in
                    (("full", "full package", RJ.PART_IDS), ("stock", "stock only: JPEG + CSVs + registry", ("stock", "csv", "registry")),
                     ("pdf", "PDF cards only", ("card_en", "card_id")), ("gif", "GIF only", ("gif",)),
                     ("gumroad", "Gumroad bundle: GIF, cards, zip", ("gif", "card_en", "card_id", "zip", "registry"))))
    return Job("package", "Package", "Everything offline after the renders: choose the pieces.",
               opts, classify, estimate, runner, presets)


def _collect_job():
    ids = list(RJ.COLLECT_IDS)

    def parts(v):
        return _parts_of(v, ids)

    def classify(r, v):
        d, an = r[0], r[1]
        if not parts(v):
            return "done", "nothing chosen"
        dest = export_dir(create=False)[0]
        st, found, todo = RJ.collect_state(d, an, parts(v), dest, v["layout"], "always" if v["force"] else v["overwrite"])
        if st == "nothing":
            return "blocked", "nothing rendered yet"
        return ("todo", f"{todo} file(s) to copy") if st == "todo" else ("done", "already there")

    def estimate(rows, v):
        return sum(1 + 0.4 * classify(r, v)[0].count("todo") for r in rows) + len(rows) * 0.5

    def runner(rows, v):
        dest, note = export_dir()
        if note:
            say(note, "yellow")
        out = RJ.collect_many(rows, parts=parts(v), dest=dest, layout=v["layout"], overwrite=v["overwrite"], force=v["force"])
        if cfg("collect.open") and out[0]:
            _open_path(dest)
        return out

    def info(v):
        dest, note = export_dir(create=False)
        return [f"{c('Copy to', 'b')}   {c(dest, 'cyan', 'b')}" + (c("  (the _temp fallback)", "yellow") if dest == VL.TEMP_DIR else "")
                + c("   press D to change the folder", "grey")]
    opts = [_opt(p[0], p[1], p[2], True, group="What to copy") for p in RJ.COLLECT_PARTS]
    opts += [_opt("layout", "Folder layout", "", cfg("collect.layout"), "choice", SETTING["collect.layout"][6], group="Where"),
             _opt("overwrite", "When a file is already there", "", cfg("collect.overwrite"), "choice",
                  SETTING["collect.overwrite"][6], group="Where"),
             _opt("force", "Copy again even if there", "replaces every file", group="Where")]
    return Job("collect", "Export: copy files out", "Copies the finished files to a folder of your choice (Settings, or D here).",
               opts, classify, estimate, runner, RJ.COLLECT_PRESETS, info=info)


def _approve_job():
    def classify(r, v):
        d, an, bs, low, ult, ap = r[:6]
        if v["stage"] == "preview":
            if ap.get("preview"):
                return "done", f"approved {ap['preview']}"
            return ("todo", "LOW preview waiting for you") if low == 6 and bs == "current" else ("blocked", "no current LOW preview yet")
        if not ap.get("preview"):
            return "blocked", "approve the preview first"
        if ult < n_items():
            return "blocked", f"export package incomplete ({ult}/{n_items()})"
        return ("done", f"approved {ap['final']}") if ap.get("final") else ("todo", "finished package waiting for you")

    def runner(rows, v):
        done = []
        for r in rows:
            vf.cmd_approve(type("A", (), dict(code=r[1]["code"], stage=v["stage"]))())
            done.append(r[1]["code"])
        return done, []
    return Job("approve", "Approve", "YOUR decision, recorded in each animal.json: a LOW preview (before any ULTRA render) or the finished animal.",
               [_opt("stage", "Approve", "", "preview", "choice", [("preview", "the LOW preview"), ("final", "the finished animal")],
                     group="What")],
               classify, lambda rows, v: 0.5 * len(rows), runner, confirm="approve")


def make_jobs():
    jobs = {j.key: j for j in (_build_job(), _preview_job(), _final_job(), _package_job(), _rig_job(), _collect_job(),
                               _approve_job())}
    for j in jobs.values():
        if j.key not in ("approve", "collect"):
            j.options.append(SHUTDOWN)
    return jobs


# ---- choosing animals -------------------------------------------------------------------------------------------------
def _matches(row, text):
    d, an = row[0], row[1]
    hay = f"{an['code']} {an['common']} {an.get('scientific', '')}".lower()
    return text.lower() in hay


def apply_selection(text, rows, sel, classes):
    """Applies a line such as '3 5-9 000012 all todo none invert /fox !wolf' to `sel` (a set of codes).
    `classes` is {code: (kind, why)}. Returns a one-line message ('' when nothing to say)."""
    msgs = []
    by_code = {r[1]["code"]: r for r in rows}
    elig = {code for code, (k, _) in classes.items() if k != "blocked"}
    todo = {code for code, (k, _) in classes.items() if k == "todo"}

    def toggle(code):
        if code not in by_code:
            msgs.append(f"no animal {code}")
        elif code not in elig:
            msgs.append(f"{code}: {classes[code][1]}")
        else:
            sel.symmetric_difference_update({code})

    for tok in re.split(r"[,\s]+", text.strip()):
        if not tok:
            continue
        low = tok.lower()
        if low == "all":
            sel |= elig
        elif low == "none":
            sel.clear()
        elif low == "todo":
            sel.clear()
            sel |= todo
        elif low in ("invert", "inv"):
            sel.symmetric_difference_update(elig)
            sel &= elig
        elif low in ("done",):
            sel.clear()
            sel |= {code for code, (k, _) in classes.items() if k == "done"}
        elif tok.startswith("/") and len(tok) > 1:
            sel |= {r[1]["code"] for r in rows if _matches(r, tok[1:]) and r[1]["code"] in elig}
        elif tok.startswith("!") and len(tok) > 1:
            sel -= {r[1]["code"] for r in rows if _matches(r, tok[1:])}
        elif re.fullmatch(r"\d{1,4}-\d{1,4}", tok):
            a, b = (int(x) for x in tok.split("-"))
            for i in range(min(a, b), max(a, b) + 1):
                if 1 <= i <= len(rows):
                    toggle(rows[i - 1][1]["code"])
        elif re.fullmatch(r"\d{5,}-\d{5,}", tok):                 # a range of codes
            a, b = (int(x) for x in tok.split("-"))
            for code in by_code:
                if code.isdigit() and min(a, b) <= int(code) <= max(a, b):
                    toggle(code)
        elif re.fullmatch(r"\d{1,4}", tok):
            i = int(tok)
            if 1 <= i <= len(rows):
                toggle(rows[i - 1][1]["code"])
            else:
                msgs.append(f"no number {i}")
        elif re.fullmatch(r"\d{5,}", tok):
            toggle(tok.zfill(6) if len(tok) < 6 else tok)
        else:
            hits = [r[1]["code"] for r in rows if _matches(r, tok)]
            if hits:
                sel |= {h for h in hits if h in elig}
            else:
                msgs.append(f"'{tok}' matches nothing")
    sel &= elig
    return "; ".join(msgs[:3])


def pick_animals(job, rows, sel, classes):
    """The animal chooser: a paged checklist with a command line under it. Returns the set of chosen codes (or the
    same set unchanged on q)."""
    page, msg = 0, ""
    work = set(sel)
    while True:
        header(f"Choose animals  ·  {job.title}")
        size = max(6, min(40, shutil.get_terminal_size((100, 40)).lines - 14 - _HH[0]))   # the page leaves room for the header
        pages = max(1, (len(rows) + size - 1) // size)
        page = max(0, min(pages - 1, page))
        n_todo = sum(k == "todo" for k, _ in classes.values())
        say(f"{c(str(len(work)), 'b', 'green')} of {len(rows)} chosen   "
            + c(f"{n_todo} still need it · page {page + 1}/{pages}", "grey"))
        rule()
        for i in range(page * size, min(len(rows), (page + 1) * size)):
            d, an = rows[i][0], rows[i][1]
            kind, why = classes[an["code"]]
            colour = {"todo": "yellow", "done": "green", "blocked": "grey"}[kind]
            box_ = ON if an["code"] in work else OFF
            mark = c(box_, "green") if an["code"] in work else c(box_, "grey" if kind == "blocked" else "white")
            name = clip(an["common"], 26)
            print(f"  {mark} {c(f'{i + 1:>3}', 'grey')}  {an['code']}  {pad(c(name, 'grey' if kind == 'blocked' else 'white'), 26)}"
                  f" {c(DOT, colour)} {c(clip(why, 28), colour if kind != 'blocked' else 'grey')}")
        rule()
        say(c("numbers and ranges toggle (3 5-9)  ·  a code (000012) or a range of codes  ·  a name finds it", "grey"))
        say(c("all · none · todo · done · invert  ·  /fox adds matches  ·  !fox removes them  ·  n / p page  ·  g5 go to page", "grey"))
        say(c("Enter = done  ·  q = cancel", "grey"))
        if msg:
            say(c(msg, "yellow"))
            msg = ""
        line = ask("Choose:")
        low = line.lower()
        if not line:
            return work
        if low in ("q", "quit", "cancel"):
            return set(sel)
        if low in ("n", "next"):
            page = min(pages - 1, page + 1)
        elif low in ("p", "prev"):
            page = max(0, page - 1)
        elif re.fullmatch(r"g\d+", low):
            page = max(0, min(pages - 1, int(low[1:]) - 1))
        else:
            msg = apply_selection(line, rows, work, classes)


# ---- the job screen ---------------------------------------------------------------------------------------------------
def copy_after_package(chosen, values):
    """Settings > 'Copy right after Package': the package pieces that were just built go to the export folder."""
    want = {"gif": "gif", "card_en": "card_en", "card_id": "card_id", "stock": "stock", "csv": "csv", "zip": "zip"}
    parts = [want[p] for p in RJ.PART_IDS if values.get(p) and p in want]
    if not parts:
        return
    dest, note = export_dir()
    if note:
        say(note, "yellow")
    run("export copy", lambda: RJ.collect_many(chosen, parts=parts, dest=dest, layout=cfg("collect.layout"),
                                               overwrite=cfg("collect.overwrite")))


def _numbered(job):
    return list(enumerate(job.options, 1))


def render_job_screen(job, rows, sel, values, classes, note=""):
    header(job.title)
    say(c(job.blurb, "grey"))
    print()
    elig = sum(k != "blocked" for k, _ in classes.values())
    todo = sum(k == "todo" for k, _ in classes.values())
    try:
        secs = job.estimate([r for r in rows if r[1]["code"] in sel and classes[r[1]["code"]][0] != "blocked"], values)
    except Exception:
        secs = 0
    say(f"{c('Animals', 'b')}   {c(str(len(sel)), 'b', 'green')} of {len(rows)} chosen"
        + c(f"  ({todo} still need it, {elig} can run)", "grey")
        + (f"   {c('about ' + hm(secs), 'yellow')}" if len(sel) and secs else ""))
    chosen = [r[1] for r in rows if r[1]["code"] in sel]
    if chosen:
        names = ", ".join(f"{a['code']} {a['common']}" for a in chosen[:3]) + (f" and {len(chosen) - 3} more" if len(chosen) > 3 else "")
        say(c("          " + clip(names, W - 14), "grey"))
    else:
        say(c("          nothing chosen: press A to choose, or type  todo  /  all", "red"))
    if job.info:
        for ln in job.info(values):
            say(ln)
    print()
    groups = []
    for n, o in _numbered(job):
        if not groups or groups[-1][0] != o["group"]:
            groups.append((o["group"], []))
        groups[-1][1].append((n, o))
    half = W - 2
    for gname, items in groups:
        body = []
        for n, o in items:
            if o["kind"] == "check":
                mark = c(ON, "green") if values[o["id"]] else c(OFF, "grey")
                txt = c(o["label"], "b" if values[o["id"]] else "white")
            else:
                cur = dict(o["choices"])[values[o["id"]]]
                mark = c(RADIO, "cyan")
                txt = f"{o['label']}: " + c(cur, "cyan", "b") + c("  (press again to change)", "grey")
            hint = c("  " + o["hint"], "grey") if o["hint"] else ""
            body.append(f"{c(f'[{n}]', 'cyan', 'b')} {mark} {txt}{hint}")
        for ln in box(gname, body, half, "cyan" if gname.startswith("What") else "magenta" if gname == "Options" else "yellow"):
            print("  " + ln)
    if job.presets:
        print("  " + c("presets:  ", "grey") + "   ".join(f"{c(n, 'cyan', 'b')} {c('= ' + lab, 'grey')}" for n, lab, _ in job.presets[:3]))
        if len(job.presets) > 3:
            print("            " + "   ".join(f"{c(n, 'cyan', 'b')} {c('= ' + lab, 'grey')}" for n, lab, _ in job.presets[3:]))
    print()
    say(f"{c('Enter', 'green', 'b')} run   {c('A', 'cyan', 'b')} choose animals   "
        f"{c('todo / all / none', 'cyan', 'b')} quick choice   {c('numbers', 'cyan', 'b')} change options   "
        + (f"{c('D', 'cyan', 'b')} folder   " if job.info else "") + f"{c('Q', 'cyan', 'b')} back")
    if note:
        say(c(note, "yellow"))


def configure(job, rows, preset_codes=None):
    """The job screen: choose animals and options, then run. Returns True when something ran."""
    values = job.defaults()

    def classify_all():
        out = {}
        for r in rows:
            try:
                out[r[1]["code"]] = job.classify(r, values)
            except Exception as e:                              # an unreadable animal never stops the menu
                out[r[1]["code"]] = ("blocked", str(e)[:40])
        return out

    classes = classify_all()
    sel = set(preset_codes) if preset_codes is not None else {code for code, (k, _) in classes.items() if k == "todo"}
    sel = {code for code in sel if classes.get(code, ("blocked",))[0] != "blocked"}
    note = ""
    while True:
        render_job_screen(job, rows, sel, values, classes, note)
        note = ""
        line = ask("Option:")
        low = line.lower()
        if low in ("q", "quit", "back", "cancel"):
            return False
        if low in ("", "go", "run", "r"):
            chosen = [r for r in rows if r[1]["code"] in sel and classes[r[1]["code"]][0] != "blocked"]
            if not chosen:
                note = "Nothing chosen: press A, or type  todo  or  all."
                continue
            if job.key == "package" and not _parts_of(values, list(RJ.PART_IDS)):
                note = "No parts ticked: tick at least one (numbers), or type  full."
                continue
            if job.key == "final" and not _parts_of(values, [p[0] for p in RJ.FINAL_PARTS]):
                note = "Nothing ticked to render: tick at least one (numbers)."
                continue
            if job.key == "collect" and not _parts_of(values, list(RJ.COLLECT_IDS)):
                note = "Nothing ticked to copy: tick at least one (numbers), or type  all."
                continue
            try:
                secs = job.estimate(chosen, values)
            except Exception:
                secs = 0
            limit = int(cfg("render.confirm"))
            if job.confirm:                                         # a decision that is the human's: type the word
                say(f"{len(chosen)} animal(s) will be recorded as {values.get('stage', '')} approved by you "
                    f"({clip(', '.join(r[1]['code'] for r in chosen), W - 60)}).", "yellow")
                if ask(f"Type {c(job.confirm, 'yellow', 'b')} to go on, anything else cancels:").lower() != job.confirm:
                    note = "Cancelled: nothing was recorded."
                    continue
            elif limit and (len(chosen) > limit or secs >= 600):    # a big batch: one more Enter before it starts
                what = f"{len(chosen)} animal(s)" + (f", about {hm(secs)}" if secs else "")
                if ask(f"Run {c(what, 'yellow', 'b')} now? [Y/n]").lower() in ("n", "no", "q"):
                    continue
            save_options(job, values)
            header(job.title)
            say(f"{len(chosen)} animal(s): " + c(clip(", ".join(r[1]["code"] for r in chosen), W - 30), "grey"))
            ok = run(job.title.lower(), lambda: job.runner(chosen, values))
            if ok and job.key == "package" and cfg("collect.after_package"):
                copy_after_package(chosen, values)
            if values.get("shutdown") and ok:
                say("Shutting this PC down in 60 seconds (shutdown /a to cancel).", "yellow")
                os.system('shutdown /s /t 60 /c "Voxel Isometric render finished"')
            wait(always=False)
            return True
        if low in ("d", "folder") and job.info:
            new = ask("Copy to which folder? (Enter keeps it, - = back to _temp):")
            if new == "-":
                set_cfg("paths.export", "")
            elif new:
                set_cfg("paths.export", new.strip('"'))
            classes = classify_all()
            continue
        if low in ("a", "animals", "choose", "pick"):
            sel = pick_animals(job, rows, sel, classes)
            continue
        if low in [n for n, _, _ in job.presets]:
            ids = next(p for n, _, p in job.presets if n == low)
            for o in job.options:
                if o["kind"] == "check" and o["group"].startswith("What"):
                    values[o["id"]] = o["id"] in ids
            classes = classify_all()
            continue
        # numbers toggle options; anything else is a selection command (all, none, todo, 3-5, /fox ...)
        toks = re.split(r"[,\s]+", line)
        if all(re.fullmatch(r"\d{1,2}", t) and 1 <= int(t) <= len(job.options) for t in toks if t):
            for t in toks:
                if not t:
                    continue
                o = job.options[int(t) - 1]
                if o["kind"] == "check":
                    values[o["id"]] = not values[o["id"]]
                else:
                    vs = [x for x, _ in o["choices"]]
                    values[o["id"]] = vs[(vs.index(values[o["id"]]) + 1) % len(vs)]
            classes = classify_all()
            continue
        note = apply_selection(line, rows, sel, classes) or note


# ---- the home screen --------------------------------------------------------------------------------------------------
def item(action, text, count=None, on=True, colour="cyan"):
    mark = c("[" + hotkey(action) + "]", colour if on else "grey", "b")
    tail = c(f"  {count}", "yellow") if count else ""
    return f"{mark} {text if on else c(text, 'grey')}{tail}"


def splash():
    cls()
    print()
    for ln in ART.cover(COLOR, BLOCK, W):
        print(ln)
    print()


def run_vf(args, title):
    """Runs `vf.py <args>` (the engine's command line) in this window, so everything it prints is shown live."""
    header(title)
    say(c("vf.py " + " ".join(args), "grey"))
    print()
    env = dict(os.environ, PYTHONIOENCODING="utf-8", VF_VOXELS=VL.VOXELS)
    try:
        rc = subprocess.call([sys.executable, "-X", "utf8", VF_PY, *args], env=env, cwd=VL.ROOT)
    except KeyboardInterrupt:
        VL.LIVE.stop()
        print()
        say("stopped", "yellow")
        return 130
    print()
    say(f"{TICK} finished" if rc == 0 else f"vf.py stopped with code {rc}", "green" if rc == 0 else "red")
    return rc


def one_animal(rows, jobs):
    header("One animal")
    code = ask("Animal code or number (e.g. 000001 or 5):")
    if not code:
        return
    sel = set()
    classes = {r[1]["code"]: ("done", "") for r in rows}
    apply_selection(code, rows, sel, classes)
    if not sel:
        say(f"No animal for '{code}'.", "red")
        wait()
        return
    an = next(r[1] for r in rows if r[1]["code"] in sel)
    keys = {"b": "build", "l": "preview", "u": "final", "k": "package", "r": "rig", "e": "collect", "a": "approve"}
    what = ask(f"{an['code']} {an['common']}: {c('b', 'b')}uild, {c('l', 'b')}ow preview, {c('u', 'b')}ltra, pac{c('k', 'b')}age, "
               f"{c('r', 'b')}ig, {c('e', 'b')}xport copy, {c('a', 'b')}pprove?").lower()[:1]
    if what in keys:
        configure(jobs[keys[what]], rows, preset_codes=sel)


def new_animal():
    header("New item")
    say(c("Makes the folder from the category's _Template, the next six-digit code, and the starting files (vf.py new).", "grey"))
    print()
    keys = list(VL.CATEGORIES)
    cat = keys[0]
    if len(keys) > 1:
        say("Category: " + "   ".join(f"{c(str(i + 1), 'b')} {VL.CATEGORIES[k]['label']} ({VL.CATEGORIES[k]['noun']})"
                                      for i, k in enumerate(keys)))
        pick = ask(f"Category number, Enter for {VL.CATEGORIES[cat]['label']}:")
        if pick.strip().isdigit() and 1 <= int(pick) <= len(keys):
            cat = keys[int(pick) - 1]
    noun = VL.CATEGORIES[cat]["noun"]
    common = ask(f"Common name of the {noun} (e.g. Red Fox), Enter to cancel:")
    if not common:
        return False
    sci = ask("Scientific name (e.g. Vulpes vulpes):")
    if not sci:
        return False
    run_vf(["new", common, sci, "--category", cat], "New item")
    wait()
    return True


def tools_screen(rows):
    tools = (
        ("1", "Doctor: is everything installed?", lambda: run_vf(["doctor"], "Doctor")),
        ("2", "Verify everything", lambda: run_vf(["verify"], "Verify")),
        ("3", "Registry: rewrite the animals sheet", lambda: run_vf(["registry"], "Registry")),
        ("4", "Lineups: the review sheets per 25 animals", lambda: run_vf(["lineups"], "Lineups")),
        ("5", "Overviews: rewrite every overview.md", lambda: _overviews(rows)),
        ("6", "Status file: rewrite _for human_/STATUS.md", lambda: (vf.write_render_readme(), say("STATUS.md written", "green"))),
        ("7", "Selftest: render the test scene", lambda: run_vf(["selftest"], "Selftest")),
        ("8", "Standards: print the table", lambda: run_vf(["standards"], "Standards")),
        ("9", "Any vf.py command...", None),
    )
    while True:
        header("Tools")
        for k, label, _ in tools:
            say(f"{c('[' + k + ']', 'cyan', 'b')} {label}")
        print()
        say(c("Enter = back. Every tool is also on the command line: voxel.bat vf <command>.", "grey"))
        k = getkey("Tool:")
        if not k or k == "q":
            return
        hit = next((t for t in tools if t[0] == k), None)
        if not hit:
            continue
        if hit[2] is None:
            line = ask("vf.py arguments (e.g. check 000001):")
            if line:
                run_vf(line.split(), "vf.py " + line)
        else:
            hit[2]()
        wait()


def _overviews(rows):
    header("Overviews")
    for d, an, *_r in rows:
        vf.write_overview(d, an)
    say(f"{TICK} {len(rows)} overview.md files rewritten", "green")


def open_screen():
    dest = export_dir(create=False)[0]
    spots = (
        ("1", "Voxels folder (02 Voxels)", VL.VOXELS), ("2", "Export copy folder", dest), ("3", "This project", VL.ROOT),
        ("4", "Module folder (settings, header)", VL.MODULE), ("5", "05 Publish", VL.PUBLISH),
        ("6", "LOW previews", os.path.join(VL.CACHE, "preview")), ("7", "The guide", GUIDE_FILE),
        ("8", "Review lineups (01 Fauna/_preview)", VL.preview_dir("fauna")),
    )
    while True:
        header("Open a folder")
        for k, label, path in spots:
            say(f"{c('[' + k + ']', 'cyan', 'b')} {pad(label, 36)} {c(clip(path, W - 48), 'grey')}")
        print()
        k = getkey("Open:")
        if not k or k == "q":
            return
        hit = next((s for s in spots if s[0] == k), None)
        if hit:
            if not os.path.exists(hit[2]):
                say(f"not there yet: {hit[2]}", "yellow")
            else:
                _open_path(hit[2])


def help_screen():
    header("Help")
    km = {g: [a for a in ACTIONS if a[3] == g] for g in ("RENDER", "PUBLISH", "MANAGE", "CHECK", "TOOLS")}
    for g, acts in km.items():
        say(c(g, "b", "cyan"))
        for a in acts:
            say(f"   {c('[' + hotkey(a[0]) + ']', 'cyan', 'b')} {a[2]}")
    print()
    say(c("Each job asks WHICH animals (todo = the ones that need it, all, or your own list) and WHAT, then Enter runs it.", "grey"))
    say(c("Ctrl+C or closing the window pauses: finished work is kept. Settings (S) holds every path and option;", "grey"))
    say(c("S > K rebinds the keys. Command line: voxel.bat <command> --help.", "grey"))
    say(c("Guide: " + VL.rel(GUIDE_FILE) + "   (O, 7 opens it)", "grey"))
    wait()


def _show_value(key, full=False):
    _, group, label, kind, default, hint, choices = SETTING[key]
    v = cfg(key)
    if kind == "bool":
        return c(ON, "green") if v else c(OFF, "grey")
    if kind == "choice":
        return c(dict(choices).get(v, str(v)), "cyan", "b")
    if kind in ("path", "dir"):
        if v:
            return c(str(v) if full else clip(str(v), W - 52), "cyan", "b")
        auto = {"paths.blender": VL.blender_exe() if _blender_ok() else "not found", "paths.python": sys.executable,
                "paths.voxels": VL.VOXELS, "paths.export": VL.TEMP_DIR + "  (_temp)"}.get(key, "automatic")
        return c("automatic: " + (auto if full else clip(auto, W - 66)), "grey")
    return str(v)


def _blender_ok():
    try:
        VL.blender_exe()
        return True
    except SystemExit:
        return False


def _edit_setting(key):
    """Changes one setting. Returns a one-line message."""
    _, group, label, kind, default, hint, choices = SETTING[key]
    if kind == "bool":
        set_cfg(key, not cfg(key))
        return f"{label}: {'on' if cfg(key) else 'off'}"
    if kind == "choice":
        vs = [x for x, _ in choices]
        set_cfg(key, vs[(vs.index(cfg(key)) + 1) % len(vs)])
        return f"{label}: {dict(choices)[cfg(key)]}"
    extra = "  ? lists the Blender installs found," if key == "paths.blender" else ""
    new = ask(f"{label} ({'a file' if kind == 'path' else 'a folder'}).{extra} Enter keeps it, - = automatic:")
    if not new:
        return "unchanged"
    if new == "-":
        set_cfg(key, "")
        return f"{label}: automatic"
    if new == "?" and key == "paths.blender":
        found = VL.find_blender()
        if not found:
            return "no Blender install found: type the path to blender.exe"
        for i, p in enumerate(found, 1):
            say(f"[{i}] {p}")
        pick = ask("Number:")
        if not (pick.isdigit() and 1 <= int(pick) <= len(found)):
            return "unchanged"
        new = found[int(pick) - 1]
    new = new.strip().strip('"')
    if kind == "path" and not os.path.isfile(new):
        return f"not a file: {new}"
    if key == "paths.voxels" and not os.path.isdir(new):
        return f"not a folder: {new}"
    if key == "paths.export":
        try:
            os.makedirs(new, exist_ok=True)
        except OSError as e:
            return f"cannot make {new}: {e.strerror or e}"
    set_cfg(key, os.path.abspath(new) if kind == "dir" else new)
    _BLENDER.clear()
    return f"{label}: {new}" + ("  (applies next start)" if key == "paths.voxels" else "")


def hotkeys_screen():
    msg = ""
    while True:
        header("Hotkeys")
        for i, a in enumerate(ACTIONS, 1):
            custom = hotkey(a[0]) != a[1]
            say(f"{c(f'[{i:>2}]', 'cyan', 'b')} {pad(a[2], 32)} key {c(hotkey(a[0]), 'yellow', 'b')}"
                + (c(f"  (default {a[1]})", "grey") if custom else ""))
        print()
        say(c("Type a number to give that action a new key; R resets every key to the default; Enter = back.", "grey"))
        if msg:
            say(c(msg, "yellow"))
            msg = ""
        k = ask("Choose:").lower()
        if not k or k == "q":
            return
        if k == "r":
            data = {x: v for x, v in VL.read_settings().items() if not x.startswith("hotkey.")}
            VL.write_settings(data)
            msg = "every key is back to the default"
        elif k.isdigit() and 1 <= int(k) <= len(ACTIONS):
            a = ACTIONS[int(k) - 1]
            new = ask(f"New key for '{a[2]}' (one letter, digit or symbol):")
            if len(new) != 1 or not new.isprintable() or new.isspace():
                msg = "one key only: nothing changed"
                continue
            clash = key_map().get(new.lower())
            if clash and clash != a[0]:
                msg = f"{new.upper()} is already '{ACTION[clash][2]}': pick another"
                continue
            data = VL.read_settings()
            if new.upper() == a[1]:
                data.pop("hotkey." + a[0], None)
            else:
                data["hotkey." + a[0]] = new.upper()
            VL.write_settings(data)
            msg = f"{a[2]}: key {new.upper()}"


def settings_screen():
    global COLOR
    msg = ""
    while True:
        header("Settings")
        groups = []
        for n, s in enumerate(SETTINGS, 1):
            if not groups or groups[-1][0] != s[1]:
                groups.append((s[1], []))
            groups[-1][1].append((n, s))
        for gname, items in groups:
            body = []
            for n, s in items:
                hint = c("  " + s[5], "grey") if s[5] and s[3] not in ("path", "dir") else ""
                body.append(f"{c(f'[{n:>2}]', 'cyan', 'b')} {pad(s[2], 34)} {_show_value(s[0])}{hint}")
            for ln in box(gname, body, W - 2, "cyan" if gname == "Paths" else "yellow" if gname == "Export copy" else "magenta"):
                print("  " + ln)
        print()
        say(f"{c('number', 'cyan', 'b')} change it   {c('K', 'cyan', 'b')} hotkeys   {c('R', 'cyan', 'b')} reset all   "
            f"{c('Enter', 'green', 'b')} back   {c('stored in', 'grey')} {c(VL.rel(VL.SETTINGS_FILE), 'grey')}")
        if msg:
            say(c(msg, "yellow"))
            msg = ""
        k = ask("Choose:").lower()
        if not k or k == "q":
            return
        if k == "k":
            hotkeys_screen()
        elif k == "r":
            if ask("Forget every setting and hotkey on this PC? Type yes:").lower() == "yes":
                VL.write_settings({})
                msg = "all settings are back to the defaults"
        elif k.isdigit() and 1 <= int(k) <= len(SETTINGS):
            msg = _edit_setting(SETTINGS[int(k) - 1][0])
            mode = cfg("ui.color")
            COLOR = False if mode == "off" else True if mode == "on" else _vt()


JOB_KEYS = ("build", "preview", "final", "rig", "package", "collect", "approve")


def menu():
    jobs = make_jobs()
    if cfg("ui.splash"):
        splash()
    rows = collect(label="Reading animals")
    note = ""
    while True:
        header(home=True)
        summary(rows)
        counts = {}
        for key, j in jobs.items():
            vals = j.defaults()
            n = 0
            for r in rows:
                try:
                    n += j.classify(r, vals)[0] == "todo"
                except Exception:
                    pass
            counts[key] = f"{n} todo" if n else ""
        left = box("RENDER", [
            item("build", "Build .blend files", counts["build"], colour="green"),
            item("preview", "LOW previews, rigs, loops", counts["preview"], colour="green"),
            item("final", "ULTRA masters + loop", counts["final"], colour="green"),
            item("rig", "Rig + GIF loops", counts["rig"], colour="green"),
        ], 48, "green") + box("PUBLISH", [
            item("package", "Package: GIF, cards, stock", counts["package"], colour="magenta"),
            item("collect", "Export: copy files out", counts["collect"], colour="magenta"),
        ], 48, "magenta") + box("MANAGE", [
            item("approve", "Approve previews / finals", counts["approve"], colour="yellow"),
            item("new", "New item", colour="yellow"),
            item("one", "One animal, any step", colour="yellow"),
        ], 48, "yellow")
        right = box("CHECK", [item("status", "Dashboard: every animal"), item("files", "One animal's files"),
                              item("verify", "Verify everything")], W - 52, "cyan") + \
            box("TOOLS", [item("tools", "Tools: doctor, registry..."), item("open", "Open a folder"), item("settings", "Settings"),
                          item("help", "Help and hotkeys"), item("quit", "Quit", colour="grey")], W - 52, "blue")
        for ln in side_by_side(left, right):
            print(ln)
        print()
        say(c("Press a key. Every job asks which animals (the ones that need it, all, or your list) and what to build.", "grey"))
        say(c("Pause any time: Ctrl+C or close the window; finished work is kept. Voxels: " + clip(VL.VOXELS, W - 40), "grey"))
        if note:
            say(c(note, "yellow"))
            note = ""
        print()
        k = getkey("Press a key:")
        act = key_map().get(k)
        if act in JOB_KEYS:
            if configure(jobs[act], rows):
                rows = collect(label="Reading animals")
        elif act == "one":
            one_animal(rows, jobs)
            rows = collect(label="Reading animals")
        elif act == "new":
            if new_animal():
                rows = collect(label="Reading animals")
        elif act == "status":
            screen_status(rows)
            wait()
        elif act == "files":
            files_of()
            wait()
        elif act == "verify":
            run_vf(["verify"], "Verify")
            wait()
        elif act == "tools":
            tools_screen(rows)
            rows = collect(label="Reading animals")
        elif act == "open":
            open_screen()
        elif act == "settings":
            settings_screen()
            jobs = make_jobs()
        elif act == "help":
            help_screen()
        elif act == "quit" or k in ("q", "\x1b"):
            return
        elif k:
            note = f"'{k}' is not a key here: press H for the list."


# ---- the command line -------------------------------------------------------------------------------------------------
def resolve(tokens, rows, classes, take_all):
    """Animals for a command line: codes, ranges, names; `all`; nothing = the ones that still need it."""
    sel = set()
    if take_all or any(t.lower() == "all" for t in tokens):
        sel |= {code for code, (k, _) in classes.items() if k != "blocked"}
    elif not tokens:
        sel |= {code for code, (k, _) in classes.items() if k == "todo"}
    else:
        msg = apply_selection(" ".join(t for t in tokens if t.lower() != "all"), rows, sel, classes)
        if msg:
            say(msg, "yellow")
    return sel


def parse_setting(key, text):
    """The value for `voxel.bat set <key> <text>`; ValueError says what is wrong."""
    if key.startswith("hotkey."):
        act = key.split(".", 1)[1]
        if act not in ACTION:
            raise ValueError(f"no action '{act}' (actions: {', '.join(ACTION)})")
        if len(text) != 1:
            raise ValueError("a hotkey is one character")
        clash = key_map().get(text.lower())
        if clash and clash != act:
            raise ValueError(f"{text.upper()} is already '{clash}'")
        return text.upper()
    if key not in SETTING:
        raise ValueError(f"no setting '{key}' (run `voxel.bat set` to list them)")
    kind, choices = SETTING[key][3], SETTING[key][6]
    t = text.strip().strip('"')
    if kind == "bool":
        if t.lower() in ("1", "true", "yes", "on"):
            return True
        if t.lower() in ("0", "false", "no", "off"):
            return False
        raise ValueError("use on or off")
    if kind == "choice":
        for v, label in choices:
            if t.lower() in (str(v).lower(), label.lower()):
                return v
        raise ValueError("choose one of: " + ", ".join(str(v) for v, _ in choices))
    if t in ("", "-", "auto"):
        return ""
    if kind == "path" and not os.path.isfile(t):
        raise ValueError(f"not a file: {t}")
    if key == "paths.voxels" and not os.path.isdir(t):
        raise ValueError(f"not a folder: {t}")
    return os.path.abspath(t) if kind == "dir" else t


def settings_cli(args, setting):
    """voxel.bat set [key [value...]] / get [key]."""
    if not args:
        for key, group, label, kind, default, hint, choices in SETTINGS:
            say(f"{c(pad(key, 22), 'cyan')} {_plain(_show_value(key, True))}")
        say(c("hotkeys: " + "  ".join(f"{a[0]}={hotkey(a[0])}" for a in ACTIONS), "grey"))
        say(c(f"stored in {VL.rel(VL.SETTINGS_FILE)}; set <key> <value>, or set <key> - for the default", "grey"))
        return 0
    key = args[0]
    if key not in SETTING and not key.startswith("hotkey."):
        say(f"no setting '{key}' (run `voxel.bat set` to list them)", "red")
        return 1
    if not setting or len(args) == 1:
        say(_plain(_show_value(key, True)) if key in SETTING else hotkey(key.split(".", 1)[1]))
        return 0
    try:
        value = parse_setting(key, " ".join(args[1:]))
    except ValueError as e:
        say(str(e), "red")
        return 1
    if key.startswith("hotkey."):
        data = VL.read_settings()
        data[key] = value
        VL.write_settings(data)
    else:
        set_cfg(key, value)
    say(f"{TICK} {key} = {value if value != '' else 'automatic'}", "green")
    return 0


def passthrough(args):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", VF_VOXELS=VL.VOXELS)
    return subprocess.call([sys.executable, "-X", "utf8", VF_PY, *args], env=env, cwd=VL.ROOT)


def cli(argv):
    if argv and argv[0].lower() in ("vf", "verify", "doctor", "new", "registry", "lineups", "selftest"):
        return passthrough(argv[1:] if argv[0].lower() == "vf" else argv)
    if argv and argv[0].lower() in ("set", "get"):
        return settings_cli(argv[1:], argv[0].lower() == "set")
    ap = argparse.ArgumentParser(prog="voxel.bat", description="Voxel Isometric studio. No arguments: the menu (every job, every setting).",
                                 epilog="Also: verify | doctor | new \"<Common>\" \"<Genus species>\" | set [key value] | get [key] | vf <any vf.py command>")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("status", help="every animal at a glance")
    p = sub.add_parser("files", help="one animal's files")
    p.add_argument("code")
    for name, helptext in (("build", "build the .blend files"), ("preview", "LOW previews, rigs and loops"),
                           ("final", "ULTRA masters and the loop"), ("package", "GIF, cards, stock, zip, registry"),
                           ("rig", "rig and GIF loops"), ("collect", "copy the finished files to a folder"),
                           ("approve", "record YOUR approval of a preview or a finished animal")):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("animals", nargs="*", help="codes, ranges (000001-000010), names, or all; none = those that need it")
        p.add_argument("--all", action="store_true", help="every animal this can run on")
        if name not in ("approve",):
            p.add_argument("--force", action="store_true")
        if name not in ("approve", "collect"):
            p.add_argument("--shutdown", action="store_true", help="shut the PC down when it finishes (60 s to cancel)")
        if name == "preview":
            p.add_argument("--stills", action="store_true")
            p.add_argument("--rig-force", action="store_true")
            p.add_argument("--jobs", type=int, default=int(cfg("render.jobs")))
        if name == "final":
            p.add_argument("--parts", default="dyn,block,loop", help="dyn,block,loop")
            p.add_argument("--low", action="store_true")
        if name == "package":
            p.add_argument("--preset", choices=[x[0] for x in make_jobs()["package"].presets])
            p.add_argument("--parts", help=",".join(RJ.PART_IDS))
            p.add_argument("--low", action="store_true")
        if name == "rig":
            p.add_argument("--no-preview", action="store_true")
            p.add_argument("--jobs", type=int, default=int(cfg("render.jobs")))
            p.add_argument("--lineups", action="store_true")
        if name == "collect":
            p.add_argument("--to", help="the folder to copy to (default: the setting, else _temp)")
            p.add_argument("--preset", choices=[x[0] for x in RJ.COLLECT_PRESETS])
            p.add_argument("--parts", help=",".join(RJ.COLLECT_IDS))
            p.add_argument("--layout", choices=["animal", "flat", "type"], default=cfg("collect.layout"))
            p.add_argument("--overwrite", choices=["newer", "always", "never"], default=cfg("collect.overwrite"))
            p.add_argument("--open", action="store_true", help="open the folder when done")
        if name == "approve":
            p.add_argument("--stage", choices=["preview", "final"], default="preview")
            p.add_argument("--yes", action="store_true", help="do not ask to type 'approve'")
    known = {"status", "files", "build", "preview", "final", "package", "rig", "collect", "approve"}
    alias = {"low": "preview", "ultra": "final", "export": "collect", "copy": "collect"}
    if argv and argv[0].lower() in alias:
        argv = [alias[argv[0].lower()]] + argv[1:]
    if argv and argv[0].lower() not in known and not argv[0].startswith("-"):   # voxel.bat <code> [preview|final|package]
        argv = [{"final": "final", "package": "package"}.get((argv[1] if len(argv) > 1 else "preview").lower(), "preview"),
                argv[0]]
    a = ap.parse_args(argv)
    if a.cmd is None:
        ap.print_help()
        return 0
    if a.cmd == "status":
        return screen_status()
    if a.cmd == "files":
        return files_of(a.code)
    jobs = make_jobs()
    job = jobs[a.cmd]
    values = {o["id"]: o["default"] for o in job.options}        # the command line never reads the remembered choices
    for k in ("force", "shutdown", "stills", "rig_force", "jobs", "low", "no_preview", "lineups", "layout", "overwrite", "stage"):
        if hasattr(a, k):
            values[k] = getattr(a, k)
    if a.cmd == "final":
        want = {x.strip() for x in a.parts.split(",") if x.strip()}
        for pid, *_ in RJ.FINAL_PARTS:
            values[pid] = pid in want
    if a.cmd in ("package", "collect"):
        ids = RJ.PART_IDS if a.cmd == "package" else RJ.COLLECT_IDS
        if a.preset:
            want = set(next(p for n, _, p in job.presets if n == a.preset))
        elif a.parts:
            want = {x.strip() for x in a.parts.split(",") if x.strip()}
            bad = want - set(ids)
            if bad:
                say(f"unknown part(s): {', '.join(sorted(bad))} (parts: {', '.join(ids)})", "red")
                return 1
        else:
            want = set(ids)
        for pid in ids:
            values[pid] = pid in want
    if a.cmd == "collect":
        if a.to:
            set_run_dest(a.to)
    rows = collect(show=True, label="Reading animals")
    classes = {r[1]["code"]: job.classify(r, values) for r in rows}
    sel = resolve(a.animals, rows, classes, a.all)
    chosen = [r for r in rows if r[1]["code"] in sel]
    if not chosen:
        say("Nothing to do: no animal needs this (use `all`, or name the animals).", "grey")
        return 0
    if job.confirm and not a.yes:
        say(f"{len(chosen)} animal(s) will be recorded as {values['stage']} approved by you: "
            + clip(", ".join(r[1]["code"] for r in chosen), W - 40), "yellow")
        if ask(f"Type {job.confirm} to go on:").lower() != job.confirm:
            say("Cancelled: nothing was recorded.", "grey")
            return 1
    say(f"{job.title}: {len(chosen)} animal(s)")
    ok = run(job.title.lower(), lambda: job.runner(chosen, values))
    if ok and a.cmd == "package" and cfg("collect.after_package"):
        copy_after_package(chosen, values)
    if values.get("shutdown") and ok:
        say("Shutting this PC down in 60 seconds (shutdown /a to cancel).", "yellow")
        os.system('shutdown /s /t 60 /c "Voxel Isometric render finished"')
    return 0 if ok else 1


def main(argv):
    if not argv:
        return menu()
    return cli(argv)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]) or 0)
    except KeyboardInterrupt:
        VL.LIVE.stop()
        print(f"\n  {c('stopped', 'yellow')}")
        sys.exit(130)
