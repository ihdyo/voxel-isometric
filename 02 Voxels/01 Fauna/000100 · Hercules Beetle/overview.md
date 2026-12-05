# 000100 · Hercules Beetle

*Dynastes hercules* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000100` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000100/000100 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Insect · Scarab beetle family · IUCN Not Evaluated
- Length: 5–17 cm
- Weight: 30–100 g
- Lifespan: 1–2 yrs
- Eggs: 50–100
- Home turf: Humid rainforests from southern Mexico through Central America to Bolivia and Brazil.
- On the menu: Decaying wood as larvae; fermenting fallen tropical fruit and tree sap as adults.
- Fun fact: A male's head horn can be longer than its body. It uses it like pincers to flip rivals off branches.
- Fun fact: Its wing cases turn from olive-yellow in dry air to black when it's humid, thanks to tiny structures.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000100-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000100-MASTER-DYN.png` |
| `VF-000100-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000100-MASTER-BLOCK.png` |
| `VF-000100-LOOP` | looped dynamic animation, 1080 square | `export/VF-000100-LOOP.gif` |
| `VF-000100-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000100-CARD-EN.pdf` |
| `VF-000100-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000100-CARD-ID.pdf` |

## Look

- Background: `#CADEA8` (soft pastel): A fresh canopy-leaf lime that harmonizes with the olive-lime wing covers while contrasting with the glossy black horn.
- Palette: elytra `#7CCF00`, spot `#171717`, thorax `#171717`, horn `#262626`, leg `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000100 · Hercules Beetle.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
