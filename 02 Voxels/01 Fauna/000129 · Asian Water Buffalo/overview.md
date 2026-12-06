# 000129 · Asian Water Buffalo

*Bubalus arnee* · Voxel Fauna · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000129` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Cattle family · IUCN Endangered
- Length: 2.4–3 m
- Weight: 0.7–1.2 t
- Horns: up to 2 m
- Wallows: daily
- Home turf: Wet grasslands, marshes and river plains of South and Southeast Asia.
- On the menu: Grasses, reeds and water plants, grazed in shallow water.
- Fun fact: It loves to wallow in mud and water, which cools it down and keeps biting flies off.
- Fun fact: Its swept-back horns are the longest of any living cattle, up to about two metres across.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000129-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000129-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000129-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000129-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000129-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#9EE5D4` (wetland aqua): The aqua of wetland shallows; it sets off the hide so the model stands out.
- Palette: hide `#4A4540`, horn `#CFC4AE`, light `#B8AFA2`, dark `#1F1B18`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000129 · Asian Water Buffalo.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the fauna records for volume 2 (000102–000201): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
- Taxonomy: the wild water buffalo is Bubalus arnee (EN); the domestic form is often listed as Bubalus bubalis. Check which name the research uses before the card is printed.
