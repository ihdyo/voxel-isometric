# 000074 · N. Island Brown Kiwi

*Apteryx mantelli* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000074` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000074/000074 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Kiwi family · IUCN Vulnerable
- Length: 35–45 cm
- Weight: 1.4–4 kg
- Lifespan: 25–50 yrs
- Egg: ~20% body
- Home turf: Native forests, scrub and even pine plantations of New Zealand's North Island.
- On the menu: Earthworms, beetle larvae, cicadas, spiders and fallen berries sniffed out underground.
- Fun fact: The only bird with nostrils at the tip of its beak, to sniff out earthworms underground!
- Fun fact: Its egg is one of the biggest for any bird's size, up to 20% of the mother's weight.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000074-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000074-MASTER-DYN.png` |
| `VF-000074-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000074-MASTER-BLOCK.png` |
| `VF-000074-LOOP` | looped dynamic animation, 1080 square | `export/VF-000074-LOOP.gif` |
| `VF-000074-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000074-CARD-EN.pdf` |
| `VF-000074-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000074-CARD-ID.pdf` |

## Look

- Background: `#CADEA8` (soft lime green): A fresh New-Zealand-fern lime pastel that complements its warm streaked chestnut-brown plumage and ivory bill.
- Palette: plumage `#7B3306`, shade `#44403B`, beak `#FEF3C6`, leg `#79716B`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000074 · N. Island Brown Kiwi.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
- 2026-11-21: common name shortened from 'North Island Brown Kiwi' to fit the cards
