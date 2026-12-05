# 000049 · Alpaca

*Vicugna pacos* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000049` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000049/000049 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Camel family · IUCN Not Evaluated
- Shoulder: 81–99 cm
- Weight: 55–85 kg
- Lifespan: 15–20 yrs
- Pregnancy: ~11 months
- Home turf: High Andean wetlands and puna grasslands at 3,500–5,000 m in Peru, Bolivia and Chile.
- On the menu: Soft highland grasses, sedges and leaves, nibbled without pulling up the roots.
- Fun fact: Bred over 5,000 years ago from the wild vicuña for its soft fleece, not to carry loads.
- Fun fact: Llamas have long banana-shaped ears; alpacas have short, straight ones and a fluffy topknot.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000049-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000049-MASTER-DYN.png` |
| `VF-000049-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000049-MASTER-BLOCK.png` |
| `VF-000049-LOOP` | looped dynamic animation, 1080 square | `export/VF-000049-LOOP.gif` |
| `VF-000049-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000049-CARD-EN.pdf` |
| `VF-000049-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000049-CARD-ID.pdf` |

## Look

- Background: `#F7C1E3` (soft orchid): A soft pastel blossom pink that accentuates the cloud-like fluffy cream fleece and gentle round face.
- Palette: fleece `#FAFAF9`, shade `#FEF3C6`, face `#FEE685`, nose `#44403B`, white `#FAFAF9`, eye `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000049 · Alpaca.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
