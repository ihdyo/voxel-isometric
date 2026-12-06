# 02 Voxels · every item, by category

One folder per **category**; inside it one folder per item. The categories are listed in one place,
`_system/data/categories.json` (folder, collection name, volume size, the stock categories, the words every stock title
gets). A folder here that is not in that file is not a category.

| Folder | Category | Collection | State |
|---|---|---|---|
| `01 Fauna/` | animals | Voxel Fauna | active: volume 1 `000001`–`000100` (built); volume 2 `000102`–`000201` (records only, 2026-12-06) |
| `02 Flora/` | plants | Voxel Flora | started: volume 1 = the Saguaro `000101` + `000202`–`000300` (records only, 2026-12-06; see its README) |
| `03 Fauna (Nilant)/` | animals for the Nilant videos | Voxel Fauna (Nilant) | **internal** (2026-12-06): `N-001`–`N-028` (its own count), Nilant's animals in the voxel style, rigged and animated at 60 fps; the rig `.blend` is the deliverable, never published (see its README) |

## An item

An item is a folder `NNNNNN · Common Name/` inside its category folder.

- **The code is one running six-digit number across the whole library** (`000001` ... ). A code names exactly one item,
  so `vf.py build 000101` and every Image ID (`VF-000101-MASTER-DYN`) are unambiguous without naming the category. The
  folder it sits in is its category. The next code is `vf.py new`'s job (it never reuses one).
- **An internal category may count its own items** with a prefix (`categories.json` → `code_prefix`, `code_digits`):
  Fauna (Nilant) is `N-001 · Niyu`, `N-002 · Lion`, ... (owner, 2026-12-06), outside the running number, so the next
  sold item still takes the next six-digit code.
- **Volumes are counted inside a category**, in code order, 100 items to a volume: Fauna volume 1 is its first 100 items,
  Fauna volume 2 the next 100, Flora volume 1 the first 100 plants (their codes need not be contiguous). The stock CSVs and
  the Gumroad packs are cut the same way (`vf.py publish`).
- Inside an item (the same for every category): `overview.md` (generated front page), `animal.json` (names, look, card copy,
  sources, stock metadata, approvals; the file keeps its name for every category), `docs/` (information, references, the
  voxel brief with its `Category:` line), `assets/photos/` (reference photos for modelling, never on the artwork),
  `blender/` (`model.py`, the built `.blend`, the rig), `export/` (the package: `VF-<code>-MASTER-DYN.png`,
  `-MASTER-BLOCK.png`, `-LOOP.gif`, `-CARD-EN.pdf`, `-CARD-ID.pdf`, and `-STOCK.jpg`).

## Make a new item

```powershell
python _system/studio/scripts/vf.py new "Red Fox" "Vulpes vulpes"                 # fauna (the default category)
python _system/studio/scripts/vf.py new "Saguaro" "Carnegiea gigantea" --category flora
```

The folder is copied from the category's `_Template/`; the brief's `Category:` line already says which kind it is, so
`_for human_/key-prompt.md` applies the right rules when you attach the brief.

## Add a category

1. Add it to `_system/data/categories.json` (key, folder name `NN Label`, collection name, noun, `volume_size`,
   `adobe_category` number, `shutterstock_categories`, the keywords every title gets).
2. Make its folder here, `NN Label/`, with a `README.md`; the first item's folder becomes its `_Template/` (copy it, strip the
   item's own facts, keep `{{CODE}}`, `{{COMMON}}`, `{{SCIENTIFIC}}`).
3. Add a row to the table in section 0 of `_for human_/key-prompt.md` and a part for the new kind of object (like Part C), and
   put `Category: <key>` in its briefs.
4. If the new kind needs section names the engine does not know (`vf_standards.SECTION_STEMS`) or a motion the rig does not
   have, extend the standards first (show the owner before and after stills, then `vf.py lock "..."`).
5. Nothing else: `vf.py list`, `voxel.bat`, `vf.py publish` and the platform workbooks pick the category up from the file.
