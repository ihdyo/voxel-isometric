# 000091 · West Indian Manatee

*Trichechus manatus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000091` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000091/000091 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Manatee family · IUCN Vulnerable
- Length: 2.7–3.5 m
- Weight: 400–600 kg
- Lifespan: 40–60 yrs
- Pregnancy: 12–14 mo
- Home turf: Warm, shallow coasts, estuaries, mangrove creeks and freshwater springs, Florida to Brazil.
- On the menu: Seagrasses, water hyacinth and mangrove leaves: up to a tenth of its body weight a day.
- Fun fact: Replaces its molars continuously throughout life ('marching molars') as abrasive plants wear them down.
- Fun fact: Its closest land relatives are elephants and hyraxes. It even has toenail-like flipper nails.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000091-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000091-MASTER-DYN.png` |
| `VF-000091-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000091-MASTER-BLOCK.png` |
| `VF-000091-LOOP` | looped dynamic animation, 1080 square | `export/VF-000091-LOOP.gif` |
| `VF-000091-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000091-CARD-EN.pdf` |
| `VF-000091-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000091-CARD-ID.pdf` |

## Look

- Background: `#9DE5D6` (soft mint): A soft seagrass-lagoon pale teal that complements the warm grey-brown skin and evokes shallow springs.
- Palette: skin `#A6A09B`, shade `#79716B`, snout `#D6D3D1`, nail `#E7E5E4`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000091 · West Indian Manatee.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
