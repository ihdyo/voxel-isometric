# 000064 · Bald Eagle

*Haliaeetus leucocephalus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000064` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000064/000064 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Hawk & eagle family · IUCN Least Concern
- Length: 70–102 cm
- Wingspan: 1.8–2.3 m
- Weight: 3–6.3 kg
- Lifespan: 20–30 yrs
- Home turf: Coasts, rivers, large lakes and reservoirs bordered by tall old-growth trees across North America.
- On the menu: Fish like salmon and trout snatched from the water, plus waterbirds and carrion.
- Fun fact: They build the largest tree nests of any bird—up to 4 metres deep and weighing over a metric tonne!
- Fun fact: Juveniles have mottled brown heads and don't develop their iconic white head and tail until around age five.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000064-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000064-MASTER-DYN.png` |
| `VF-000064-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000064-MASTER-BLOCK.png` |
| `VF-000064-LOOP` | looped dynamic animation, 1080 square | `export/VF-000064-LOOP.gif` |
| `VF-000064-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000064-CARD-EN.pdf` |
| `VF-000064-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000064-CARD-ID.pdf` |

## Look

- Background: `#A0DFFC` (soft sky blue): A crisp high-altitude sky blue that showcases its snow-white head, dark-chocolate wings and golden beak.
- Palette: plumage `#292524`, head `#FAFAF9`, beak `#FFB900`, iris `#FFF085`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000064 · Bald Eagle.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
