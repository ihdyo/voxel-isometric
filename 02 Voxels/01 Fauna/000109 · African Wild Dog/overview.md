# 000109 · African Wild Dog

*Lycaon pictus* · Voxel Fauna · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000109` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Dog family · IUCN Endangered
- Length: 0.9–1.5 m
- Weight: 18–36 kg
- Lifespan: 10–12 yrs
- Hunts: in packs
- Home turf: Open savannas and light woodland of sub-Saharan Africa, mostly in the south and east.
- On the menu: Meat: antelope such as impala, run down by the whole pack.
- Fun fact: It wins about 8 of every 10 hunts, one of the best hit rates of any big predator.
- Fun fact: Every dog's coat is a one-off mix of black, tan and white blotches, so no two look alike.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000109-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000109-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000109-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000109-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000109-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#9EDFFA` (sky blue): The sky blue is the complement of the coat colour, so the model pops against it.
- Palette: coat `#C69A4A`, patch `#2B2119`, light `#F5EBD6`, eye `#3A2A1A`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000109 · African Wild Dog.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the fauna records for volume 2 (000102–000201): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
