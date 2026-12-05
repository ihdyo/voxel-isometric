# 000077 · Komodo Dragon

*Varanus komodoensis* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000077` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000077/000077 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Reptile · Monitor lizard · IUCN Endangered
- Length: 2–3 m
- Weight: 70–90 kg
- Lifespan: 30–50 yrs
- Clutch: 15–30 eggs
- Home turf: Dry savannas, monsoon forests and coastal scrub on Komodo, Rinca, Flores and Gili Motang.
- On the menu: Deer, wild pigs, water buffalo and carrion, taken with jagged teeth and venom.
- Fun fact: The heaviest living lizard on Earth, capable of eating up to 80 percent of its body weight in a single meal.
- Fun fact: Uses a deeply forked yellow tongue to sample airborne scent molecules from up to 4 km away.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000077-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000077-MASTER-DYN.png` |
| `VF-000077-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000077-MASTER-BLOCK.png` |
| `VF-000077-LOOP` | looped dynamic animation, 1080 square | `export/VF-000077-LOOP.gif` |
| `VF-000077-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000077-CARD-EN.pdf` |
| `VF-000077-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000077-CARD-ID.pdf` |

## Look

- Background: `#F4CC9E` (soft sand): A warm dry-savanna terracotta orange that contrasts with the rugged charcoal-grey scales of Komodo Island.
- Palette: scales `#57534D`, shade `#44403B`, belly `#A6A09B`, claw `#262626`, tongue `#FFD230`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000077 · Komodo Dragon.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
