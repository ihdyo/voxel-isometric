# 000046 · Malayan Tapir

*Tapirus indicus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000046` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000046/000046 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Tapir family · IUCN Endangered
- Body length: 1.8–2.5 m
- Weight: 250–320 kg
- Lifespan: 25–30 yrs
- Pregnancy: ~13 months
- Home turf: Lowland and hill rainforests of Sumatra, Peninsular Malaysia, southern Thailand and Myanmar.
- On the menu: Shoots, leaves, twigs, water plants and fallen fruit, grabbed with its bendy, trunk-like snout.
- Fun fact: Its black-and-white coat looks bold by day, but in moonlit shadows it breaks up its outline.
- Fun fact: The biggest of the four tapirs and the only one in Asia. Its cousins are horses and rhinos.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000046-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000046-MASTER-DYN.png` |
| `VF-000046-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000046-MASTER-BLOCK.png` |
| `VF-000046-LOOP` | looped dynamic animation, 1080 square | `export/VF-000046-LOOP.gif` |
| `VF-000046-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000046-CARD-EN.pdf` |
| `VF-000046-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000046-CARD-ID.pdf` |

## Look

- Background: `#9DE5D6` (soft mint): A soft misty rainforest seafoam teal that frames the bold black-and-white saddle pattern cleanly.
- Palette: dark `#171717`, saddle `#FAFAF9`, ear `#FAFAF9`, nail `#E7E5E4`, white `#FAFAF9`, eye `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000046 · Malayan Tapir.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
