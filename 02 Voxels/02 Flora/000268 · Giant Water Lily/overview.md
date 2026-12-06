# 000268 · Giant Water Lily

*Victoria amazonica* · Voxel Flora · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000268` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Flora · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Aquatic · Water lily family · IUCN Not Evaluated
- Pad: to 3 m
- Holds: ~45 kg
- Bloom: 2 nights
- Home: Amazon
- Home turf: Still backwaters, lakes and floodplain pools of the Amazon basin.
- On the menu: Full sun and warm, still, nutrient-rich water; it grows huge in a single season.
- Fun fact: Its round pads can grow up to 3 metres across, and strong ones hold a child on top.
- Fun fact: Its flower opens white on the first night and turns pink on the second, warm inside to attract beetles.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000268-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000268-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000268-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000268-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000268-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#FEC3C6` (rose pink): The rose pink is the complement of the pad colour, so the model pops against it.
- Palette: pad `#4F9A5A`, rim `#8A3A4A`, bloom `#F7D5E0`, rib `#A83A4A`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000268 · Giant Water Lily.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the flora records for volume 1 (000202–000300, with the Saguaro 000101): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
