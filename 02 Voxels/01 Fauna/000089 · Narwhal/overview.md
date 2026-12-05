# 000089 · Narwhal

*Monodon monoceros* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000089` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000089/000089 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Mammal · Narwhal family · IUCN Least Concern
- Length: 4–5 m
- Weight: 0.8–1.6 t
- Lifespan: 50 yrs
- Pregnancy: 14–15 mo
- Home turf: Cold Arctic waters, fjords, and pack-ice leads around Canada, Greenland, Norway, and Russia.
- On the menu: Greenland halibut, Arctic cod, squid, and shrimp caught during deep winter dives.
- Fun fact: Its spiral 'horn' is really a long upper tooth with up to 10 million nerve endings.
- Fun fact: Regularly dives deeper than 1,500 metres beneath dense Arctic sea ice to feed on deep-water halibut.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000089-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000089-MASTER-DYN.png` |
| `VF-000089-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000089-MASTER-BLOCK.png` |
| `VF-000089-LOOP` | looped dynamic animation, 1080 square | `export/VF-000089-LOOP.gif` |
| `VF-000089-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000089-CARD-EN.pdf` |
| `VF-000089-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000089-CARD-ID.pdf` |

## Look

- Background: `#98E3EC` (soft aqua): A glacial Arctic cyan-aqua that mirrors icy fjords while highlighting the ivory spiral tusk.
- Palette: skin `#90A1B9`, mottle `#314158`, belly `#F5F5F4`, tusk `#FEF3C6`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000089 · Narwhal.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
