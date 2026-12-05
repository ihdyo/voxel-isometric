# 000039 · Western Gorilla

*Gorilla gorilla* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000039` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000039/000039 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Great ape family · IUCN Critically Endangered
- Height: 1.4–1.8 m
- Weight: 70–200 kg
- Lifespan: 35–40 yrs
- Pregnancy: 255 days
- Home turf: Lowland tropical rainforests and swamp forests across Central Africa.
- On the menu: Leaves, stems, shoots, fruit and termites. An adult munches up to 18 kg of greens a day!
- Fun fact: The largest living primate; adult males develop a saddle of silver-white hair across their backs around age 12.
- Fun fact: A silverback's chest-beat echoes over 1 km through dense jungle and honestly signals his body size to rivals.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000039-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000039-MASTER-DYN.png` |
| `VF-000039-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000039-MASTER-BLOCK.png` |
| `VF-000039-LOOP` | looped dynamic animation, 1080 square | `export/VF-000039-LOOP.gif` |
| `VF-000039-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000039-CARD-EN.pdf` |
| `VF-000039-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000039-CARD-ID.pdf` |

## Look

- Background: `#A6E4C7` (soft mint): A rich Congo-basin forest emerald green that frames the charcoal-black coat and silverback saddle.
- Palette: coat `#535761`, silver `#D1D5DB`, skin `#1E2025`, chest `#33363D`, white `#FAFAF9`, eye `#7B3306`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000039 · Western Gorilla.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
