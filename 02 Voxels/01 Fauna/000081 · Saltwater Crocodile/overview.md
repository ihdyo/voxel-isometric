# 000081 · Saltwater Crocodile

*Crocodylus porosus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000081` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000081/000081 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Reptile · Crocodile family · IUCN Least Concern
- Length: 3–6 m
- Weight: 200–1,000kg
- Lifespan: 70+ yrs
- Clutch: 40–60 eggs
- Home turf: Estuaries, mangrove swamps, coastal rivers and open sea from India to northern Australia.
- On the menu: Fish, crabs, turtles, birds, wild boars, and large mammals ambushed at the water's edge.
- Fun fact: Delivers the strongest measured bite force of any living animal, exceeding 16,000 newtons.
- Fun fact: Salt glands on its tongue get rid of extra salt, so it can cross hundreds of km of ocean.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000081-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000081-MASTER-DYN.png` |
| `VF-000081-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000081-MASTER-BLOCK.png` |
| `VF-000081-LOOP` | looped dynamic animation, 1080 square | `export/VF-000081-LOOP.gif` |
| `VF-000081-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000081-CARD-EN.pdf` |
| `VF-000081-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000081-CARD-ID.pdf` |

## Look

- Background: `#ADE4C0` (soft leaf green): A calm mangrove-leaf green that frames the dark olive armor and pale ivory teeth without muddy contrast.
- Palette: scales `#474739`, ridge `#44403B`, belly `#FEF3C6`, tooth `#FAFAF9`, iris `#FFD230`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000081 · Saltwater Crocodile.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
