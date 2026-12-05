# 000068 · Common Kingfisher

*Alcedo atthis* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000068` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000068/000068 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Kingfisher family · IUCN Least Concern
- Length: 16–17 cm
- Wingspan: 24–26 cm
- Weight: 34–46 g
- Lifespan: 6–15 yrs
- Home turf: Clear, slow rivers, streams, canals and reedy lakes across Europe, Asia and North Africa.
- On the menu: Minnows, sticklebacks and aquatic insects caught in lightning-fast headfirst plunges.
- Fun fact: Its turquoise feathers hold no blue pigment. Tiny structures scatter light to make the colour!
- Fun fact: Its streamlined beak inspired the nose cone of Japan's Shinkansen bullet train to eliminate tunnel sonic booms.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000068-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000068-MASTER-DYN.png` |
| `VF-000068-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000068-MASTER-BLOCK.png` |
| `VF-000068-LOOP` | looped dynamic animation, 1080 square | `export/VF-000068-LOOP.gif` |
| `VF-000068-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000068-CARD-EN.pdf` |
| `VF-000068-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000068-CARD-ID.pdf` |

## Look

- Background: `#9EE5D5` (soft mint): A tranquil river-bank teal that harmonizes with its dazzling electric-blue back and warm copper belly.
- Palette: back `#00B8DB`, belly `#FF6900`, throat `#FAFAF9`, beak `#171717`, foot `#FB2C36`, eye `#0A0A0A`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000068 · Common Kingfisher.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
