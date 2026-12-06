# 01 Fauna · one folder per species

Category `fauna` (collection **Voxel Fauna**): isometric voxel animals, `000001 · Red Fox` ... `000100 · Hercules Beetle` (volume 1), then `000102 · Leopard` ... `000201 · Common Cuttlefish` (volume 2:
records only since 2026-12-06, no models yet; `000101` is the first plant, in `02 Flora/`).
The code is one running six-digit number across the whole library (`02 Voxels/README.md`). Make a new animal only with

```powershell
python _system/studio/scripts/vf.py new "<Common name>" "<Genus species>"
```

It copies `_Template/`, takes the next code and sets the status to Research. One folder per species, never two.

The live state of every animal is in `_for human_/STATUS.md` (written by `vf.py`) or on the `voxel.bat` dashboard; each
folder's `overview.md` shows its own stage. The list of the hundred, with each one's real name and scientific name, is
`05 Publish/Voxel Fauna · Registry.xlsx`. Review lineups per 25 animals (rig check, motion GIF, LOW stills, card fronts and
backs) are in `_preview/` (`vf.py lineups`).

Backgrounds are rendered exactly: one OKLCH chroma (0.075) for every animal, the hue chosen per animal (habitat, or the
complement of its coat).

## Inside an animal folder

| Path | Contents |
|---|---|
| `overview.md` | The front page: progress through the six phases, the export package with its IDs, the look, the files. Written by `vf.py overview` (and after preview, final, approve, register). |
| `animal.json` | The source of truth: names, status, `look` (palette, background, why), `info` (what the card prints, every item citing a source id), `i18n.id` (the Indonesian copy), `motion`, `sources`, `stock` (title, keywords), `approvals`, `notes`, `history`. |
| `docs/animal-info.md` | The full biological documentation, every statement numbered to a source. |
| `docs/references.md` | The numbered sources and every reference photograph (what it shows, author, licence, URL, use). |
| `docs/voxel-model.md` | The voxel brief: `Category: fauna`, palette (= `animal.json`), size and pose, proportions per part, features, colour map, motion. Attach it with `_for human_/key-prompt.md` to write `model.py`. |
| `assets/photos/` | Genuine photographs (public domain, CC0 or CC BY): modelling references only, never on the artwork. |
| `blender/model.py` | The voxel model (source of truth). |
| `blender/<code> · <Name>.blend` | The editable Blender project, built from `model.py` by `vf.py build` (or `voxel.bat`). Never edited by hand. |
| `blender/<code> · <Name> · Rig.blend`, `· Rig.glb`, `rig.json` | The rigged, animated version (`vf.py rig`). |
| `blender/build.json`, `blender/README.md` | Stamp of the last build (Blender version, model, look and standards hashes, framing, render times) and its summary. |
| `export/` | The export package: `VF-<code>-MASTER-DYN.png`, `-MASTER-BLOCK.png` (4096 px square), `-LOOP.gif` (1080 px), `-CARD-EN.pdf`, `-CARD-ID.pdf` (A5), and `-STOCK.jpg` (the dynamic master as the stock JPEG). |
