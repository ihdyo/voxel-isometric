# 000041 · Japanese Macaque

*Macaca fuscata* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000041` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000041/000041 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Monkey family · IUCN Least Concern
- Body length: 47–60 cm
- Weight: 8–14 kg
- Lifespan: 25–30 yrs
- Pregnancy: 173 days
- Home turf: Warm evergreen forests up to snowy mountains on Japan's islands of Honshu, Shikoku and Kyushu.
- On the menu: Fruits, seeds, young leaves, buds, tree bark, fungi, insects and crabs.
- Fun fact: Called 'snow monkeys', they live farther north than any other monkey and soak in hot springs.
- Fun fact: Troops pass down learned cultural behaviors, such as washing sweet potatoes in seawater before eating them.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000041-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000041-MASTER-DYN.png` |
| `VF-000041-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000041-MASTER-BLOCK.png` |
| `VF-000041-LOOP` | looped dynamic animation, 1080 square | `export/VF-000041-LOOP.gif` |
| `VF-000041-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000041-CARD-EN.pdf` |
| `VF-000041-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000041-CARD-ID.pdf` |

## Look

- Background: `#FDC3CB` (soft rose): A soft cherry-blossom rose pink that echoes Japanese spring blossoms and complements the expressive red face.
- Palette: coat `#A6A09B`, face `#FF637E`, belly `#E7E5E4`, shade `#57534D`, white `#FAFAF9`, eye `#973C00`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000041 · Japanese Macaque.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 036-050); facts from ADW, IUCN Red List and peer-reviewed literature.
