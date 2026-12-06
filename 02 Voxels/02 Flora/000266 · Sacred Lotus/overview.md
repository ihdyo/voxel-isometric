# 000266 · Sacred Lotus

*Nelumbo nucifera* · Voxel Flora · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000266` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Flora · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Aquatic · Lotus family · IUCN Least Concern
- Height: 1–1.5 m
- Lifespan: perennial
- Seeds: 1000+ yrs
- Leaves: float
- Home turf: Ponds, lakes and slow rivers of Asia and northern Australia; grown in garden ponds worldwide.
- On the menu: Full sun, still shallow water and mud; its roots, called rhizomes, grow in the mud.
- Fun fact: Its leaves are so water-repellent that drops roll off like beads, a trick called the lotus effect.
- Fun fact: In India and Asia, the lotus is a symbol of purity: it blooms clean from muddy water.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000266-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000266-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000266-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000266-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000266-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#DBCAFD` (lavender): The lavender is the complement of the leaf colour, so the model pops against it.
- Palette: leaf `#5AAA6A`, bloom `#F2A0C0`, centre `#F2C82A`, stem `#8AB06A`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000266 · Sacred Lotus.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the flora records for volume 1 (000202–000300, with the Saguaro 000101): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
- Status recalled from memory; check the Red List.
