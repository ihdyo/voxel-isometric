# 000042 · Proboscis Monkey

*Nasalis larvatus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000042` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000042/000042 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Monkey family · IUCN Endangered
- Body length: 53–76 cm
- Weight: 7–24 kg
- Lifespan: 15–20 yrs
- Pregnancy: 166 days
- Home turf: Mangroves, peat swamps and riverside forests on Borneo, never far from the water.
- On the menu: Young mangrove leaves, unripe fruit and seeds, digested in a stomach with several chambers.
- Fun fact: Adult males grow a fleshy nose over 10 cm long that amplifies honking calls to attract mates and warn rivals.
- Fun fact: A top swimmer among primates, with webbed toes. It belly-flops into rivers from 15 m up!

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000042-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000042-MASTER-DYN.png` |
| `VF-000042-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000042-MASTER-BLOCK.png` |
| `VF-000042-LOOP` | looped dynamic animation, 1080 square | `export/VF-000042-LOOP.gif` |
| `VF-000042-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000042-CARD-EN.pdf` |
| `VF-000042-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000042-CARD-ID.pdf` |

## Look

- Background: `#9DE5D6` (soft mint): A lush Bornean mangrove-river teal that sets off the cinnamon-orange coat, white tail and fleshy pink nose.
- Palette: coat `#FF6900`, face `#FFA1AD`, pants `#E7E5E4`, belly `#FEF3C6`, white `#FAFAF9`, eye `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000042 · Proboscis Monkey.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
