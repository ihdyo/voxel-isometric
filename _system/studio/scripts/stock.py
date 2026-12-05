"""Voxel Isometric · stock packaging: the stock JPEG and the per-item upload CSVs (the volumes and the Gumroad packs are
built from these rows by publish.py).

    package(folder, animal, parts=None)
      export/VF-<code>-STOCK.jpg    the whole dynamic master (4096 square, no crop; owner 2026-11-17) as an sRGB JPEG
                                    (ICC embedded), quality 95, 4:4:4, 300 ppi, title/description/keywords in XMP
      05 Publish/Stock/Adobe Stock/<code> · Adobe Stock.csv          one row, the format of the owner's Stock.rar
      05 Publish/Stock/Shutterstock/<code> · Shutterstock.csv        (owner, 2026-12-05; CSV_FORMATS below)

Titles and keywords come from animal.json -> stock (title, keywords); missing ones are built from the names, plus the
category's own words (categories.json -> keywords: animal, wildlife / plant, nature ...).
Platform rules (01 Guide/Voxel Isometric · Platforms.md): Adobe Stock 4-100 MP, 45 MB, up to 49 keywords.
"""
import csv
import os
from xml.sax.saxutils import escape

from PIL import Image, ImageCms

import vflib as VL

ST = VL.ST
BASE_KEYWORDS_HEAD = ["voxel", "isometric", "3d illustration", "voxel art", "cube", "blocky"]
BASE_KEYWORDS_TAIL = ["cute", "low resolution", "pixel", "minimal", "geometric", "block toy", "solid background"]
INFO_KEYWORDS = ["infographic", "fact sheet", "education", "biology", "zoology", "information"]
# The look borrows the blocky-mob style of block-building games (owner, 2026-11-16); a game's name in a title or
# keyword is a trademark Adobe Stock and Shutterstock refuse (and a claim of affiliation). vf.py check fails on these.
TRADEMARKS = ("minecraft", "mojang", "roblox", "lego", "crossy road", "fortnite", "nintendo", "pokemon", "pokémon")


def trademark_hits(animal):
    """Game or brand names found in the stock title, info title or keywords (must be empty)."""
    s = animal.get("stock") or {}
    text = " | ".join([s.get("title") or "", s.get("info_title") or ""] + list(s.get("keywords") or [])).lower()
    return [t for t in TRADEMARKS if t in text]


def base_keywords(category_key):
    """The words every item of the collection shares, with the category's own in the middle (categories.json)."""
    return BASE_KEYWORDS_HEAD + list(VL.category(category_key).get("keywords") or []) + BASE_KEYWORDS_TAIL


def _titles(animal, kind):
    s = animal.get("stock") or {}
    import infographic as IG
    bg = animal["look"].get("background_name") or "pastel"
    if kind == "ILL":
        return s.get("title") or (f"{animal['common']} ({animal['scientific']}) isometric voxel 3D illustration "
                                  f"on a soft {bg} background")
    return s.get("info_title") or (f"{animal['common']} ({animal['scientific']}) infographic: isometric voxel 3D "
                                   f"illustration with habitat, diet and facts")


def _keywords(animal, kind, category_key=None):
    s = animal.get("stock") or {}
    words = list(s.get("keywords") or [])
    words += [animal["common"].lower(), animal["scientific"].lower()]
    words += INFO_KEYWORDS if kind == "INF" else []
    words += base_keywords(category_key)
    seen, out = set(), []
    for w in words:
        w = w.strip().lower()
        if w and w not in seen:
            seen.add(w)
            out.append(w)
    return out[:49]


def _xmp(title, keywords):
    kw = "".join(f"<rdf:li>{escape(k)}</rdf:li>" for k in keywords)
    t = escape(title)
    return ('<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/">'
            '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/">'
            f'<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{t}</rdf:li></rdf:Alt></dc:title>'
            f'<dc:description><rdf:Alt><rdf:li xml:lang="x-default">{t}</rdf:li></rdf:Alt></dc:description>'
            f'<dc:subject><rdf:Bag>{kw}</rdf:Bag></dc:subject></rdf:Description></rdf:RDF></x:xmpmeta>'
            '<?xpacket end="w"?>').encode("utf-8")


STOCK = "STOCK"            # the stock image's Image ID suffix: VF-<code>-STOCK.jpg in export/


def stock_file(folder, code):
    import package as PK
    return os.path.join(folder, "export", PK.export_id(code, STOCK) + ".jpg")


STOCK_PARTS = ("jpeg", "csv")           # the stock JPEG, the upload CSVs (the Gumroad packs: publish.py)

# ---- the upload CSVs: one format per platform, taken from the owner's Stock.rar (2026-12-05) -------------------------
# header: the columns; row(): the row of one item; newline: the line ending; quote: how a per-item file is quoted, and
# quote_volume: how the file of a whole volume (100 items) is quoted (Adobe's volume file has every field quoted).
CSV_FORMATS = {
    "Adobe Stock": dict(
        header=["Filename", "Title", "Keywords", "Category", "Releases"],
        newline="\r\n", quote=csv.QUOTE_MINIMAL, quote_volume=csv.QUOTE_ALL,
        row=lambda fn, title, kws, cat: [fn, title[:200], ", ".join(kws[:49]), cat["adobe_category"], ""]),
    "Shutterstock": dict(
        header=["Filename", "Description", "Keywords", "Categories", "Editorial", "Mature content", "illustration"],
        newline="\n", quote=csv.QUOTE_MINIMAL, quote_volume=csv.QUOTE_MINIMAL,
        row=lambda fn, title, kws, cat: [fn, title[:200], ",".join(kws[:50]), ",".join(cat["shutterstock_categories"]),
                                         "no", "no", "yes"]),
}
CSV_DIR = os.path.join(VL.PUBLISH, "Stock")


def csv_file(code, platform):
    """05 Publish/Stock/<Platform>/<code> · <Platform>.csv: one item, one row."""
    return os.path.join(CSV_DIR, platform, f"{code} · {platform}.csv")


def csv_rows(folder, animal):
    """{platform: row} of one item (None when its dynamic master is not rendered yet: there is no stock image to list)."""
    import package as PK
    if not os.path.exists(PK.export_file(folder, animal["code"], "MASTER-DYN")):
        return None
    key = VL.category_of(folder)
    cat = VL.category(key)
    fn = PK.export_id(animal["code"], STOCK) + ".jpg"
    title, kws = _titles(animal, "ILL"), _keywords(animal, "ILL", key)
    return {name: fmt["row"](fn, title, kws, cat) for name, fmt in CSV_FORMATS.items()}


def write_csv(path, platform, rows, volume=False):
    """One CSV in the platform's format (the header, the rows, the line ending and quoting of CSV_FORMATS)."""
    fmt = CSV_FORMATS[platform]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=fmt["quote_volume"] if volume else fmt["quote"], lineterminator=fmt["newline"])
        w.writerow(fmt["header"])
        w.writerows(rows)
    return path


def package(folder, animal, only=None, parts=None):
    """The stock JPEG (the whole dynamic master, no crop, in export/ beside the package; owner 2026-11-17: "keep stock
    but dont crop it from master") and its upload CSVs. The exports are illustrations only (the real photograph left
    the information artworks 2026-11-21), so stock sites get the stock image only. `only` is kept for the command line
    and ignored: there is one stock image per item.
    `parts` (a subset of STOCK_PARTS, default all) builds only those: the render menu's choice (the CSVs need the JPEG's
    title and keywords, which come from animal.json, so they do not need the JPEG to be rebuilt)."""
    import package as PK
    parts = set(parts or STOCK_PARTS)
    code = animal["code"]
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    lines = []
    src = PK.export_file(folder, code, "MASTER-DYN")
    if not os.path.exists(src):
        return [f"skip the stock image: no dynamic master yet ({VL.rel(src)}; voxel.bat, U)"]
    key = VL.category_of(folder)
    iid = PK.export_id(code, STOCK)
    dst = stock_file(folder, code)
    if "jpeg" in parts:
        title, kws = _titles(animal, "ILL"), _keywords(animal, "ILL", key)
        with Image.open(src) as im:
            im = im.convert("RGB")
            mp = im.width * im.height / 1e6
            im.save(dst, "JPEG", quality=95, subsampling=0, optimize=True, dpi=(300, 300), icc_profile=icc,
                    xmp=_xmp(title, kws))
        mb = os.path.getsize(dst) / 1e6
        ok = 4 <= mp <= 100 and mb <= 45
        lines.append(f"{iid}.jpg  {mp:.1f} MP  {mb:.1f} MB  {'ok' if ok else 'OUTSIDE ADOBE LIMITS'}")
    if "csv" in parts:
        for platform, row in csv_rows(folder, animal).items():
            lines.append(f"-> {VL.rel(write_csv(csv_file(code, platform), platform, [row]))}")
    return lines
