# 000184 · Scalloped Hammerhead

*Sphyrna lewini* · Voxel Fauna · status **Research**

> Written by `python _system/studio/scripts/vf.py overview 000184` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [ ] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **missing**
- [ ] Phase 3 · LOW preview approved by the owner
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Fish · Shark · IUCN Critically Endangered
- Length: 2.5–3.5 m
- Weight: 80–150 kg
- Lifespan: 20–30 yrs
- Pups: 15–30
- Home turf: Warm coastal waters and continental shelves worldwide; pups stay in shallow nurseries.
- On the menu: Fish, squid, octopus and rays, including stingrays pinned against the seabed.
- Fun fact: Its wide, flat head works like a metal detector, sensing the faint electric pulses of buried prey.
- Fun fact: Hundreds gather in schools by day around seamounts, then spread out to hunt alone at night.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000184-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000184-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000184-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000184-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000184-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#A9DCFE` (ocean cornflower): The cornflower of open ocean water; it sets off the body so the model stands out.
- Palette: body `#7E8A96`, belly `#F2F2EE`, fin `#5A6670`, eye `#1A1A1E`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000184 · Scalloped Hammerhead.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-12-06 (owner: create the fauna records for volume 2 (000102–000201): records and mds only, the model is prompted later).
- DRAFT FROM GENERAL KNOWLEDGE: every figure, the IUCN status and the taxonomy are NOT checked against sources. Sources 1 and 2 are lookup pages (search results) that were not opened; at the research step replace them with the species page and the assessment's DOI, verify every card fact, and fill conservation.assessed and trend.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). No Indonesian copy (i18n.id) yet: it comes with the preview, as for every item.
