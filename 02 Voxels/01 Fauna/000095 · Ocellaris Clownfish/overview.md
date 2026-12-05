# 000095 · Ocellaris Clownfish

*Amphiprion ocellaris* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000095` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000095/000095 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Fish · Damselfish family · IUCN Least Concern
- Length: 8–11 cm
- Weight: 10–25 g
- Lifespan: 6–10 yrs
- Clutch: 100–1,000
- Home turf: Warm, shallow coral reefs and lagoons from the eastern Indian Ocean to the western Pacific.
- On the menu: Zooplankton, copepods, benthic algae, and food scraps shared by its host sea anemone.
- Fun fact: Coated in a specialized sugar-based mucus layer that prevents its host sea anemone from firing stinging cells.
- Fun fact: Born male; if the dominant breeding female dies, the largest male permanently transforms into the new female.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000095-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000095-MASTER-DYN.png` |
| `VF-000095-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000095-MASTER-BLOCK.png` |
| `VF-000095-LOOP` | looped dynamic animation, 1080 square | `export/VF-000095-LOOP.gif` |
| `VF-000095-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000095-CARD-EN.pdf` |
| `VF-000095-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000095-CARD-ID.pdf` |

## Look

- Background: `#F4CC9E` (soft sand): A warm coral-sunset pastel orange that harmonizes with the vibrant tangerine scales and crisp white bands.
- Palette: body `#FF6900`, stripe `#FAFAF9`, outline `#171717`, iris `#FFB900`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000095 · Ocellaris Clownfish.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
- TO VERIFY before the final (2026-11-21 recheck): check the IUCN status of Amphiprion ocellaris (assessed?)
