# 000084 · Blue Poison Frog

*Dendrobates tinctorius azureus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000084` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000084/000084 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Amphibian · Poison frog · IUCN Least Concern
- Length: 3–4.5 cm
- Weight: 3–8 g
- Lifespan: 4–6 yrs
- Clutch: 5–10 eggs
- Home turf: Isolated forest islands surrounded by the Sipaliwini savanna in southern Suriname.
- On the menu: Ants, mites, termites, beetles, and tiny flies on the moist forest floor.
- Fun fact: Its electric-blue skin warns 'don't eat me!', and each frog's spot pattern is one of a kind.
- Fun fact: Its poison comes from the ants and mites it eats. Frogs fed fruit flies are harmless.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000084-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000084-MASTER-DYN.png` |
| `VF-000084-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000084-MASTER-BLOCK.png` |
| `VF-000084-LOOP` | looped dynamic animation, 1080 square | `export/VF-000084-LOOP.gif` |
| `VF-000084-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000084-CARD-EN.pdf` |
| `VF-000084-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000084-CARD-ID.pdf` |

## Look

- Background: `#B5D8FE` (soft periwinkle): A cool rainforest-mist periwinkle blue that harmonizes with the cobalt body while letting the black spots read crisply.
- Palette: skin `#155DFC`, limbs `#432DD7`, spot `#171717`, belly `#00BCFF`, white `#FAFAF9`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000084 · Blue Poison Frog.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
- 2026-11-21: common name shortened from 'Blue Poison Dart Frog' to fit the cards
