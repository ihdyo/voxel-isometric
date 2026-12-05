# 000054 · Highland Cattle

*Bos taurus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000054` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000054/000054 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Cattle family · IUCN Not Evaluated
- Shoulder: 1.1–1.3 m
- Weight: 420–800 kg
- Lifespan: 15–20 yrs
- Horn span: Up to 1.5 m
- Home turf: Rugged wet moorlands, hills and coastal pastures of the Scottish Highlands and islands.
- On the menu: Coarse moorland grasses, heather, sedges and shrubs that other cattle breeds cannot digest.
- Fun fact: Their iconic shaggy fringe—called a 'dossan' in Scots—shields their eyes from driving rain, snow and midges.
- Fun fact: They grow a double coat (oily outer hair over a downy undercoat) instead of thick back fat to stay warm.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000054-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000054-MASTER-DYN.png` |
| `VF-000054-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000054-MASTER-BLOCK.png` |
| `VF-000054-LOOP` | looped dynamic animation, 1080 square | `export/VF-000054-LOOP.gif` |
| `VF-000054-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000054-CARD-EN.pdf` |
| `VF-000054-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000054-CARD-ID.pdf` |

## Look

- Background: `#F7CBA0` (soft sand): A warm heather-apricot backdrop that pairs naturally with its iconic ginger-red coat and sweeping cream horns.
- Palette: coat `#CA3500`, fringe `#F54900`, horn `#FEF3C6`, muzzle `#FEE685`, white `#FAFAF9`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000054 · Highland Cattle.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
