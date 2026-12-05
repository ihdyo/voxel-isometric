# 000065 · Snowy Owl

*Bubo scandiacus* · Voxel Fauna · status **Final**

> Written by `python _system/studio/scripts/vf.py overview 000065` (also after build, preview, final, approve, register). Edit `animal.json`, the docs and `blender/model.py`, never this page.

## Progress

- [ ] Phase 1 · Research: `docs/animal-info.md`, `docs/references.md`, 0 photo(s) in `assets/photos/`
- [x] Phase 2 · Modelling: `docs/voxel-model.md`, `blender/model.py`, .blend **current**
- [x] Phase 3 · LOW preview approved by the owner (2026-11-22) · sheet `_system/cache/preview/000065/000065 · preview sheet.png`
- [x] Phase 4 · Export package: 5 of 5 (voxel.bat renders the masters and the loop; voxel.bat, P builds the GIF, the cards and the stock JPEG)
- [ ] Phase 5 · Registered in `05 Publish/Voxel Fauna · Registry.xlsx`
- [ ] Phase 6 · Approved by the owner

## At a glance

- Bird · Owl family · IUCN Vulnerable
- Length: 52–71 cm
- Wingspan: 1.25–1.5 m
- Weight: 1.6–3 kg
- Lifespan: 10+ yrs
- Home turf: Open treeless Arctic tundra, coastal dunes and winter prairies across the far north.
- On the menu: Lemmings (up to 1,600 a year per owl!), plus voles, Arctic hares and seabirds.
- Fun fact: Unlike most owls, Snowy Owls hunt during the day—essential during 24-hour Arctic summer sunlight!
- Fun fact: Thick feathers cover even their toes and claws like warm winter boots.

## Deliverables (the export package)

| ID | What | File |
|---|---|---|
| `VF-000065-MASTER-DYN` | master render, dynamic pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000065-MASTER-DYN.png` |
| `VF-000065-MASTER-BLOCK` | master render, regular blocky pose, 4096 square (crops to 1:1, 9:16, 16:9) | `export/VF-000065-MASTER-BLOCK.png` |
| `VF-000065-LOOP` | looped dynamic animation, 1080 square | `export/VF-000065-LOOP.gif` |
| `VF-000065-CARD-EN` | A5 card, English: front the dynamic pose over the photo with the info, back the blocky pose | `export/VF-000065-CARD-EN.pdf` |
| `VF-000065-CARD-ID` | A5 card, Bahasa Indonesia: the same card in Indonesian | `export/VF-000065-CARD-ID.pdf` |

## Look

- Background: `#B8D7FF` (soft periwinkle): A crisp twilight-glacier blue that makes its snow-white plumage and golden eyes glow.
- Palette: plumage `#FAFAF9`, bar `#57534D`, beak `#171717`, iris `#FFB900`, eye `#171717`

## Files

| Path | What |
|---|---|
| `animal.json` | source of truth: names, look, the card copy and its sources, stock metadata, approvals |
| `docs/animal-info.md` | the full biological documentation, every statement sourced |
| `docs/voxel-model.md` | the voxel brief: palette, proportions, parts, features (attach it with `_for human_/key-prompt.md` to write `model.py`) |
| `docs/references.md` | every source and every photograph with author and licence |
| `assets/photos/` | genuine photographs: modelling references (never on the artwork) |
| `blender/model.py` | the voxel model (source of truth for the .blend) |
| `blender/000065 · Snowy Owl.blend` | the editable Blender project, built from model.py |
| `blender/build.json`, `blender/README.md` | the build stamp and its summary |
| `export/` | the export package (+ the `stock/` JPEG) |

## Notes

- Seeded 2026-11-20 from Voxel Fauna · Registry.xlsx (batch 000050 to 000075); biological data sourced from ADW and IUCN Red List.
