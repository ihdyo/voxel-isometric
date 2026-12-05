# 000037 · Spotted Hyena

*Crocuta crocuta* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000037` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000037/000037 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Hyena family · IUCN Least Concern
- Body length: 95–165 cm
- Weight: 40–86 kg
- Lifespan: 12–25 yrs
- Pregnancy: 110 days
- Home turf: Open savannas, grasslands, woodlands and semi-deserts across sub-Saharan Africa.
- On the menu: Wildebeest, zebras, gazelles, warthogs and even bones. Clans hunt most of their own food.
- Fun fact: Spotted hyena clans are strict matriarchies where every female outranks every adult male.
- Fun fact: Their bone-crushing jaws exert over 4,500 newtons of force, letting them digest bones, teeth and hooves.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000037-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000037-MASTER-DYN.png` |
| `VF-000037-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000037-MASTER-BLOCK.png` |
| `VF-000037-LOOP` | looped dynamic animation, 1080 square | `export/VF-000037-LOOP.gif` |
| `VF-000037-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000037-CARD-EN.pdf` |
| `VF-000037-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000037-CARD-ID.pdf` |

## Look

- Background: `#D0CA91` (soft straw): A warm sun-bleached savanna straw yellow that evokes dry African grasslands and sets off the spotted tan coat.
- Palette: coat `#FFD230`, spot `#44403B`, muzzle `#292524`, mane `#E17100`, white `#FAFAF9`, eye `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000037 · Spotted Hyena.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
