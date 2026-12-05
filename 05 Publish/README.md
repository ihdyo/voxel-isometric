# 05 Publish · registry, uploads and packs

Everything that leaves the project, and the record of what left. Built by scripts (`vf.py register`, `stock`, `publish`,
`log`); never edit a built file by hand (the amber cells of the workbooks are yours).

| File or folder | Use |
|---|---|
| `Voxel Fauna · Registry.xlsx` | The animals' information (owner 2026-11-21: "the registry excel should list the animal info"): **Read Me**, **Animals** (one row per species: code, names in English and Indonesian, classification, IUCN status, real size, the four stats, habitat, diet, the two facts, background and palette, motion, folder, status, approval dates; Notes amber). One registry per category (`Voxel Flora · Registry.xlsx` when the first plant is registered). Written by `vf.py registry` and `vf.py register <code>`. |
| `Platforms/Voxel Isometric · <Platform>.xlsx` | One workbook per platform, three only (owner, 2026-12-05): **Adobe Stock**, **Shutterstock** (the stock JPEG), **Gumroad** (the package, in volumes). Sheets: **Read Me** (the platform's rules), **Items** (one row per item: Image ID, file, file status, and the amber State / link / notes), **Publish Log**; Gumroad also **Volumes** (one row per volume and version: the zip, its size, the price, the State). |
| `Voxel Isometric · Publish Log.md` | Every upload event, dated (the same rows as the workbooks' Publish Log sheets), written by `vf.py log`. |
| `Voxel Isometric · Publishing Checklist.md` | Before and after every upload. |
| `Stock/` | **A CSV per platform per volume** (`Adobe Stock (000001 - 000100).csv`, `Shutterstock (000001 - 000100).csv`: 100 rows) and one row per item in `Stock/Adobe Stock/<code> · Adobe Stock.csv`, `Stock/Shutterstock/<code> · Shutterstock.csv`. The format of the owner's Stock.rar (`01 Guide/Voxel Isometric · Platforms.md`). |
| `Gumroad/` | Per volume: `Voxel Fauna · Vol 01 (000001 - 000100) · Basic.zip`, `· Plus.zip`, `· Pro.zip` and `Voxel Fauna · Vol 01 · Listing.md` (the product text, the versions with their prices, what you keep after fees, the upload steps). |

## Volumes and versions

A **volume** is 100 items of one category, in code order: Fauna Vol 01 = `000001`–`000100`. `vf.py publish` builds
the volume's files (`--volume N`, `--parts csv,zip,listing`, `--tiers basic,plus,pro`; `--partial` for a volume that is not
full yet, its files say "draft"). `voxel.bat` → P does the same after a package when the CSV and zip pieces are ticked.

| Version | Price | Holds, per item |
|---|---|---|
| **Basic** | $19 | the two 4096 px masters (dynamic, blocky) and the looping GIF |
| **Plus** | $39 | Basic + the A5 card PDFs (English, Bahasa Indonesia) |
| **Pro** | $79 | Plus + the model `.blend` and the rigged `· Rig.blend` |

The prices and files are in `_system/data/gumroad.json`; change them there and run `vf.py publish --parts listing` for a new
listing. `vf.py register` adds or updates rows by code and Image ID; it never duplicates a row or overwrites an amber cell.
Close a workbook in Excel before running it.
