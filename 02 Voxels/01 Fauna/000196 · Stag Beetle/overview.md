# 000196 · Stag Beetle

*Lucanus cervus* · Voxel Fauna · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000196` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Insect · Beetle · IUCN Near Threatened
- Male: ~7 cm
- Female: ~5 cm
- Larva: 3–7 yrs
- Adult: weeks
- Home turf: Old oak woods, parks and gardens with rotting wood, across Europe.
- On the menu: Adults sip tree sap and ripe fruit; the grubs eat rotting wood underground.
- Fun fact: The male's huge 'antlers' are jaws he uses to wrestle rivals off a branch, not to bite.
- Fun fact: It spends 3–7 years as a grub in rotting wood, but only a few weeks as a flying adult.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000196-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000196-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000196-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000196-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000196-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#BDE1B1` (woodland leaf green): The leaf green of woodland shade; it sets off the body so the model stands out.
- Palette: body `#4A2E22`, jaw `#7A3E22`, leg `#3A2418`, shine `#8A5A3C`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000196 · Stag Beetle.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the fauna records for volume 2 (000102–000201): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
- The NT status comes from memory of the European Red List of saproxylic beetles; a global IUCN assessment may not exist: check.
