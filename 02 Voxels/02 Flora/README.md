# 02 Flora · one folder per plant

Category `flora` (collection **Voxel Flora**): isometric voxel plants, trees, flowers and cacti. Same shape as an animal folder
(`02 Voxels/01 Fauna/README.md`), same code rule (one running six-digit number across the whole library), same export package
(two masters, a looping GIF, the A5 cards in English and Bahasa Indonesia, the stock JPEG), same volumes of 100.

```powershell
python _system/studio/scripts/vf.py new "Saguaro" "Carnegiea gigantea" --category flora
```

copies `_Template/` (the plant version of the animal template) and takes the next code.

## What is different from fauna

- **The brief says `Category: flora`**, so `_for human_/key-prompt.md` applies Part C (a plant's section names and how to
  build and pose it) on top of Part A.
- **The engine is shared.** Until flora has a section list of its own, a plant borrows the engine's names: the trunk is the
  `body`, a bend in the stem a `trunk_1`, the flower or crown the `head`, branches and pads `arm_l` / `arm_r`, broad leaves
  `wing_l`. Its motion is the gentle `sitter` idle (a sway). Planned: `stem`, `leaf`, `petal`, `root` stems and a swaying motion
  (`_system/log/PLAN.md`).
- **No face on a plant** (owner, 2026-12-05); it stays alive through the gentle idle sway in its GIF.
- **The card** is the same layout: "Home turf" is the habitat, "On the menu" reads as what the plant lives on (light, water, soil).
- **Stock:** Adobe Stock category 14 (Plants and Flowers); Shutterstock `Nature,Arts`; the title gets the words *plant*, *nature*,
  *botanical* (`_system/data/categories.json`).

## Items

| Code | Plant |
|---|---|
| `000101 · Saguaro` | *Carnegiea gigantea*: the first example plant (2026-12-05): see its `overview.md` for what is done and what is open |
