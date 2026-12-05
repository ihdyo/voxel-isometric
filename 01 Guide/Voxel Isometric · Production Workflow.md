# Voxel Isometric · Production Workflow

Six phases, two approvals by the owner, for every category (fauna today; flora and others follow the same phases, the
words change: an "animal" below is an item of any category). The rules behind each step are in the skill
`.claude/skills/voxel-animal-production/SKILL.md`; this page is the walk-through. Commands run from the project root:
`python _system/studio/scripts/vf.py <command>` (written `vf.py` below). Building and rendering can also be done from
**`_for human_/voxel.bat`** (double-click).

## Phase 1 · Research
1. `vf.py new "Red Fox" "Vulpes vulpes" [--category fauna]` → `02 Voxels/01 Fauna/000101 · Red Fox/` (the next six-digit
   code of the whole library) with status Research.
2. `docs/animal-info.md`: identification and taxonomy, IUCN status, physical traits, size and weight, lifespan, diet,
   habitat, distribution, behaviour, social structure, reproduction, predators and threats, adaptations, ecological
   role, interesting facts, and what is uncertain. Every statement carries `[n]`.
3. `docs/references.md`: numbered sources. The **IUCN assessment** (by its DOI, checked on Crossref) for the status;
   an Animal Diversity Web or museum/agency species account for the biology; papers with DOIs for surprising facts.
   ADW statuses are often out of date: always use the IUCN one.
4. Photographs: genuine, never AI. Wikimedia Commons or agencies; licence **public domain, CC0 or CC BY** only (never
   BY-SA, NC or ND, which cannot go on a sold image); at least two angles (a side view for modelling, a striking one
   for the card). Ask the owner before downloading a batch. Log each in `references.md` (shows, author, licence,
   page URL).

## Phase 2 · Modelling
1. `animal.json → look`: 3–6 palette keys as hex (first = main colour); the background at the collection's one chroma
   with its own hue (`vf_color.background(hue, 0.87, 0.075)` → `background`, `background_oklch`, `background_name`),
   chosen from the habitat or as the complement of the coat, the reason in `look.why`.
2. `docs/voxel-model.md`: the voxel brief (palette table equal to `animal.json`, size and pose, proportions of each
   part, the 3–5 recognisable features, colour map, photos used).
3. `blender/model.py`: write it yourself, or attach **`_for human_/key-prompt.md`** + `docs/voxel-model.md` to Claude
   Sonnet (high effort) in a browser and save its answer. The brief's `Category:` line (fauna, flora, ...) tells the key
   prompt which rules apply.
4. `animal.json → motion`: the body plan and the actions (pose, idle, the gait, the species specials); the brief's
   Motion section says which. Four-legged animals stand on four feet so they can walk.
5. `vf.py check <code>` until it reports no errors (budget, ground, one piece, palette keys, brief vs palette, motion).

## Phase 3 · Preview, rig and review (every animal goes all the way to rigged and animated)
1. `vf.py preview <code>` (or `voxel.bat` → `L` for every animal): builds the `.blend` if needed and renders all six
   compositions at LOW from it into `_system/cache/preview/<code>/`, with `<code> · preview sheet.png`; then rigs the
   animal (`blender/<code> · <Name> · Rig.blend` + `· Rig.glb`), runs the rig check (T-pose and bent renders, every
   bone moving exactly its sections) and renders a GIF loop of every action into `_system/cache/preview/<code>/anim/`.
   While iterating on the model, `vf.py preview <code> --stills` renders the stills only.
2. Judge against the checklist (skill, section 8): species recognisable at thumbnail size, proportions against the
   photos, eyes visible, colours vivid, background complementary, the cards fit and read well; the rig check PASS and
   every loop moving the way the species does.
3. Fix and repeat. Show the owner the stills and the loops. On the owner's OK: `vf.py approve <code> preview`.
   `vf.py verify` fails for any animal that is not rigged, checked and animated.

## Phase 4 · Final production
1. The card copy in `animal.json → info` (Duolingo voice; every item cites source ids; `vf.py check` says if a text is
   too long for any layout). No photograph on the card (owner, 2026-11-21).
2. `vf.py final <code>` (or `voxel.bat` → `U` for every approved animal): ULTRA from the approved `.blend` into
   `export/`, about 15–20 minutes an animal; it resumes after a pause and skips finished images.
3. Look at every item full size (the card PDFs at 100 %). Copy changes later: edit `animal.json` (`info`, and
   `i18n.id` for the Indonesian card), then `voxel.bat` → P (no render).

## Phase 5 · Documentation and registry
1. `vf.py overview <code>`; `vf.py register <code>` → the item's row in its category's registry (`05 Publish/Voxel Fauna ·
   Registry.xlsx`) and its rows in every platform workbook (`05 Publish/Platforms/Voxel Isometric · <Platform>.xlsx`).
2. `voxel.bat` → P (or `vf.py stock <code>`) → the stock JPEG (the whole dynamic master, in `export/`) and its one-row
   CSVs. When a volume (100 items of a category) is complete, `vf.py publish` (or `voxel.bat` → P with the CSV and zip
   pieces ticked) builds the volume's two stock CSVs and its Gumroad zips: Basic, Plus, Pro.
3. `vf.py verify`.

## Phase 6 · Completion and publishing
1. Present the folder and the export package to the owner. On the owner's OK: `vf.py approve <code> final`.
2. Upload with `05 Publish/Voxel Isometric · Publishing Checklist.md`; record every event:
   `vf.py log <code> "Adobe Stock" Submitted`, later `vf.py log VF-000001-STOCK "Adobe Stock" Accepted --link <url>`.

## When something goes wrong
- Blender job failed: the message names the error; the full log is `_system/cache/jobs/<code>-<step>/blender.log`.
- `.blend` stale: the model, palette or standards changed; build again (`voxel.bat` → `B`), and get a new preview
  approval if the model or look changed after the last one.
- `verify` says a standard changed: someone edited the engine; revert, or show the owner and lock it.
- A card overflows: shorten the named field (limits in `vf_standards.INFO_LIMITS`); never shrink the type.
