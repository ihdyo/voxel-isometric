# Voxel Isometric

Isometric voxel art made in Blender code, one item at a time, in **categories**: **Fauna** (animals) today, **Flora**
(plants) next, and whatever else comes after. Every item is delivered as an export package: two 4096 px master renders
(a lively pose and the regular blocky pose), a looping animation (GIF) and an A5 card (PDF) in English and in Bahasa
Indonesia. Sold on **Gumroad** (volumes of 100, three versions) and on **Adobe Stock** and **Shutterstock**.

Source of truth: this folder, remote `https://github.com/ihdyo/voxel-isometric` (branch `main`). Owner: ihdyo.

## Start here

| You want to | Open |
|---|---|
| render, package, copy out or approve anything | double-click **`_for human_/voxel.bat`**; its guide is `_for human_/Voxel Isometric · How to Use.md` |
| have Claude write an item's `model.py` | attach **`_for human_/key-prompt.md`** and the item's `docs/voxel-model.md` to Claude Sonnet (the brief's `Category:` line picks fauna, flora or another kind) |
| see where every item stands | `_for human_/STATUS.md` |
| publish a volume | `01 Guide/Voxel Isometric · Platforms.md`, then `05 Publish/` |
| understand the whole project | this page, then `STRUCTURE.md`, then `01 Guide/Voxel Isometric · Production Workflow.md` |

## The folders

| Folder | What is in it |
|---|---|
| **01 Guide** | the production workflow, the platforms (Adobe Stock, Shutterstock, Gumroad), the prerequisites |
| **02 Voxels** | **the items**, one folder per category: `01 Fauna/`, `02 Flora/`, ... Each item is `NNNNNN · Common Name/` (a six-digit code that is unique in the whole library). See `02 Voxels/README.md` |
| **03 Design** | the look in one page (`DESIGN-SYSTEM.md`), the colour rules, Poppins, the owner's mark, approved reference stills |
| **04 Library** | licence and download log |
| **05 Publish** | the registry, one workbook per platform, the publish log, the stock CSVs (per item and per volume of 100) and the Gumroad packs (per volume, three versions) |
| **_for human_** | the tools you use by hand: `voxel.bat`, `key-prompt.md`, the guide, `STATUS.md` |
| **_system** | the engine (Blender + Python), the standards lock, the categories, logs, cache |
| **00 TODO** | the owner's open prompts (not part of the pipeline) |

## How an item is made (short version)

From this folder, in any terminal (Python 3.10+ with Pillow, openpyxl, PyMuPDF; Blender 5.3):

1. `python _system/studio/scripts/vf.py new "Red Fox" "Vulpes vulpes" [--category fauna]` makes the folder with the next
   code (research first: `docs/`).
2. Palette and background in `animal.json`, the brief `docs/voxel-model.md`, then `blender/model.py` (with the key
   prompt). `vf.py check <code>`.
3. `vf.py preview <code>` (or `voxel.bat` → `L`): the LOW stills, the rig and the loops. The owner approves:
   `vf.py approve <code> preview`.
4. `vf.py final <code>` (or `voxel.bat` → `U`): the two masters and the loop. Then `voxel.bat` → `P`: the GIF, the cards,
   the stock JPEG and its CSVs. The owner approves the finished item: `vf.py approve <code> final`.
5. Every 100 items of a category are a **volume**: `vf.py publish` builds the Adobe Stock and Shutterstock CSV of the
   volume and the Gumroad zips (Basic, Plus, Pro) with the listing text. Upload with
   `05 Publish/Voxel Isometric · Publishing Checklist.md`, record each upload with `vf.py log`.

Check the setup with `vf.py doctor`, everything with `vf.py verify`.
