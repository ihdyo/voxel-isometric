# 000056 · Common Wombat

*Vombatus ursinus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000056` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000056/000056 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Wombat family · IUCN Least Concern
- Length: 0.85–1.15 m
- Weight: 22–39 kg
- Lifespan: 15–20 yrs
- Top speed: 40 km/h
- Home turf: Eucalyptus forests, coastal heath and cool mountain woods of south-east Australia and Tasmania.
- On the menu: Tough native tussock grasses, sedges, roots and bark grazed at night.
- Fun fact: The only animal known to make cube-shaped poo, so its droppings don't roll away!
- Fun fact: Its rump is a shield of thick cartilage. In danger, it plugs its burrow with its bottom.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000056-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000056-MASTER-DYN.png` |
| `VF-000056-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000056-MASTER-BLOCK.png` |
| `VF-000056-LOOP` | looped dynamic animation, 1080 square | `export/VF-000056-LOOP.gif` |
| `VF-000056-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000056-CARD-EN.pdf` |
| `VF-000056-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000056-CARD-ID.pdf` |

## Look

- Background: `#CADEA8` (soft lime green): A fresh eucalyptus-meadow lime pastel that contrasts nicely with its stout earthy-brown fur.
- Palette: coat `#57534D`, shade `#44403B`, nose `#171717`, ear `#FEE685`, white `#FAFAF9`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000056 · Common Wombat.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
