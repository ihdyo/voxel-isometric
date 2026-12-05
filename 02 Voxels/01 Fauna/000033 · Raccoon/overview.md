# 000033 · Raccoon

*Procyon lotor* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000033` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000033/000033 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Raccoon family · IUCN Least Concern
- Body length: 40–70 cm
- Weight: 3.5–9 kg
- Lifespan: 2–3 yrs
- Pregnancy: 63–65 days
- Home turf: Forests near streams, marshes and lakes across North America, and plenty of city parks.
- On the menu: Crayfish, frogs, insects, acorns, berries, corn and eggs—an adaptable nocturnal omnivore.
- Fun fact: Wetting its paws softens the skin and sharpens its touch, so 'washing' food is really feeling it.
- Fun fact: Its black bandit mask reduces glare and enhances night vision during nocturnal foraging.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000033-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000033-MASTER-DYN.png` |
| `VF-000033-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000033-MASTER-BLOCK.png` |
| `VF-000033-LOOP` | looped dynamic animation, 1080 square | `export/VF-000033-LOOP.gif` |
| `VF-000033-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000033-CARD-EN.pdf` |
| `VF-000033-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000033-CARD-ID.pdf` |

## Look

- Background: `#D5CDFE` (soft lilac): A twilight dusk lavender-violet that evokes nocturnal woodland foraging and contrasts with the silver-grey coat.
- Palette: coat `#A6A09B`, mask `#171717`, trim `#FAFAF9`, dark `#57534D`, white `#FAFAF9`, eye `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000033 · Raccoon.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 026-035); facts from ADW, IUCN Red List and peer-reviewed literature.
