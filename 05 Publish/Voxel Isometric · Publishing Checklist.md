# Voxel Isometric · Publishing Checklist

## Before any upload (per item)
- [ ] The owner approved the item (`animal.json → approvals.final`).
- [ ] `vf.py verify` passes; `vf.py check <code> --strict` has no errors.
- [ ] The export package in `export/`: two 4096 masters, the loop GIF, the English and Indonesian cards; each looked at full
      size (no artefacts, type correct, the cards at 100 %).
- [ ] No logo, watermark, signature or URL in the masters, the stock image or the loop (the card back carries "powered by
      ihdyo" only; the card front has no logo).
- [ ] `vf.py stock <code>` ran: `export/VF-<code>-STOCK.jpg` is 4–100 MP and ≤ 45 MB; its one-row CSVs are in
      `05 Publish/Stock/<Platform>/`.
- [ ] Titles and keywords read well (`animal.json → stock` to override the defaults); the species and scientific name are in
      the title; no other brand or trademark.

## When a volume is complete (100 items of a category)
- [ ] `vf.py publish --category <key>`: the two volume CSVs in `05 Publish/Stock/` and the Basic, Plus and Pro zips and the
      listing in `05 Publish/Gumroad/` (no PROBLEM lines: every file of every item is there).
- [ ] Open one zip of each version and look: the files named in the listing, nothing else.

## Adobe Stock
- [ ] Upload the volume's `VF-<code>-STOCK.jpg` files (the stock image only; never the cards).
- [ ] Apply `Adobe Stock (<first> - <last>).csv` in the Contributor Portal; check the category (1 = Animals, 14 = Plants and Flowers).
- [ ] "Created using generative AI tools" stays **unticked** (Blender model and render; no generative image tool).
- [ ] Submit; record it: `vf.py log <code> "Adobe Stock" Submitted` (sets the State in `05 Publish/Platforms/Voxel Isometric · Adobe Stock.xlsx`).

## Shutterstock
- [ ] Upload the same JPEGs, apply `Shutterstock (<first> - <last>).csv` (two categories, illustration = yes, editorial = no);
      submit; `vf.py log <code> "Shutterstock" Submitted`.

## Gumroad
- [ ] The listing: `05 Publish/Gumroad/<collection> · Vol NN · Listing.md` (title, description, versions, prices, steps).
- [ ] One product per volume, price = Basic; add the versions Plus and Pro with their additional amounts; each version's zip in
      the Content tab (pick the version first). The cover image (brand allowed there) and the licence text are yours.
- [ ] A launch code for the first two weeks (25 %), not a lower base price.
- [ ] Publish; record it: `vf.py log <first code> "Gumroad" Live --link <url>`.

## Log every event
- [ ] After each upload: `vf.py log <code> "<platform>" Submitted` (every file of the item that goes there) or
      `vf.py log <Image ID> "<platform>" Submitted`.
- [ ] After review: `vf.py log <Image ID> "<platform>" Accepted --link <url>` (or Rejected `--note "<reason>"`, Live). It writes
      the dated row to the platform workbook's Publish Log and `05 Publish/Voxel Isometric · Publish Log.md`, and sets the
      item's State. Refusal reasons shape the next uploads: note them.
