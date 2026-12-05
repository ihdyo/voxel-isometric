# 000060 · Giant Anteater

*Myrmecophaga tridactyla* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000060` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000060/000060 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Anteater family · IUCN Vulnerable
- Length: 1.8–2.4 m
- Weight: 18–41 kg
- Lifespan: 14–16 yrs
- Tongue: 60 cm long
- Home turf: Grasslands, savannas, wetlands and tropical forests of Central and South America.
- On the menu: Up to 30,000 ants and termites a day, lapped up 150 times a minute by a 60 cm sticky tongue.
- Fun fact: Completely toothless—it crushes insects against hard ridges on the roof of its mouth and muscular stomach.
- Fun fact: It walks on its knuckles, tucking its huge front claws in so they stay sharp for termite mounds.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000060-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000060-MASTER-DYN.png` |
| `VF-000060-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000060-MASTER-BLOCK.png` |
| `VF-000060-LOOP` | looped dynamic animation, 1080 square | `export/VF-000060-LOOP.gif` |
| `VF-000060-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000060-CARD-EN.pdf` |
| `VF-000060-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000060-CARD-ID.pdf` |

## Look

- Background: `#E3D59C` (soft straw): A warm savanna-ochre amber that sets off its striking black-and-white shoulder stripe and huge plumed tail.
- Palette: coat `#57534D`, stripe `#171717`, trim `#F5F5F4`, tail `#44403B`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000060 · Giant Anteater.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
