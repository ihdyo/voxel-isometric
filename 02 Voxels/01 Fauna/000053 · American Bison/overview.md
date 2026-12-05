# 000053 · American Bison

*Bison bison* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000053` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000053/000053 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Cattle family · IUCN Near Threatened
- Shoulder: 1.5–2 m
- Weight: 318–1,000kg
- Lifespan: 15–20 yrs
- Top speed: 56 km/h
- Home turf: Open grasslands, prairies, river valleys and plains across North America.
- On the menu: Prairie grasses and sedges, grazed across vast open plains throughout the year.
- Fun fact: North America's heaviest land animal. It weighs about a tonne, yet runs 56 km/h and jumps 1.8 m!
- Fun fact: Their massive head and shoulder hump act like a snowplow to sweep away deep winter snow from grass.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000053-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000053-MASTER-DYN.png` |
| `VF-000053-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000053-MASTER-BLOCK.png` |
| `VF-000053-LOOP` | looped dynamic animation, 1080 square | `export/VF-000053-LOOP.gif` |
| `VF-000053-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000053-CARD-EN.pdf` |
| `VF-000053-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000053-CARD-ID.pdf` |

## Look

- Background: `#E3D59C` (soft straw): A warm prairie-wheat amber that complements its rich dark-brown shaggy forequarters and golden-tan hindquarters.
- Palette: shag `#1C1917`, coat `#973C00`, horn `#A6A09B`, hoof `#171717`, white `#FAFAF9`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000053 · American Bison.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
