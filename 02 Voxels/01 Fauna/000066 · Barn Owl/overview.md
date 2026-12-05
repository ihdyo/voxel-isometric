# 000066 · Barn Owl

*Tyto alba* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000066` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000066/000066 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Barn owl family · IUCN Least Concern
- Length: 33–39 cm
- Wingspan: 80–95 cm
- Weight: 290–460 g
- Lifespan: 4–10 yrs
- Home turf: Open farmlands, grasslands, forest edges, barns and palm plantations worldwide.
- On the menu: Mice, voles, rats and shrews hunted in total darkness by sound alone.
- Fun fact: Its heart-shaped face works like a dish, steering faint rustles to its lopsided ears.
- Fun fact: It can pinpoint and catch a mouse hidden completely under snow or grass in pitch darkness.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000066-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000066-MASTER-DYN.png` |
| `VF-000066-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000066-MASTER-BLOCK.png` |
| `VF-000066-LOOP` | looped dynamic animation, 1080 square | `export/VF-000066-LOOP.gif` |
| `VF-000066-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000066-CARD-EN.pdf` |
| `VF-000066-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000066-CARD-ID.pdf` |

## Look

- Background: `#C7D2FD` (soft lavender): A soft moonlit-indigo backdrop that makes its heart-shaped white face and golden-buff back shine.
- Palette: face `#FAFAF9`, back `#FFD230`, speckle `#79716B`, beak `#FEF3C6`, eye `#171717`, plumage `#D9A55B`, bar `#8B8178`, iris `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000066 · Barn Owl.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
