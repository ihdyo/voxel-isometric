# 000097 · Blue-ringed Octopus

*Hapalochlaena lunulata* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000097` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000097/000097 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mollusc · Octopus family · IUCN Least Concern
- Length: 10–12 cm
- Weight: 10–30 g
- Lifespan: 1–2 yrs
- Eggs: 50–100
- Home turf: Shallow coral reefs, tide pools and rubble flats from northern Australia to Indonesia.
- On the menu: Small crabs, hermit crabs, and shrimp hunted at night on reef flats.
- Fun fact: Flashes around 50 to 60 iridescent blue rings in a fraction of a second as a warning display when threatened.
- Fun fact: Bacteria in its body make tetrodotoxin, a nerve poison far deadlier than cyanide.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000097-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000097-MASTER-DYN.png` |
| `VF-000097-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000097-MASTER-BLOCK.png` |
| `VF-000097-LOOP` | looped dynamic animation, 1080 square | `export/VF-000097-LOOP.gif` |
| `VF-000097-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000097-CARD-EN.pdf` |
| `VF-000097-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000097-CARD-ID.pdf` |

## Look

- Background: `#CBC38A` (soft straw): A bright sunlit reef yellow that harmonizes with the golden ochre body while letting the electric cyan rings glow.
- Palette: skin `#FFB900`, patch `#BB4D00`, ring `#00D3F2`, ring_dark `#171717`, sucker `#FEF3C6`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000097 · Blue-ringed Octopus.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
- TO VERIFY before the final (2026-11-21 recheck): check the IUCN status of Hapalochlaena lunulata (assessed?)
