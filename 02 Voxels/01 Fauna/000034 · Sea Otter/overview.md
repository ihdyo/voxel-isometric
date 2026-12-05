# 000034 · Sea Otter

*Enhydra lutris* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000034` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000034/000034 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Weasel family · IUCN Endangered
- Total length: 1–1.5 m
- Weight: 14–45 kg
- Lifespan: 15–20 yrs
- Pregnancy: 6–8 months
- Home turf: Shallow coastal kelp forests and rocky reefs along the northern Pacific Ocean.
- On the menu: Sea urchins, clams, mussels, crabs and sea stars, cracked open on its chest with a stone.
- Fun fact: It has the densest fur of any animal, about 150,000 hairs per square centimetre. No blubber needed!
- Fun fact: Sea otters wrap themselves in kelp fronds while sleeping at sea so they do not drift away.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000034-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000034-MASTER-DYN.png` |
| `VF-000034-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000034-MASTER-BLOCK.png` |
| `VF-000034-LOOP` | looped dynamic animation, 1080 square | `export/VF-000034-LOOP.gif` |
| `VF-000034-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000034-CARD-EN.pdf` |
| `VF-000034-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000034-CARD-ID.pdf` |

## Look

- Background: `#9DE5D6` (soft mint): A cool North Pacific kelp-forest teal that evokes coastal waters and complements the warm chocolate-brown fur.
- Palette: coat `#7B3306`, head `#E7E5E4`, paw `#171717`, nose `#171717`, white `#FAFAF9`, eye `#1C1917`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000034 · Sea Otter.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 026-035); facts from ADW, IUCN Red List and peer-reviewed literature.
