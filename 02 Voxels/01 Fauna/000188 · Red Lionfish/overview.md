# 000188 · Red Lionfish

*Pterois volitans* · Voxel Fauna · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000188` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Fish · Scorpionfish · IUCN Least Concern
- Length: 30–38 cm
- Weight: up to 1 kg
- Lifespan: 10–15 yrs
- Venom: in spines
- Home turf: Coral reefs and rocky shores of the Indo-Pacific; invasive in the Caribbean and Atlantic.
- On the menu: Small fish and shrimp, herded into a corner with its fanned fins, then swallowed whole.
- Fun fact: Its fan-like fins carry venomous spines for defence, so most predators leave it alone.
- Fun fact: Outside its home range it is an invasive pest that eats native reef fish faster than they can breed.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000188-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000188-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000188-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000188-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000188-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#98E4E4` (reef aqua): The aqua of shallow reef water; it sets off the body so the model stands out.
- Palette: body `#B5482F`, stripe `#F2E3CE`, fin `#8A3A2A`, eye `#1A1A1E`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000188 · Red Lionfish.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the fauna records for volume 2 (000102–000201): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
