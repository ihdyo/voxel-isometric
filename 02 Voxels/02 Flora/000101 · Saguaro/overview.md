# 000101 · Saguaro

*Carnegiea gigantea* · Voxel Flora · status **Preview**

> Written by `python _system/studio/scripts/vf.py overview 000101` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [ ] Phase 3 · LOW preview approved by the owner · sheet `_system/cache/preview/000101/000101 · preview sheet.png`
- [ ] Phase 4 · Export package: 0 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Flora · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Cactus · Cactus family · IUCN Least Concern
- Height: ~12 m
- Lifespan: 150+ yrs
- First arm: 60–75 yrs
- Bloom lasts: 18–24 h
- Home turf: Rocky slopes and flats of the Sonoran Desert, in Arizona and Mexico.
- On the menu: Sunshine and rare rain: it drinks deep and stores it in its pleated trunk.
- Fun fact: It grows its first arm at 60–75 years old. Slow and steady wins the desert!
- Fun fact: Its white flowers open at night for about a day. Bats do the pollinating!

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000101-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000101-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | not built yet |
| `VF-000101-LOOP` | looped dynamic animation, 1080 square | not built yet |
| `VF-000101-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | not built yet |
| `VF-000101-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | not built yet |

## Look

- Background: `#FCC8A6` (desert-dusk apricot): The warm apricot of a Sonoran Desert sunset, the complement of the cactus green, so the green pops.
- Palette: green `#3F8F4F`, dark `#2A6A3B`, bloom `#FAFAF9`, gold `#FACC15`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000101 · Saguaro.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- First example plant, 2026-12-05 (owner: 'generate the one voxel flora for example'): the first item of the Flora category.
- IUCN status LC (2013, decreasing) comes from secondary sources (Flora of the World, The Ferns, CNPS); the IUCN page was not read: check iucnredlist.org and replace source 4 with the assessment's DOI before publishing (project rule: status from the IUCN assessment).
- The age of the first arm varies by NPS page (50-70, 60-75, 70-90 years; up to 100 in drier areas): the card says 60-75 years, the NPS page's 'normally'; see docs/animal-info.md.
- No reference photographs downloaded: downloads need the owner's OK of the batch (CLAUDE.md). Proportions were modelled from the well-known shape (a thick ribbed trunk, upturned arms), so `vf.py check --strict` reports the missing photographs.
