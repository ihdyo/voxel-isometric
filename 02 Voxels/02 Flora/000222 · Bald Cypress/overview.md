# 000222 · Bald Cypress

*Taxodium distichum* · Voxel Flora · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000222` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Flora · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Tree · Cypress family · IUCN Least Concern
- Height: 25–40 m
- Lifespan: 600+ yrs
- Needles: drop
- Knees: root knobs
- Home turf: Swamps and riverbanks of the south-eastern United States, with its feet in water.
- On the menu: Sun and wet, swampy soil; it grows happily with its roots underwater.
- Fun fact: It grows 'knees', little knobs of root that poke above the water, and may help it breathe.
- Fun fact: Unlike most conifers, it sheds its needles each autumn, after turning rusty orange.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000222-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000222-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000222-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000222-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000222-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#F1C3EC` (orchid): The orchid is the complement of the leaf colour, so the model pops against it.
- Palette: leaf `#6A9A4A`, trunk `#8A6A50`, knee `#6A5240`, rust `#C9703A`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000222 · Bald Cypress.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the flora records for volume 1 (000202–000300, with the Saguaro 000101): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
