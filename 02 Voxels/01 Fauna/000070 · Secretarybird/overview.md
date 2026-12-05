# 000070 · Secretarybird

*Sagittarius serpentarius* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000070` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000070/000070 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Secretarybird family · IUCN Endangered
- Height: 1.2–1.5 m
- Wingspan: 1.9–2.1 m
- Weight: 3.3–4.3 kg
- Kick: 5× weight
- Home turf: Open grasslands, savannas and shrublands across sub-Saharan Africa.
- On the menu: Snakes (even cobras), locusts, lizards, rodents and frogs, stamped on with fast kicks.
- Fun fact: It hunts on foot, kicking with five times its body weight in just 15 milliseconds!
- Fun fact: Its name may come from its crest of quill-like feathers, like old clerks' pens behind the ear.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000070-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000070-MASTER-DYN.png` |
| `VF-000070-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000070-MASTER-BLOCK.png` |
| `VF-000070-LOOP` | looped dynamic animation, 1080 square | `export/VF-000070-LOOP.gif` |
| `VF-000070-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000070-CARD-EN.pdf` |
| `VF-000070-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000070-CARD-ID.pdf` |

## Look

- Background: `#D6C890` (soft straw): A warm golden-savanna amber that echoes the tall African grass it patrols on its stilt-like legs.
- Palette: plumage `#D6D3D1`, legging `#171717`, face `#FF6900`, crest `#292524`, leg `#FFCCD3`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000070 · Secretarybird.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
