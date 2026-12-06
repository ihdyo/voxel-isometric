# 000245 · Golden Barrel Cactus

*Echinocactus grusonii* · Voxel Flora · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000245` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Flora · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Cactus · Cactus family · IUCN Critically Endangered
- Height: 0.5–1 m
- Lifespan: 30+ yrs
- Ribs: ~35
- Blooms: summer
- Home turf: Rocky slopes of central Mexico; widely grown in gardens, rare in the wild.
- On the menu: Full sun and dry, gritty soil; it can go for months without water.
- Fun fact: It is common in gardens everywhere, yet its wild home in Mexico is almost gone.
- Fun fact: Its round body is covered in golden spines that protect it from sun and thirsty animals.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000245-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000245-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000245-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000245-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000245-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#B5D8FE` (cornflower): The cornflower is the complement of the body colour, so the model pops against it.
- Palette: body `#6AA03A`, spine `#F2C230`, wool `#F5ECC8`, dark `#3E6A2E`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000245 · Golden Barrel Cactus.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the flora records for volume 1 (000202–000300, with the Saguaro 000101): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
- Status recalled for wild plants; check the assessment. Common in cultivation.
