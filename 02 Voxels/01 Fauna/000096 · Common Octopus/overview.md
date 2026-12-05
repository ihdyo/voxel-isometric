# 000096 · Common Octopus

*Octopus vulgaris* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000096` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000096/000096 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mollusc · Octopus family · IUCN Least Concern
- Span: 0.6–1 m
- Weight: 1–3 kg
- Lifespan: 1–2 yrs
- Eggs: 100,000+
- Home turf: Rocky reefs, seagrass beds and sandy seafloors in warm and mild oceans worldwide.
- On the menu: Crabs, lobsters, clams, scallops, snails, and small benthic fish.
- Fun fact: Has three hearts, blue copper-based blood, and roughly two-thirds of its neurons distributed inside its eight arms.
- Fun fact: It can match the colour and bumpy texture of a rock in under a second.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000096-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000096-MASTER-DYN.png` |
| `VF-000096-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000096-MASTER-BLOCK.png` |
| `VF-000096-LOOP` | looped dynamic animation, 1080 square | `export/VF-000096-LOOP.gif` |
| `VF-000096-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000096-CARD-EN.pdf` |
| `VF-000096-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000096-CARD-ID.pdf` |

## Look

- Background: `#E2C7FB` (soft lilac): A soft twilight lavender-purple that complements the warm coral-terracotta skin and pale suction cups.
- Palette: skin `#EC003F`, shade `#A50036`, sucker `#FFCCD3`, iris `#FFD230`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000096 · Common Octopus.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
