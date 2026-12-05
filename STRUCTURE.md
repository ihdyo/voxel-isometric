# Voxel Isometric · directory structure

Not an app: guides, one folder per item (grouped in categories), design assets, a licence log, registry and platform
workbooks, the stock CSVs and Gumroad packs, and an engine (Blender for the pictures, Python for the type, the registry
and the stock files). Conventions (from Nilant, `../Nilant/STRUCTURE.md`, 2026-11-15): numbered top folders `NN Name`,
human-facing files `Voxel Isometric · Title`, item folders `NNNNNN · Common Name` (a six-digit code, unique in the whole
library).

```
voxel-isometric/
├── README.md                     start here: what it is, where things are, the short workflow
├── STRUCTURE.md                  this file
├── CLAUDE.md                     context for AI agents (status, contract, hard rules, commands, gotchas)
├── .gitignore
├── .claude/skills/
│   ├── voxel-animal-production/  THE production skill (single source of truth; name kept, covers every category)
│   └── bsk-blender-director, bsk-creature-artist, bsk-stylized-style, bsk-qa-review   generic Blender craft (MIT)
├── 00 TODO/                      the owner's prompts while they are open
├── 01 Guide/
│   ├── Voxel Isometric · Production Workflow.md
│   ├── Voxel Isometric · Platforms.md          Adobe Stock, Shutterstock, Gumroad (volumes, versions, prices)
│   └── Voxel Isometric · Prerequisites.md
├── 02 Voxels/                    ★ every item, by category
│   ├── README.md                 the categories, the code rule, volumes, how to add a category
│   ├── 01 Fauna/                 category fauna (Voxel Fauna): the animals
│   │   ├── README.md
│   │   ├── _Template/            copied by `vf.py new`
│   │   ├── _preview/             review lineups per 25 animals (`vf.py lineups`)
│   │   └── 000001 · Red Fox/ … 000100 · Hercules Beetle/
│   │       ├── overview.md       front page (generated)
│   │       ├── animal.json       source of truth: names, look, card copy, sources, stock metadata, approvals
│   │       ├── docs/             animal-info.md, references.md, voxel-model.md (the brief, with `Category:`)
│   │       ├── assets/photos/    reference photographs (modelling only, never on the artwork)
│   │       ├── blender/          model.py (source), the built .blend, the rig (.blend, .glb), build.json, README.md
│   │       └── export/           VF-<code>-MASTER-DYN.png, -MASTER-BLOCK.png, -LOOP.gif, -CARD-EN.pdf, -CARD-ID.pdf, -STOCK.jpg
│   └── 02 Flora/                 category flora (Voxel Flora): the plants (same shape as an animal folder)
├── 03 Design/
│   ├── DESIGN-SYSTEM.md          the look in one page
│   ├── Color/                    the colour rules (hex only, one-chroma backgrounds)
│   ├── Fonts/                    Poppins (OFL)
│   ├── Logo/                     the owner's ihdyo mark (the back of the card)
│   └── Reference/                approved look sheets
├── 04 Library/
│   └── README.md                 licence and download log
├── 05 Publish/
│   ├── README.md
│   ├── Voxel Fauna · Registry.xlsx            the animals' information (one registry per category)
│   ├── Platforms/                Voxel Isometric · Adobe Stock.xlsx, · Shutterstock.xlsx, · Gumroad.xlsx (items, state, publish log; Gumroad also Volumes)
│   ├── Voxel Isometric · Publish Log.md       every upload event (vf.py log)
│   ├── Voxel Isometric · Publishing Checklist.md
│   ├── Stock/                    Adobe Stock (000001 - 000100).csv, Shutterstock (...).csv = one per volume of 100;
│   │   ├── Adobe Stock/          <code> · Adobe Stock.csv        one row per item
│   │   └── Shutterstock/         <code> · Shutterstock.csv
│   └── Gumroad/                  Voxel Fauna · Vol 01 (000001 - 000100) · Basic.zip, · Plus.zip, · Pro.zip, and · Listing.md
├── _for human_/                  the tools you use by hand
│   ├── voxel.bat                 the one script: double-click (menu, hotkeys, settings, export copy)
│   ├── key-prompt.md             attach with an item's brief to Claude Sonnet: writes its model.py (fauna, flora, any kind)
│   ├── Voxel Isometric · How to Use.md
│   ├── STATUS.md                 every item at a glance (written by vf.py)
│   └── module/                   header.txt (ASCII art), settings.json, options.json, python_path.txt (this PC's are git-ignored)
└── _system/
    ├── README.md
    ├── data/                     categories.json (the categories), gumroad.json (versions, prices), standards.lock.json, brand.json
    ├── log/                      WORKLOG.md, DECISIONS.md, PLAN.md
    ├── cache/                    previews, plates, selftest, jobs (git-ignored, safe to delete)
    └── studio/
        ├── blender/              vf_standards.py, vf_voxel.py, vf_scene.py, vf_job.py, vf_rig.py, vf_export.py, vf_color.py, selftest_model.py
        └── scripts/              vf.py, studio.py, render_jobs.py, render_art.py, vflib.py, infographic.py, package.py, registry.py, stock.py, publish.py
```

## How the pieces relate

- **Category → item → export.** `_system/data/categories.json` lists the categories; each has a folder in `02 Voxels/`; each
  item folder holds its `export/` package. Nothing else needs to know a category exists: the engine, `voxel.bat`, the registry
  and the publishing code read the file.
- **Item → volume → platform files.** Every 100 items of a category (code order) are a volume. `vf.py publish` turns a
  volume into one CSV per stock platform and three Gumroad zips.
- **One script each:** numbers in `_system/studio/blender/vf_standards.py`; an item's facts in its `animal.json`; its
  geometry in `blender/model.py`; the stock CSV formats in `stock.py` (`CSV_FORMATS`); the Gumroad versions and prices in
  `_system/data/gumroad.json`.

## Generated and ignored
- `_system/cache/` – previews, plates, selftest renders, job logs.
- `_for human_/module/settings.json`, `options.json`, `python_path.txt`, `blender_path.txt` – this PC's.
- `_temp/` – the export copy's fallback folder.
- Built files (`.blend`, rigs, `overview.md`, `blender/README.md`, the CSVs, the zips, the registry rows) come from scripts: never edit them by hand.
