# 000063 · American Beaver

*Castor canadensis* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000063` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000063/000063 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Beaver family · IUCN Least Concern
- Length: 0.9–1.2 m
- Weight: 11–32 kg
- Lifespan: 10–15 yrs
- Dive time: to 15 min
- Home turf: Freshwater streams, rivers, ponds, marshes and wooded lakes across North America.
- On the menu: Inner bark and twigs of aspen, willow, birch and cottonwood, plus water lilies and pond plants.
- Fun fact: A builder of dams from logs and mud, creating wetlands that hundreds of other species call home.
- Fun fact: Its front teeth are bright orange because their enamel is reinforced with iron, making them self-sharpening.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000063-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000063-MASTER-DYN.png` |
| `VF-000063-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000063-MASTER-BLOCK.png` |
| `VF-000063-LOOP` | looped dynamic animation, 1080 square | `export/VF-000063-LOOP.gif` |
| `VF-000063-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000063-CARD-EN.pdf` |
| `VF-000063-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000063-CARD-ID.pdf` |

## Look

- Background: `#A2DEFD` (soft sky blue): A crisp pond-water sky blue that sets off its glossy chestnut fur, orange incisors and broad scaly paddle tail.
- Palette: coat `#7B3306`, belly `#BB4D00`, tail `#44403B`, tooth `#FF6900`, white `#FAFAF9`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000063 · American Beaver.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
- 2026-11-21: common name shortened from 'North American Beaver' to fit the cards
