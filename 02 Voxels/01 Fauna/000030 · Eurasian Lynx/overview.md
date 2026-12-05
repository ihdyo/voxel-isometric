# 000030 · Eurasian Lynx

*Lynx lynx* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000030` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000030/000030 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Cat family · IUCN Least Concern
- Body length: 0.8–1.3 m
- Weight: 18–30 kg
- Lifespan: 14–17 yrs
- Pregnancy: 67–74 days
- Home turf: Taiga, mountain woodlands and rocky scrub across Europe, Siberia and Central Asia.
- On the menu: Roe deer, chamois, mountain hares, grouse and even foxes, stalked quietly through cover.
- Fun fact: Its long black ear tufts act like sensitive antennae, channeling faint forest sounds into its ears.
- Fun fact: Oversized winter paws grow thick fur between the toes, spreading its weight like built-in snowshoes.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000030-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000030-MASTER-DYN.png` |
| `VF-000030-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000030-MASTER-BLOCK.png` |
| `VF-000030-LOOP` | looped dynamic animation, 1080 square | `export/VF-000030-LOOP.gif` |
| `VF-000030-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000030-CARD-EN.pdf` |
| `VF-000030-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000030-CARD-ID.pdf` |

## Look

- Background: `#B1BEF2` (soft lavender): A cool boreal twilight periwinkle that contrasts warmly with the reddish-grey coat and black ear tufts.
- Palette: coat `#D6D3D1`, tuft `#171717`, ruff `#F5F5F4`, spot `#79716B`, white `#FAFAF9`, eye `#FFB900`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000030 · Eurasian Lynx.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 026-035); facts from ADW, IUCN Red List and peer-reviewed literature.
