# 000028 · Jaguar

*Panthera onca* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000028` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000028/000028 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Cat family · IUCN Near Threatened
- Body length: 1.1–1.85 m
- Weight: 36–158 kg
- Lifespan: 12–15 yrs
- Pregnancy: 93–105 days
- Home turf: Rainforests, flooded wetlands, mangroves and dry forests from Mexico to northern Argentina.
- On the menu: Capybaras, peccaries, caimans, turtles and fish. A bite strong enough to crack a shell!
- Fun fact: The largest cat in the Americas, possessing the strongest bite force relative to body size of any felid.
- Fun fact: Unlike most cats, jaguars love water and routinely swim across wide rivers to hunt caimans and turtles.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000028-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000028-MASTER-DYN.png` |
| `VF-000028-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000028-MASTER-BLOCK.png` |
| `VF-000028-LOOP` | looped dynamic animation, 1080 square | `export/VF-000028-LOOP.gif` |
| `VF-000028-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000028-CARD-EN.pdf` |
| `VF-000028-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000028-CARD-ID.pdf` |

## Look

- Background: `#F4CC9E` (soft sand): A rich tropical terracotta-orange evoking dappled rainforest canopy light and complementing the golden-orange rosette coat.
- Palette: coat `#FFB900`, rosette `#171717`, belly `#FFFBEB`, muzzle `#FEE685`, white `#FAFAF9`, eye `#FE9A00`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000028 · Jaguar.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 026-035); facts from ADW, IUCN Red List and peer-reviewed literature.
