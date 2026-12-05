# 000032 · Arctic Fox

*Vulpes lagopus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000032` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000032/000032 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Dog family · IUCN Least Concern
- Body length: 46–68 cm
- Weight: 3–8 kg
- Lifespan: 3–6 yrs
- Pregnancy: 52 days
- Home turf: Treeless Arctic tundra, coastal sea ice and alpine fells around the top of the world.
- On the menu: Lemmings, voles, seabirds, eggs, berries and leftovers from polar bear kills.
- Fun fact: Its coat changes color with the seasons—pure snow-white in winter and charcoal-brown in summer.
- Fun fact: It can endure temperatures down to −70 °C without shivering thanks to the warmest fur of any mammal.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000032-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000032-MASTER-DYN.png` |
| `VF-000032-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000032-MASTER-BLOCK.png` |
| `VF-000032-LOOP` | looped dynamic animation, 1080 square | `export/VF-000032-LOOP.gif` |
| `VF-000032-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000032-CARD-EN.pdf` |
| `VF-000032-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000032-CARD-ID.pdf` |

## Look

- Background: `#98E3EB` (soft teal): An icy polar-cyan pastel that frames the snow-white winter coat cleanly without washing it out.
- Palette: coat `#FAFAF9`, shade `#E2E8F0`, nose `#171717`, pad `#D6D3D1`, white `#DFF2FE`, eye `#FE9A00`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000032 · Arctic Fox.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 026-035); facts from ADW, IUCN Red List and peer-reviewed literature.
