# 000085 · Japan Giant Salamander

*Andrias japonicus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000085` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000085/000085 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Amphibian · Giant salamander · IUCN Vulnerable
- Length: 1–1.5 m
- Weight: 20–25 kg
- Lifespan: 50–80 yrs
- Clutch: 400–500
- Home turf: Cold, fast mountain streams and clear rivers of western Honshu, Shikoku and Kyushu, Japan.
- On the menu: Fish, frogs, crabs, crayfish, and aquatic insects ambushed at night.
- Fun fact: It breathes mostly through its wrinkly skin, soaking up oxygen from cold stream water.
- Fun fact: Known in Japan as osanshouo ('giant pepper fish') because its defensive skin secretion smells like Japanese pepper.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000085-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000085-MASTER-DYN.png` |
| `VF-000085-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000085-MASTER-BLOCK.png` |
| `VF-000085-LOOP` | looped dynamic animation, 1080 square | `export/VF-000085-LOOP.gif` |
| `VF-000085-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000085-CARD-EN.pdf` |
| `VF-000085-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000085-CARD-ID.pdf` |

## Look

- Background: `#9DE5D6` (soft mint): A cool mountain-stream teal that contrasts cleanly with the warm dark umber mottled skin.
- Palette: skin `#7B3306`, mottle `#292524`, fold `#44403B`, belly `#A6A09B`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000085 · Japan Giant Salamander.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000076 to 000100); facts compiled for Phase 1 Research.
- 2026-11-21: common name shortened from 'Japanese Giant Salamander' to fit the cards
