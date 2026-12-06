# 000199 · Red-kneed Tarantula

*Brachypelma hamorii* · Voxel Fauna · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000199` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Arachnid · Spider · IUCN Near Threatened
- Leg span: ~14 cm
- Weight: ~50 g
- Lifespan: 20–30 yrs
- Eyes: eight
- Home turf: Dry scrubland and forest edges of western Mexico, living in burrows.
- On the menu: Crickets, beetles and other insects, plus the odd lizard or small mouse.
- Fun fact: When upset it flicks tiny barbed hairs from its abdomen into a predator's eyes and nose.
- Fun fact: A female can live 25 years or more, far longer than the males, which live about a decade.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000199-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000199-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000199-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000199-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000199-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#FBC9A4` (desert apricot): The apricot of desert sand at dusk; it sets off the body so the model stands out.
- Palette: body `#3A2A24`, knee `#E0662A`, hair `#B0603A`, eye `#1A1412`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000199 · Red-kneed Tarantula.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the fauna records for volume 2 (000102–000201): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
- Status recalled for the older name Brachypelma smithi (NT); check how the Red List treats B. hamorii.
