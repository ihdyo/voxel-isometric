# 000050 · Bactrian Camel

*Camelus bactrianus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000050` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000050/000050 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Camel family · IUCN Not Evaluated
- Height: 1.8–2.3 m
- Weight: 300–1,000kg
- Lifespan: 35–50 yrs
- Pregnancy: 13 months
- Home turf: Cold rocky deserts, steppes and dunes of Central Asia, from −40 °C winters to 40 °C summers.
- On the menu: Thorny shrubs, dry grass and salty plants, and up to 100 litres of water in one go.
- Fun fact: Its two humps store fat—not water—which converts into energy and hydration during long desert treks.
- Fun fact: Double rows of long eyelashes and closable nostrils seal out fierce Gobi sandstorms.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000050-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000050-MASTER-DYN.png` |
| `VF-000050-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000050-MASTER-BLOCK.png` |
| `VF-000050-LOOP` | looped dynamic animation, 1080 square | `export/VF-000050-LOOP.gif` |
| `VF-000050-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000050-CARD-EN.pdf` |
| `VF-000050-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000050-CARD-ID.pdf` |

## Look

- Background: `#F4CC9E` (soft sand): A warm desert-sand pastel that echoes the Gobi dunes and contrasts cleanly with its thick dark-brown winter coat.
- Palette: coat `#973C00`, shag `#461901`, muzzle `#FEE685`, white `#FAFAF9`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000050 · Bactrian Camel.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
- TO VERIFY before the final (2026-11-21 recheck): the status is the domestic Bactrian camel's (NE); the wild Camelus ferus is CR
