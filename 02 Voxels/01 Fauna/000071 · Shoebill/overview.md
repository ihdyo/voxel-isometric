# 000071 · Shoebill

*Balaeniceps rex* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000071` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000071/000071 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Shoebill family · IUCN Vulnerable
- Height: 1.1–1.4 m
- Wingspan: 2.3–2.6 m
- Weight: 4–7 kg
- Bill: to 24 cm
- Home turf: Vast freshwater papyrus swamps and marshes of East-Central Africa.
- On the menu: Lungfish, bichirs, tilapia, water snakes and baby crocodiles ambushed in shallow swamp water.
- Fun fact: It stands still as a statue for hours, then lunges to snap up a lungfish with its huge bill.
- Fun fact: Instead of singing, it greets its mate by clattering its bill like a machine gun.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000071-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000071-MASTER-DYN.png` |
| `VF-000071-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000071-MASTER-BLOCK.png` |
| `VF-000071-LOOP` | looped dynamic animation, 1080 square | `export/VF-000071-LOOP.gif` |
| `VF-000071-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000071-CARD-EN.pdf` |
| `VF-000071-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000071-CARD-ID.pdf` |

## Look

- Background: `#B5D8FE` (soft periwinkle): A misty papyrus-swamp periwinkle blue that sets off its slate-blue feathers and huge clog-shaped bill.
- Palette: plumage `#62748E`, bill `#FEE685`, leg `#171717`, iris `#FFDF20`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000071 · Shoebill.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
