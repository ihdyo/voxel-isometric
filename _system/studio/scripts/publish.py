"""Voxel Isometric · publishing in volumes (owner, 2026-12-05): every 100 items of a category are one volume.

    05 Publish/Stock/Adobe Stock (000001 - 000100).csv         one CSV per platform per volume, in the platform's format
    05 Publish/Stock/Shutterstock (000001 - 000100).csv        (the Stock.rar format: stock.CSV_FORMATS); the per-item CSVs
    05 Publish/Stock/<Platform>/<code> · <Platform>.csv        stay beside them, the volume file is their rows in order
    05 Publish/Gumroad/Voxel Fauna · Vol 01 (000001 - 000100) · Basic.zip      the three versions of the Gumroad product
    05 Publish/Gumroad/Voxel Fauna · Vol 01 (000001 - 000100) · Plus.zip       (_system/data/gumroad.json: which files
    05 Publish/Gumroad/Voxel Fauna · Vol 01 (000001 - 000100) · Pro.zip         and what price each version has)
    05 Publish/Gumroad/Voxel Fauna · Vol 01 · Listing.md       the product page text, versions, prices and upload steps

    run(category, volume, parts, partial)    parts: csv, zip, listing (default all)

A volume is the next `volume_size` items of the category in code order (vflib.volumes). A volume with fewer items is a
draft: its files are only built with `partial=True` and carry "draft" in the name, so a half-made pack is never taken
for the finished one.
"""
import json
import os
import zipfile

import vflib as VL
import package as PK
import stock as SK

GUMROAD_DIR = os.path.join(VL.PUBLISH, "Gumroad")
CONFIG = os.path.join(VL.DATA, "gumroad.json")
BLEND_ITEMS = (("MODEL", "{code} · {common}.blend"), ("RIG", "{code} · {common} · Rig.blend"))


def config():
    return json.load(open(CONFIG, encoding="utf-8"))


def volume_name(cat, vol_no, dirs, draft):
    """'Voxel Fauna · Vol 01 (000001 - 000100)' (+ ' · draft')."""
    return f"{cat['collection']} · Vol {vol_no:02d} ({VL.volume_label(dirs)})" + (" · draft" if draft else "")


def is_draft(cat, dirs):
    return len(dirs) < int(cat.get("volume_size") or 100)


# ---- the stock CSVs ----------------------------------------------------------------------------------------------------
def build_csv(cat, vol_no, dirs, draft):
    """One CSV per platform for the volume (and the per-item CSVs it is made of, rewritten from animal.json)."""
    out, missing = [], []
    rows = {name: [] for name in SK.CSV_FORMATS}
    for d in dirs:
        a = VL.load(d)
        r = SK.csv_rows(d, a)
        if r is None:
            missing.append(a["code"])
            continue
        for name, row in r.items():
            SK.write_csv(SK.csv_file(a["code"], name), name, [row])
            rows[name].append(row)
    if (missing and not draft) or not any(rows.values()):          # an incomplete volume, or nothing to list yet
        return out, missing
    label = VL.volume_label(dirs) + (" draft" if draft else "")
    for name, rs in rows.items():
        out.append(SK.write_csv(os.path.join(SK.CSV_DIR, f"{name} ({label}).csv"), name, rs, volume=True))
    return out, missing


# ---- the Gumroad packs -------------------------------------------------------------------------------------------------
def tier_files(folder, animal, tier):
    """[(path, name inside the zip)] of one item for one version; the zip's folder per item is '<code> · <Common name>'."""
    code = animal["code"]
    inner = os.path.basename(folder)
    files = [(PK.export_file(folder, code, s), f"{inner}/{PK.export_id(code, s)}.{dict((a, e) for a, e, _ in PK.EXPORT['items'])[s]}")
             for s in tier["files"]]
    if tier.get("blend"):
        for _, pattern in BLEND_ITEMS:
            name = pattern.format(code=code, common=animal["common"])
            files.append((os.path.join(folder, "blender", name), f"{inner}/{name}"))
    return files


def readme_text(cat, vol_no, dirs, tier, draft):
    E = PK.EXPORT
    lines = [f"{cat['collection']} · Volume {vol_no:02d} · {tier['name']}" + (" (draft)" if draft else ""), "",
             f"{len(dirs)} {cat['plural']}, codes {VL.volume_label(dirs)}. {tier['tagline']}", "",
             "In each folder (one per item, named '<code> · <Common name>'):"]
    names = {"MASTER-DYN": f"VF-<code>-MASTER-DYN.png   {E['master']} x {E['master']} px render, dynamic pose",
             "MASTER-BLOCK": f"VF-<code>-MASTER-BLOCK.png {E['master']} x {E['master']} px render, regular blocky pose",
             "LOOP": f"VF-<code>-LOOP.gif         {E['loop']['size']} x {E['loop']['size']} px looping animation, "
                     f"{E['loop']['fps']} fps",
             "CARD-EN": "VF-<code>-CARD-EN.pdf     A5 card (148 x 210 mm, 3 mm bleed, 300 dpi), English",
             "CARD-ID": "VF-<code>-CARD-ID.pdf     A5 card, Bahasa Indonesia"}
    lines += ["  " + names[s] for s in tier["files"]]
    if tier.get("blend"):
        lines += ["  <code> · <Common name>.blend        the voxel model, built in Blender 5.3",
                  "  <code> · <Common name> · Rig.blend  the rigged model with its looping animations (walk, idle ...)"]
    lines += ["", "Licence: see the product page on Gumroad (the licence text is the seller's).", "Made by ihdyo."]
    return "\n".join(lines) + "\n"


def zip_path(cat, vol_no, dirs, tier, draft):
    return os.path.join(GUMROAD_DIR, f"{volume_name(cat, vol_no, dirs, draft)} · {tier['name']}.zip")


def build_zips(cat, vol_no, dirs, draft, only=None, log=print):
    """The zip of each version. A version whose files are not all there is skipped (named in the result)."""
    cfg = config()
    built, skipped = [], []
    os.makedirs(GUMROAD_DIR, exist_ok=True)
    for tier in cfg["tiers"]:
        if only and tier["key"] not in only:
            continue
        plan, missing = [], []
        for d in dirs:
            a = VL.load(d)
            for src, arc in tier_files(d, a, tier):
                (plan if os.path.exists(src) else missing).append((src, arc))
        if missing and not draft:
            skipped.append((tier["name"], [os.path.basename(m[0]) for m in missing]))
            continue
        z = zip_path(cat, vol_no, dirs, tier, draft)
        tmp = z + ".part"
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_STORED) as zf:        # PNG, GIF and PDF are already compressed
            zf.writestr("README.txt", readme_text(cat, vol_no, dirs, tier, draft))
            for src, arc in plan:
                zf.write(src, arc)
        os.replace(tmp, z)
        built.append((tier, z, len(plan), os.path.getsize(z)))
        log(f"-> {VL.rel(z)}  {len(plan)} files  {os.path.getsize(z) / 1e9:.2f} GB")
    return built, skipped


def money(x):
    return f"${x:,.2f}".replace(".00", "")


def net(price, fee=(0.10, 0.50), card=(0.029, 0.30)):
    """What the seller keeps of one sale: Gumroad 10 % + 0.50, card processing 2.9 % + 0.30 (third-party summaries,
    2026-12; check gumroad.com/pricing)."""
    return price * (1 - fee[0] - card[0]) - fee[1] - card[1]


def build_listing(cat, vol_no, dirs, draft, built):
    """The text for the Gumroad product page, the versions with their prices and the upload steps."""
    cfg = config()
    E = PK.EXPORT
    n = len(dirs)
    sizes = {t["key"]: (os.path.getsize(zip_path(cat, vol_no, dirs, t, draft)) if os.path.exists(
        zip_path(cat, vol_no, dirs, t, draft)) else 0) for t in cfg["tiers"]}      # what is on disk now, whichever zips this run built
    base = cfg["tiers"][0]["price"]
    lines = [f"# {volume_name(cat, vol_no, dirs, draft)} · Gumroad listing", "",
             "Everything for the product page, in order. Paste the text, create the three versions, add each version's "
             "zip. Written by `vf.py publish`; the prices are in `_system/data/gumroad.json`.", "",
             "## Title", "",
             f"{cat['collection']} Vol. {vol_no}: {n} isometric voxel {cat['plural']} (renders, loops, print cards, Blender files)", "",
             "## Description (paste)", "",
             f"{n} isometric voxel {cat['plural']}, every one built, rigged and animated in Blender: a bulky, blocky "
             "toy look in flat solid colours on a soft pastel background.", "",
             "**In every item**",
             f"- two {E['master']} px renders (a lively pose and the regular blocky pose; each crops to 1:1, 9:16 and 16:9)",
             f"- a seamless looping animation, {E['loop']['size']} px, {E['loop']['fps']} fps (GIF)",
             "- an A5 print card in English and in Bahasa Indonesia (PDF, 3 mm bleed, 300 dpi) *(Plus and Pro)*",
             "- the Blender model and the rigged, animated Blender file *(Pro)*", "",
             "Pick the version you need: **Basic** for the pictures, **Plus** adds the printable cards, **Pro** adds the "
             "Blender files so you can pose, re-render and animate every item yourself.", "",
             "## Versions (Gumroad: Product > Versions)", "",
             "| Version | List price | Additional amount over the base price | Files (Content tab, pick the version) | Zip |",
             "|---|---|---|---|---|"]
    for t in cfg["tiers"]:
        z = os.path.basename(zip_path(cat, vol_no, dirs, t, draft))
        lines.append(f"| {t['name']} | {money(t['price'])} | +{money(t['price'] - base)} | {', '.join(t['files'])}"
                     f"{' + .blend files' if t.get('blend') else ''} | `{z}` ({sizes.get(t['key'], 0) / 1e9:.2f} GB) |")
    lines += ["", f"Set the product's price to {money(base)} (the Basic version) and give Plus and Pro their additional "
              f"amount. {cfg['launch_note']}", "",
              "## What the seller keeps (per sale, one version)", "",
              "| Version | Price | You keep (direct sale) | Per item |", "|---|---|---|---|"]
    for t in cfg["tiers"]:
        k = net(t["price"])
        lines.append(f"| {t['name']} | {money(t['price'])} | about {money(round(k, 2))} | {money(round(t['price'] / n, 2))} "
                     "of the price |")
    lines += ["", f"Fees: {cfg['fees']}", "",
              "## Why these prices", "",
              "- Comparable voxel and low-poly animal packs on itch.io, CGTrader and Cubebrush sell for about $1 to $10 "
              "for roughly ten models (one source: 27 itch.io packs for 49.99 EUR). That is $0.10 to $1 an item, mostly "
              "sprites or plain models without a rig.",
              f"- Basic at {money(cfg['tiers'][0]['price'])} is {money(round(cfg['tiers'][0]['price'] / n, 2))} an item for "
              "two 4K renders and a loop: inside that range, easy to say yes to.",
              f"- Plus at {money(cfg['tiers'][1]['price'])} adds print-ready cards in two languages "
              "(a classroom or shop can print them as they are).",
              f"- Pro at {money(cfg['tiers'][2]['price'])} is {money(round(cfg['tiers'][2]['price'] / n, 2))} an item for "
              "a rigged, animated Blender file: a part none of the comparable packs found in a short search include, and the one that "
              "earns the price. This is a judgement, not a measured market price: change it after the first sales "
              "(Gumroad lets you edit prices any time).", "",
              "## Upload steps", "",
              "1. Gumroad > Products > New product > Digital product. Name and description from above; cover and "
              "thumbnails are yours (a contact sheet of the volume works; no logo is in the images).",
              f"2. Price {money(base)}. Product > Versions > add **Plus** and **Pro** with their additional amounts; "
              "the first version (Basic) keeps the base price.",
              "3. Content tab: choose a version, add its zip; repeat for each version (a version only gets the files "
              "you add to it).",
              "4. Licence text: yours (not written here). Put it in the description and, if you like, in a "
              "`LICENSE.txt` inside the zips.",
              f"5. `python _system/studio/scripts/vf.py log {VL.volume_label(dirs).split(' - ')[0]} Gumroad Submitted` "
              "records the upload in the Publish Log.", ""]
    if draft:
        lines.insert(2, f"> **Draft**: {n} of {cat.get('volume_size', 100)} items so far.\n")
    path = os.path.join(GUMROAD_DIR, f"{cat['collection']} · Vol {vol_no:02d} · Listing.md")
    os.makedirs(GUMROAD_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path


# ---- where an item's volume files are (the studio's package and export-copy steps ask) --------------------------------
def volume_of(folder):
    """(category, volume number, [item folders], draft) of the volume an item belongs to."""
    key = VL.category_of(folder)
    cat = VL.category(key)
    for no, dirs in VL.volumes(key):
        if os.path.abspath(folder) in [os.path.abspath(d) for d in dirs]:
            return cat, no, dirs, is_draft(cat, dirs)
    raise SystemExit(f"{folder} is in no volume")


def volume_csv_files(folder):
    cat, no, dirs, draft = volume_of(folder)
    label = VL.volume_label(dirs) + (" draft" if draft else "")
    return [os.path.join(SK.CSV_DIR, f"{name} ({label}).csv") for name in SK.CSV_FORMATS]


def volume_zips(folder):
    cat, no, dirs, draft = volume_of(folder)
    return [zip_path(cat, no, dirs, t, draft) for t in config()["tiers"]]


def run(category=None, volume=None, parts=("csv", "zip", "listing"), partial=False, tiers=None, log=print):
    """Build the chosen parts of the chosen volume(s) of one category. Returns a list of problems (empty = all fine)."""
    cat = VL.category(category)
    if cat.get("internal"):
        return [f"{cat['label']} is internal (assets for our own videos): it is never published"]
    problems = []
    vols = VL.volumes(cat["key"])
    if not vols:
        return [f"{cat['label']} has no items yet"]
    for vol_no, dirs in vols:
        if volume and vol_no != volume:
            continue
        draft = is_draft(cat, dirs)
        if draft and not partial:
            log(f"Vol {vol_no:02d} ({VL.volume_label(dirs)}): {len(dirs)} of {cat['volume_size']} items, a draft: "
                "skipped (use --partial to build it anyway)")
            continue
        log(f"{cat['collection']} · Vol {vol_no:02d} ({VL.volume_label(dirs)}){' · draft' if draft else ''}")
        if "csv" in parts:
            files, missing = build_csv(cat, vol_no, dirs, draft)
            for p in files:
                log(f"-> {VL.rel(p)}")
            if missing:
                problems.append(f"Vol {vol_no:02d}: no stock image yet for {', '.join(missing)}"
                                + ("" if draft else " (volume CSVs not written)"))
        built = []
        if "zip" in parts or "listing" in parts:
            if "zip" in parts:
                built, skipped = build_zips(cat, vol_no, dirs, draft, only=tiers, log=log)
                for name, miss in skipped:
                    problems.append(f"Vol {vol_no:02d} {name}: missing {len(miss)} files, first {', '.join(miss[:3])}")
                if built:
                    import registry
                    cfg = config()
                    registry.write_volumes(cat, vol_no, dirs, [(t["name"], t["price"], os.path.basename(z), sz / 1e9)
                                                              for t, z, _, sz in built])
            else:
                built = [(t, zip_path(cat, vol_no, dirs, t, draft), 0, os.path.getsize(zip_path(cat, vol_no, dirs, t, draft))
                          if os.path.exists(zip_path(cat, vol_no, dirs, t, draft)) else 0) for t in config()["tiers"]]
        if "listing" in parts:
            log(f"-> {VL.rel(build_listing(cat, vol_no, dirs, draft, built))}")
    return problems
