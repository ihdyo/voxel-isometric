# Voxel Isometric · how to use `voxel.bat`

`voxel.bat` (this folder) is the one script for everything you do by hand: **double-click it**. It builds, previews and
renders the items (animals, plants, ...), packages them, copies the finished files to a folder, records your approvals, verifies the project and
holds every setting. Offline: no internet, no Claude. Blender builds and renders; Python (Pillow, openpyxl, PyMuPDF) lays the
cards.

Everything besides the code is in `module\` (see `module\README.md`): the ASCII header, this PC's settings, the remembered
choices. `STATUS.md` here is every item at a glance, with its category (rewritten by the script).

## The home screen: press a key

No Enter needed (Settings > *Menu keys* changes that). Counts such as `25 todo` show how many animals still need that step.

| Group | Key | What it does |
|---|---|---|
| **Render** | `B` Build | the `.blend` of each chosen animal from its `blender/model.py` (when missing or stale, or always with *Rebuild*) |
| | `L` LOW previews | the six review compositions at LOW into `_system\cache\preview\<code>\`, then the rig, the rig check and the GIF loops (1-2 min an animal) |
| | `U` ULTRA | for animals **you approved** (`A`): the two 4096 masters into `export\`, the loop frames into the cache (about 7 min an animal on the RTX 3050; the integrated Intel GPU cannot render ULTRA) |
| | `R` Rig | the rig and GIF loops again |
| **Publish** | `P` Package | offline, piece by piece: loop GIF, card EN, card ID, stock JPEG, stock CSVs, Gumroad packs, registry. The CSV and Gumroad pieces work on the **volume** (100 items of a category): the volume's two stock CSVs and its Basic, Plus and Pro zips are built once, after the batch |
| | `E` Export | **copies the chosen finished files to a folder**: masters, GIF, stock JPEG, PDFs, zip, CSVs (below) |
| **Manage** | `A` Approve | records *your* approval of the LOW previews (before any ULTRA render) or the finished animals; you type `approve` to confirm |
| | `N` New item | the folder from the category's `_Template` with the next six-digit code (animals: `vf.py new`, other categories: `vf.py new --category <key>`) |
| | `1` One animal | a code or a number, then any step for just that animal |
| **Check** | `D` Dashboard | every animal in the colour of its state |
| | `F` Files | one animal's files with sizes |
| | `V` Verify | `vf.py verify`: the standards lock, every animal's files, stale builds |
| **Tools** | `T` Tools | doctor, verify, registry, lineups, every overview, the status file, selftest, standards, any `vf.py` command |
| | `O` Open | Explorer: the animals, the export folder, the project, the module folder, publish, previews, this guide |
| | `S` Settings | every path and option, `K` rebinds the keys |
| | `H` Help | the keys on one screen |
| | `Q` Quit | |

## Every job: which animals, and what

Each job opens the same screen. **Animals** starts as the ones that still need it. Press `A` to choose by hand, or type
`todo`, `all`, `none` right on the screen. Under it, **checkboxes**: type a number to tick or untick (`1 3 5` several at
once), Enter to run. A batch of more than three animals asks once more (Settings > *Ask before a bigger batch*).

**Choosing animals** (`A`): a paged checklist (`n` / `p`, `g3` to jump). Type any mix, separated by spaces:

| You type | It does |
|---|---|
| `3` , `5-9` | toggles those list numbers |
| `000012` , `000010-000020` | toggles that code, or a range of codes |
| `fox` , `/fox` | adds every animal whose name, code or scientific name contains it |
| `!fox` | removes the matches |
| `all` `none` `todo` `done` `invert` | the whole list, nothing, the ones that still need it, the ones that are done, the opposite |
| Enter / `q` | keep the choice / cancel |

An animal a step cannot run on is grey with the reason (no approval, not rendered, no model) and is skipped.

## Export: copying the finished files out (`E`)

Choose the animals, tick what to copy, press Enter.

| # | Piece | File |
|---|---|---|
| 1 | Master, dynamic | `VF-<code>-MASTER-DYN.png` |
| 2 | Master, blocky | `VF-<code>-MASTER-BLOCK.png` |
| 3 | Loop GIF | `VF-<code>-LOOP.gif` |
| 4 | Stock JPEG | `VF-<code>-STOCK.jpg` |
| 5 / 6 | Cards | `VF-<code>-CARD-EN.pdf`, `-CARD-ID.pdf` |
| 7 | Gumroad packs | `Voxel Fauna · Vol 01 (000001 - 000100) · Basic.zip`, `· Plus.zip`, `· Pro.zip` (copied once, into `Gumroad\`) |
| 8 | Stock CSVs | per item `Stock\Adobe Stock\<code> · Adobe Stock.csv`, `Stock\Shutterstock\...`, and the volume files `Stock\Adobe Stock (000001 - 000100).csv`, `Shutterstock (...)` (the layout of the Stock.rar) |

Presets (type the word): `all`, `stock` (JPEG + CSVs), `pdf`, `gif`, `gumroad` (the volume zips), `masters`.

- **Where to:** the folder in Settings > *Copy files to*, or press `D` on the screen to change it. If it is empty or cannot be
  reached (an unplugged drive), the files go to **`_temp\`** in this project (git-ignored) and the screen says so.
- **Layout:** one folder per animal (`000001 · Red Fox\...`), everything in one folder, or one folder per kind (`Masters\`,
  `GIF\`, `PDF\`, `Stock\`, `Gumroad\`, `CSV\`).
- **Files already there:** replaced only if different (default), always, or never. A copy goes through a `.part` name, so a
  stopped copy never leaves a half file.
- Settings > *Copy right after Package* does the same automatically after every Package; *Open the folder when copied* shows it.

## Settings (`S`): every variable

Paths (voxels folder, Blender, Python, export folder), the export copy, render (rigs at once, when to ask), look (colours,
ASCII header on every screen / home only / thin bar / none, cover, one-key menu, pauses). Type a number to change it. Paths
accept `-` for automatic; `?` on the Blender line lists the installs found. `K` rebinds any hotkey to a free key.
They are stored in `module\settings.json`; `voxel.bat set` and `voxel.bat get` read and write the same values.

The ASCII header is `module\header.txt`: replace the art with your own text.

## The colours

| Colour | Means |
|---|---|
| Green | done: the whole export package built (and approved) |
| Yellow | preview approved: the ULTRA renders wait (`U`, then `P`) |
| Blue | LOW preview rendered, waiting for your look |
| Cyan | built, not previewed yet |
| Red | stale: the model, palette or standards changed since the `.blend` was built (`B`) |
| Grey | not built (no model yet) |

## Pausing and carrying on

Press `Ctrl+C` or close the window. Every finished image is kept; run the same job again and it renders only what is
missing or older than the animal's `.blend`. Every job can also **shut the PC down when it finishes** (60 seconds to cancel
with `shutdown /a`): tick it for a long ULTRA batch overnight.

## Without the menu

Every job works on the command line too (`voxel.bat <command> --help`). Animals are codes, ranges, names or `all`; none
means the ones that still need it. The command line starts from the defaults, not from the remembered choices.

```
voxel.bat status | files 000001 | verify | doctor | new "Red Fox" "Vulpes vulpes"
voxel.bat build   [animals] [--force]
voxel.bat preview [animals] [--stills] [--force] [--rig-force] [--jobs 3]
voxel.bat final   [animals] [--parts dyn,block,loop] [--low] [--force]
voxel.bat package [animals] [--preset full|stock|pdf|gif|gumroad | --parts gif,card_en,card_id,stock,csv,zip,registry] [--low] [--force]
voxel.bat rig     [animals] [--force] [--no-preview] [--jobs 3] [--lineups]
voxel.bat collect [animals] [--to D:\Exports] [--preset all|stock|pdf|gif|gumroad|masters | --parts ...] [--layout animal|flat|type] [--overwrite newer|always|never] [--open]
voxel.bat approve [animals] [--stage preview|final] [--yes]
voxel.bat set [key [value]]        voxel.bat get key        voxel.bat vf <any vf.py command>
voxel.bat collect 000001-000010 --preset stock --to D:\Stock     the stock files of ten animals
voxel.bat final   all --parts dyn,block --shutdown               both masters of everything, then shut down
voxel.bat 000001 final                                           the older short form
```

The engine behind them is `python _system/studio/scripts/vf.py` (`render-all`, `final`, `package`, `verify`, ...), and the
program is `_system/studio/scripts/studio.py` (menu, settings) with `render_jobs.py` (what each job runs).

## Quality

| | ULTRA (final) | LOW (preview) |
|---|---|---|
| Size | 4096 on the long side (1:1 4096², 9:16 2304×4096, 16:9 4096×2304) | a quarter (1024 on the long side) |
| Light | 256 samples (64 on the shadow pass), full-resolution ray tracing, 4 shadow rays | 8 samples, quarter-resolution ray tracing |
| Time | about 3.5 min a master, 2.5 min the loop (RTX 3050 Laptop) | about a second an image |

The values live in `_system/studio/blender/vf_standards.py` (`PROFILES`) and are listed in the skill `voxel-animal-production`.

## What is in this folder

| Path | What |
|---|---|
| `voxel.bat` | the one script (double-click) |
| `STATUS.md` | every item at a glance (rewritten by `voxel.bat` and `vf.py render-all`) |
| `key-prompt.md` | the prompt for Claude: attach it with an item's brief to get its `model.py` (fauna, flora or another kind: the brief's `Category:` line decides) |
| `Voxel Isometric · How to Use.md` | this guide |
| `module\` | the ASCII header and this PC's settings, remembered choices, Python path (`module\README.md`) |

## Package (`P`, after the renders)

Offline, no Blender: the pieces above, for the animals you chose, in the order GIF, cards, stock JPEG, CSVs, zip, registry
(the volume files after the items in them). It needs Python with Pillow, openpyxl and PyMuPDF (`pip install pillow openpyxl pymupdf`;
`voxel.bat` offers to install them). A card whose text does not fit stops with the field to shorten (`animal.json -> info`,
or `i18n.id` for the Indonesian card); the other animals go on.
