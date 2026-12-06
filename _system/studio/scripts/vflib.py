"""Voxel Fauna · shared helpers for the command line (plain Python 3.10+, Pillow and openpyxl; no bpy).

Paths, the colour maths, animal folders and animal.json, image IDs, the Blender runner and the
standards fingerprint. Everything the look depends on is read from blender/vf_standards.py.
"""
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.dirname(HERE)
BLENDER_DIR = os.path.join(STUDIO, "blender")
sys.path.insert(0, BLENDER_DIR)
import vf_standards as ST  # noqa: E402
import vf_voxel as VX  # noqa: E402
import vf_color as VC  # noqa: E402

ROOT = os.path.abspath(os.path.join(STUDIO, "..", ".."))


# ---- the human's folder: the launcher, its guide and the module data (settings, remembered choices) ---------------------
HUMAN = os.path.join(ROOT, "_for human_")
MODULE = os.path.join(HUMAN, "module")
SETTINGS_FILE = os.path.join(MODULE, "settings.json")
TEMP_DIR = os.path.join(ROOT, "_temp")             # where exports are copied to when no folder is set (or it is missing)


def read_settings():
    """_for human_/module/settings.json: flat {"paths.voxels": ..., "collect.layout": ...}, written by the settings
    screen of voxel.bat (studio.py). Missing or unreadable = {} (every setting has a default in studio.py)."""
    try:
        data = json.load(open(SETTINGS_FILE, encoding="utf-8-sig"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def write_settings(data):
    os.makedirs(MODULE, exist_ok=True)
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False, sort_keys=True)


def read_text(name):
    """One line from a text file in the module folder ('' when missing): python_path.txt, blender_path.txt."""
    try:
        return open(os.path.join(MODULE, name), encoding="utf-8-sig").read().strip().strip('"')
    except OSError:
        return ""


LIBRARY = "Voxel Isometric"        # the whole project; each category has its own collection name (categories.json)


def _voxels_dir():
    """Where the categories live (02 Voxels/01 Fauna, 02 Voxels/02 Flora, ...): VF_VOXELS, then the setting paths.voxels
    (_for human_/module/settings.json: this PC's path to the 02 Voxels folder), then 02 Voxels beside this project. The
    first one that exists wins."""
    cands = [os.environ.get("VF_VOXELS", ""), str(read_settings().get("paths.voxels") or "").strip().strip('"'),
             os.path.join(ROOT, "02 Voxels")]
    for c in cands:
        if c and os.path.isdir(c):
            return os.path.abspath(c)
    return os.path.join(ROOT, "02 Voxels")


VOXELS = _voxels_dir()
DESIGN = os.path.join(ROOT, "03 Design")
FONTS = os.path.join(DESIGN, "Fonts")
PUBLISH = os.path.join(ROOT, "05 Publish")
DATA = os.path.join(ROOT, "_system", "data")
LOG = os.path.join(ROOT, "_system", "log")
CACHE = os.path.join(ROOT, "_system", "cache")
SKILL = os.path.join(ROOT, ".claude", "skills", "voxel-animal-production", "SKILL.md")


# ---- categories (fauna, flora, and whatever comes next): _system/data/categories.json ----------------------------------
def _load_categories():
    """{key: dict} in file order; each entry gets 'key' and 'dir' (its folder in 02 Voxels). A folder in 02 Voxels that
    is not listed in categories.json is not a category (the file is the single place to add one)."""
    try:
        raw = json.load(open(os.path.join(ROOT, "_system", "data", "categories.json"), encoding="utf-8"))
    except (OSError, ValueError):
        raw = {}
    out = {}
    for key, c in (raw.get("categories") or {}).items():
        out[key] = dict(c, key=key, dir=os.path.join(VOXELS, c["folder"]))
    return out, raw.get("default") or next(iter(out), "fauna")


CATEGORIES, DEFAULT_CATEGORY = _load_categories()


def category(key=None):
    """One category's settings (None = the default). Unknown keys stop with the list of the known ones."""
    key = key or DEFAULT_CATEGORY
    if key not in CATEGORIES:
        raise SystemExit(f"unknown category '{key}' (known: {', '.join(CATEGORIES)}; add one in _system/data/categories.json)")
    return CATEGORIES[key]


def category_of(folder):
    """The category key of an item folder (by the 02 Voxels subfolder it sits in)."""
    parent = os.path.basename(os.path.dirname(os.path.abspath(folder)))
    for key, c in CATEGORIES.items():
        if c["folder"] == parent:
            return key
    raise SystemExit(f"{folder} is not inside a category folder of {rel(VOXELS)}")


def is_internal(folder):
    """True for an item of an internal category (categories.json "internal": true, e.g. 03 Fauna (Nilant)): assets
    for our own videos, built, rigged and previewed like the rest but with no cards, no stock, no Gumroad, no registry."""
    try:
        return bool(CATEGORIES[category_of(folder)].get("internal"))
    except SystemExit:
        return False


def public_keys():
    """The categories that are sold (every one not marked internal)."""
    return [k for k, c in CATEGORIES.items() if not c.get("internal")]


def template_dir(key=None):
    t = os.path.join(category(key)["dir"], "_Template")
    if not os.path.isdir(t):
        raise SystemExit(f"category '{category(key)['key']}' has no _Template yet ({rel(t)}): the first item of a new "
                         "category defines it (see 02 Voxels/README.md, 'Add a category')")
    return t


def preview_dir(key=None):
    """The review lineups of a category (vf.py lineups)."""
    return os.path.join(category(key)["dir"], "_preview")


def collection(key=None):
    """The category's collection name: Voxel Fauna, Voxel Flora, ..."""
    return category(key)["collection"]


def registry_path(key=None):
    """The information workbook of a category (05 Publish/Voxel Fauna · Registry.xlsx)."""
    return os.path.join(PUBLISH, f"{collection(key)} · Registry.xlsx")


REGISTRY = registry_path()          # the default category's (fauna): kept for the callers that only know animals
LOCK = os.path.join(DATA, "standards.lock.json")
DEFAULT_BLENDER = r"C:\Users\ihdyo\AppData\Local\Programs\Blender 5.3.0\blender-5.3.0-windows-x64\blender.exe"

# the files whose content is the approved look: a change to any of them needs the owner's OK and a relock
LOCKED_FILES = ["_system/studio/blender/vf_standards.py", "_system/studio/blender/vf_voxel.py",
                "_system/studio/blender/vf_scene.py", "_system/studio/blender/vf_job.py",
                "_system/studio/blender/vf_color.py", "_system/studio/scripts/infographic.py",
                "_system/studio/blender/vf_rig.py",           # the motion, APPROVED by the owner 2026-11-17
                "_system/studio/blender/vf_export.py",        # the export package, APPROVED by the owner 2026-11-17
                "_system/studio/scripts/package.py",
                "_system/studio/blender/vf_rig_video.py"]     # the Nilant video acts, APPROVED by the owner 2026-12-06


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


# ---- colour ---------------------------------------------------------------------------------------------------------
def hexcode(token):
    """"#RRGGBB" (or a ramp shade "#RRGGBB-700") -> "RRGGBB"."""
    return VC.hex_of(token)


def is_colour(c):
    return VC.is_colour(c)


def background(look):
    """The rendered background colour: look.background exactly (vf_standards.BACKGROUND_RULE)."""
    return "#" + VC.hex_of(look["background"])


def background_factor(look):
    """Kept for callers: the background is already at the collection's chroma, so card colours are not muted (the
    ramp, vf_color.RAMP, is calm by design)."""
    return 1.0


def background_rule_errors(look):
    """The one-chroma background rule (vf_standards.BACKGROUND_RULE), as a list of problems."""
    R, E = ST.BACKGROUND_RULE, []
    bg = look.get("background")
    if not (isinstance(bg, str) and VC.HEX.match(bg)):
        return [f"look.background '{bg}' is not a #RRGGBB hex"]
    L, C, h = VC.oklch(bg)
    want = min(R["chroma"], VC.gamut_max(L, h))       # deep blues and reds cannot hold the rule chroma in sRGB
    if abs(C - want) > R["tolerance"] * 2.5:
        E.append(f"look.background {bg} has OKLCH chroma {C:.3f}; every background is {R['chroma']} "
                 f"(vf_color.background(hue, {R['lightness']}, {R['chroma']}))")
    lo, hi = R["lightness_range"]
    if not lo - 0.006 <= L <= hi + 0.006:
        E.append(f"look.background {bg} has OKLCH lightness {L:.3f}, outside {lo}-{hi}")
    return E


def budget(animal):
    """(min, max, target) voxels on the posed longest side, from animal.json look.size.real_m (vf_standards.SIZE_RULE)."""
    real = ((animal.get("look") or {}).get("size") or {}).get("real_m")
    return ST.size_budget(real) if real else (ST.BUDGET[0], ST.BUDGET[1], None)


def rgb(token):
    h = hexcode(token)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(token):
    r, g, b = (_lin(c) for c in rgb(token))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def lab(token):
    r, g, b = (_lin(c) for c in rgb(token))
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883

    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def delta_e(a, b):
    return sum((p - q) ** 2 for p, q in zip(lab(a), lab(b))) ** 0.5


# ---- animals --------------------------------------------------------------------------------------------------------
def animal_dirs(key=None):
    """Every item folder of one category (key given) or of all of them, in code order. (Named for the first category:
    an item of any category is still an 'animal' to the callers; the engine treats them alike until a category needs
    something of its own.)"""
    keys = [key] if key else list(CATEGORIES)
    found = []
    for k in keys:
        prefix, digits = code_format(k)
        found += [d for d in glob.glob(os.path.join(category(k)["dir"], glob.escape(prefix) + "[0-9]" * digits + " · *"))
                  if os.path.isdir(d)]
    return sorted(found, key=lambda d: os.path.basename(d))


def find(code):
    hits = [d for d in animal_dirs() if os.path.basename(d).startswith(code + " · ")]
    if not hits:
        raise SystemExit(f"no item folder for {code} in {rel(VOXELS)}/ (run: vf.py list)")
    return hits[0]


def volumes(key=None):
    """[(volume number, [item folders])] of one category: its items in code order, volume_size to a volume (Gumroad
    volumes and the stock CSVs are cut the same way: volume 1 = the first 100 items of the category)."""
    c = category(key)
    dirs = animal_dirs(c["key"])
    n = int(c.get("volume_size") or 100)
    return [(i // n + 1, dirs[i:i + n]) for i in range(0, len(dirs), n)]


def volume_label(dirs):
    """'000001 - 000100': the first and last code of a volume."""
    return f"{os.path.basename(dirs[0])[:CODE_DIGITS]} - {os.path.basename(dirs[-1])[:CODE_DIGITS]}"


def load(folder):
    return json.load(open(os.path.join(folder, "animal.json"), encoding="utf-8"))


def save(folder, animal):
    with open(os.path.join(folder, "animal.json"), "w", encoding="utf-8") as f:
        json.dump(animal, f, indent=2, ensure_ascii=False)
        f.write("\n")


def image_id(code, kind, ratio):
    return ST.IMAGE_ID.format(code=code, kind=kind, ratio=ratio)


def export_path(folder, code, kind, ratio):
    return os.path.join(folder, "export", image_id(code, kind, ratio) + ".png")


def blend_path(folder, animal):
    return os.path.join(folder, "blender", f"{animal['code']} · {animal['common']}.blend")


CODE_DIGITS = 6                  # animal code: six digits, 000001, 000002, ... (owner 2026-11-21: "remove the yy id
                                 # completely and make it 6 digits animal id"); was Nilant's YY-SEQ (26-001)


def code_format(key=None):
    """(prefix, digits) of a category's codes. The sold categories share one running six-digit number (000001 ...); a
    category with a "code_prefix" in categories.json counts its own items, "code_digits" wide (Fauna (Nilant): N-001,
    N-002, ...; owner 2026-12-06: "the folder inside fauna for nilant should start from N-001")."""
    c = category(key)
    return c.get("code_prefix", ""), int(c.get("code_digits") or CODE_DIGITS)


def next_code(key=None):
    """The code of a new item of a category: the next number of its sequence (every category with the same prefix shares
    one, so fauna and flora continue one running six-digit number and Fauna (Nilant) counts N-001, N-002, ...)."""
    prefix, digits = code_format(key)
    used = [int(os.path.basename(d)[len(prefix):len(prefix) + digits])
            for k in CATEGORIES if code_format(k)[0] == prefix for d in animal_dirs(k)]
    return f"{prefix}{(max(used) + 1 if used else 1):0{digits}d}"


# ---- Blender --------------------------------------------------------------------------------------------------------
def find_blender():
    """Every blender.exe this PC offers, best first: the regular installs (the Microsoft Store one cannot run in a console)."""
    import glob
    pats = []
    for base in (os.environ.get("LOCALAPPDATA", ""), ):
        if base:
            pats += [os.path.join(base, "Programs", "Blender*", "blender.exe"),
                     os.path.join(base, "Programs", "Blender*", "*", "blender.exe")]
    for base in (os.environ.get("ProgramFiles", ""), os.environ.get("ProgramFiles(x86)", "")):
        if base:
            pats.append(os.path.join(base, "Blender Foundation", "Blender*", "blender.exe"))
    found = []
    for pat in pats:
        found += sorted(glob.glob(pat), reverse=True)
    exe = shutil.which("blender")
    if exe:
        found.append(exe)
    return list(dict.fromkeys(found))


def blender_exe():
    """BLENDER, then the setting paths.blender, then _for human_/module/blender_path.txt (older PCs), then the default install, then
    any install found on this PC."""
    cands = [os.environ.get("BLENDER", ""), str(read_settings().get("paths.blender") or "").strip().strip('"'),
             read_text("blender_path.txt"), DEFAULT_BLENDER]
    cands += find_blender()
    for c in cands:
        if c and os.path.isfile(c):
            return c
    raise SystemExit("Blender not found: set BLENDER, or choose it in voxel.bat (S, settings) or write its blender.exe "
                     "path in _for human_/module/blender_path.txt")


# ---- live progress line (the look of Nilant's footage_cli: spinner, bar, percent, images, time left) ---------------------
try:
    "█░⠋".encode(sys.stdout.encoding or "utf-8")
    BLOCK, SHADE, SPIN = "█", "░", "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
except Exception:
    BLOCK, SHADE, SPIN = "#", ".", "|/-\\"
try:
    "✓".encode(sys.stdout.encoding or "utf-8")
    TICK = "✓"
except Exception:
    TICK = "+"
_ANSI = {"b": "1", "green": "32", "yellow": "33", "magenta": "35", "cyan": "36", "grey": "90"}


def hms(sec):
    sec = int(max(0, sec))
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


class Live:
    """One line redrawn in place while Blender renders. The whole run is weighted by the profile's per-composition
    estimates; the composition being rendered creeps the bar forward between finished images; the time left is the
    estimate corrected by how fast this machine has actually been."""

    def __init__(self):
        self.on = False
        self.lock = threading.RLock()

    def start(self, total_est, total_images, total_animals, unit="images"):
        with self.lock:
            self.total, self.imgs_total, self.animals_total = max(1.0, total_est), total_images, total_animals
            self.unit = unit
            self.done_est, self.imgs_done, self.animal_i = 0.0, 0, 0
            self.queue, self.label, self.cur_t, self.note, self.k = [], "", time.time(), "", 0
            self.t0, self.on = time.time(), True
        threading.Thread(target=self._loop, daemon=True).start()

    def begin_animal(self, label, ests):
        with self.lock:
            self.label, self.queue, self.cur_t, self.note = label, list(ests), time.time(), ""
            self.animal_i += 1

    def set_note(self, text):
        with self.lock:
            self.note = text

    def item_done(self):
        with self.lock:
            if self.queue:
                self.done_est += self.queue.pop(0)
            self.imgs_done += 1
            self.cur_t = time.time()

    def drop(self, est, images):
        """An animal that was counted but will not render (skipped or failed)."""
        with self.lock:
            self.total = max(1.0, self.total - est)
            self.imgs_total -= images

    def message(self, text):
        with self.lock:
            if self.on:
                sys.stdout.write("\r\x1b[2K")
            print(text, flush=True)
            if self.on:
                self._draw()

    def stop(self):
        with self.lock:
            if self.on:
                self.on = False
                sys.stdout.write("\r\x1b[2K")
                sys.stdout.flush()

    def _loop(self):
        while self.on:
            with self.lock:
                if self.on:
                    self._draw()
            time.sleep(0.25)

    def _draw(self):
        self.k += 1
        now = time.time()
        cur = self.queue[0] if self.queue else 0
        creep = min(0.95 * cur, now - self.cur_t) if cur else 0.0
        frac = min(1.0, (self.done_est + creep) / self.total)
        speed = (now - self.t0 - creep) / self.done_est if self.done_est >= 30 else 1.0
        left = max(0.0, self.total - self.done_est - creep) * max(0.3, min(speed, 5.0))
        width = shutil.get_terminal_size((100, 30)).columns - 1
        barw = 14 if width >= 100 else 10
        fill = int(round(frac * barw))
        parts = [(f"  {SPIN[self.k % len(SPIN)]} ", "magenta"), (f"{self.label} ", "b"),
                 (BLOCK * fill, "green"), (SHADE * (barw - fill), "grey"), (f" {frac * 100:5.1f}% ", "b"),
                 (f"{self.imgs_done}/{self.imgs_total} {self.unit}", None),
                 (f"  animal {min(self.animal_i, self.animals_total)}/{self.animals_total}", "cyan"),
                 (f"  {hms(now - self.t0)} / {hms(left)} left", "yellow")]
        if self.note:
            parts.insert(2, (f"{self.note} ", "grey"))
        text, used = "", 0
        for t, col in parts:                                  # never wider than the window: a wrapped line cannot be redrawn
            t = t[:max(0, width - used)]
            if t:
                text += f"\x1b[{_ANSI[col]}m{t}\x1b[0m" if col else t
                used += len(t)
        sys.stdout.write("\r\x1b[2K" + text)
        sys.stdout.flush()


LIVE = Live()


def run_blender(job, tag, script="vf_job.py"):
    """Write the job, run `script` (vf_job.py, or vf_rig.py for the rig) in a background Blender, stream its VF: lines,
    return the result dict."""
    work = os.path.join(CACHE, "jobs", tag)
    os.makedirs(work, exist_ok=True)
    job = dict(job, work=os.path.join(work, "passes"), result=os.path.join(work, "result.json"))
    if os.path.exists(job["result"]):
        os.remove(job["result"])
    jp = os.path.join(work, "job.json")
    json.dump(job, open(jp, "w", encoding="utf-8"), indent=1)
    cmd = [blender_exe(), "-b", "--factory-startup", "--python", os.path.join(BLENDER_DIR, script), "--", jp]
    t = time.time()
    with open(os.path.join(work, "blender.log"), "w", encoding="utf-8", errors="replace") as logf:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                             errors="replace")
        for line in p.stdout:
            logf.write(line)
            if line.startswith("VF:"):
                if LIVE.on and line[3:].strip().startswith(("render ", "master ", "loop ")):   # one render finished
                    LIVE.item_done()
                LIVE.message("  " + line[3:].strip())
        p.wait()
    if not os.path.exists(job["result"]):
        raise SystemExit(f"Blender stopped without a result (exit {p.returncode}); see {rel(os.path.join(work, 'blender.log'))}")
    res = json.load(open(job["result"], encoding="utf-8"))
    res["wall_seconds"] = round(time.time() - t, 1)
    if not res.get("ok"):
        raise SystemExit(f"Blender job failed: {res.get('error')}\n{res.get('trace', '')}")
    return res


# ---- standards fingerprint ------------------------------------------------------------------------------------------
def fingerprint():
    out = {}
    for f in LOCKED_FILES:
        data = open(os.path.join(ROOT, f), "rb").read().replace(b"\r\n", b"\n")
        out[f] = hashlib.sha256(data).hexdigest()[:16]
    return out


def file_hash(path):
    return hashlib.sha256(open(path, "rb").read().replace(b"\r\n", b"\n")).hexdigest()[:16]
