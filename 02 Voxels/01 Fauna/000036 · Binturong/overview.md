# 000036 · Binturong

*Arctictis binturong* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000036` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000036/000036 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Civet family · IUCN Vulnerable
- Body length: 61–96 cm
- Weight: 9–20 kg
- Lifespan: 15–20 yrs
- Pregnancy: 90–92 days
- Home turf: Dense tropical rainforests across mainland Southeast Asia, Sumatra, Java, Borneo and Palawan.
- On the menu: Strangler figs, wild fruits, shoots, leaves, insects, birds, eggs and small forest mammals.
- Fun fact: Scent glands under its tail release a compound (2-AP) that smells remarkably like warm buttered popcorn.
- Fun fact: One of only two meat-eaters with a gripping tail strong enough to hold its whole weight.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000036-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000036-MASTER-DYN.png` |
| `VF-000036-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000036-MASTER-BLOCK.png` |
| `VF-000036-LOOP` | looped dynamic animation, 1080 square | `export/VF-000036-LOOP.gif` |
| `VF-000036-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000036-CARD-EN.pdf` |
| `VF-000036-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000036-CARD-ID.pdf` |

## Look

- Background: `#ADE4C0` (soft leaf green): A deep tropical canopy green evoking Southeast Asian rainforests and contrasting with the shaggy charcoal coat.
- Palette: coat `#292524`, frost `#A6A09B`, ear `#F5F5F4`, muzzle `#79716B`, white `#FAFAF9`, eye `#BB4D00`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000036 · Binturong.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
