# 000086 · Blue Whale

*Balaenoptera musculus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000086` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000086/000086 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Baleen whale family · IUCN Endangered
- Length: 24–30 m
- Weight: 100–150 t
- Lifespan: 80–90 yrs
- Pregnancy: ~11 months
- Home turf: Open oceans worldwide from polar feeding grounds to tropical breeding waters.
- On the menu: Almost only krill: up to 4 tonnes of tiny crustaceans a day, strained through baleen plates.
- Fun fact: The largest animal ever known to exist on Earth, with a heart roughly the size of a small car.
- Fun fact: Its low-frequency songs reach up to 188 decibels and can travel hundreds of kilometres underwater.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000086-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000086-MASTER-DYN.png` |
| `VF-000086-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000086-MASTER-BLOCK.png` |
| `VF-000086-LOOP` | looped dynamic animation, 1080 square | `export/VF-000086-LOOP.gif` |
| `VF-000086-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000086-CARD-EN.pdf` |
| `VF-000086-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000086-CARD-ID.pdf` |

## Look

- Background: `#A0DFFC` (soft sky blue): A deep open-ocean sky blue that evokes pelagic waters while keeping the slate-blue mottled flanks legible.
- Palette: skin `#62748E`, mottle `#90A1B9`, pleat `#CAD5E2`, belly `#DFF2FE`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000086 · Blue Whale.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
