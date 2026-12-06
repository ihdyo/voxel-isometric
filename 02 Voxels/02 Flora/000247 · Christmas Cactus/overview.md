# 000247 · Christmas Cactus

*Schlumbergera truncata* · Voxel Flora · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000247` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Flora · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Cactus · Cactus family · IUCN Not Evaluated
- Height: 20–40 cm
- Lifespan: 20+ yrs
- Blooms: winter
- Home: Brazil
- Home turf: Humid cloud forests of south-eastern Brazil, growing on trees and rocks.
- On the menu: Bright indirect light and moist air; it is a forest cactus, not a desert one.
- Fun fact: It's a rainforest cactus that grows on trees, so it likes shade and humidity, not sun and sand.
- Fun fact: It blooms in winter when nights get long, giving bright pink and red flowers around the holidays.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000247-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000247-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000247-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000247-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000247-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#DFD69D` (butter yellow): The butter yellow is the complement of the segment colour, so the model pops against it.
- Palette: segment `#4F9A5A`, bloom `#E83A8A`, stem `#7AB05A`, centre `#F5E0A0`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000247 · Christmas Cactus.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the flora records for volume 1 (000202–000300, with the Saguaro 000101): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
- Status not recalled with confidence: check the Red List.
