# Voxel Isometric · Platforms

Where the export package goes and how: **Adobe Stock** and **Shutterstock** (the stock image), and **Gumroad** (the whole
package, in volumes and three versions). Those three only, for now (owner, 2026-12-05). Requirements change: check each
platform's contributor page before a big batch. Stock rules read on 2026-11-15, Gumroad's on 2026-12-05.

## What we deliver

- **Per item** (`02 Voxels/<category>/<code> · <Name>/export/`): two 4096 × 4096 master renders (dynamic and regular
  blocky pose; each crops to 1:1, 9:16 2304×4096 and 16:9 4096×2304), the loop GIF (1080 square, 24 fps) and the A5 card
  PDFs (English, Indonesian); and `vf.py stock <code>`: `VF-<code>-STOCK.jpg` (the whole dynamic master, 4096×4096,
  16.8 MP, sRGB, quality 95, 4:4:4, ICC embedded, XMP title/description/keywords; no crop) with its one-row CSVs.
- **Per volume** (every 100 items of a category, `vf.py publish`): one CSV per stock platform and three Gumroad zips.
- No logo, watermark, signature or URL in any image (owner, 2026-11-15). The only brand marks are the "powered by ihdyo"
  line on the back of the card and the Gumroad cover and listing.
- No photograph of the real animal on any artwork (owner, 2026-11-21). Reference photos are for modelling only.
- Every upload event is recorded with `vf.py log` (the platform's workbook, `05 Publish/Platforms/Voxel Isometric ·
  <Platform>.xlsx`, Publish Log sheet, and `05 Publish/Voxel Isometric · Publish Log.md`).

## The stock CSVs (the format of the owner's Stock.rar, 2026-12-05)

```
05 Publish/Stock/Adobe Stock (000001 - 000100).csv           the volume: 100 rows
05 Publish/Stock/Shutterstock (000001 - 000100).csv
05 Publish/Stock/Adobe Stock/000001 · Adobe Stock.csv        one item, one row (kept beside the volume files)
05 Publish/Stock/Shutterstock/000001 · Shutterstock.csv
```

| | Adobe Stock | Shutterstock |
|---|---|---|
| Columns | `Filename, Title, Keywords, Category, Releases` | `Filename, Description, Keywords, Categories, Editorial, Mature content, illustration` |
| Title / description | up to 200 characters | up to 200 characters |
| Keywords | `, ` separated, up to 49, the first 10 weigh most | `,` separated, no spaces, up to 50 |
| Category | the number (1 Animals; 14 Plants and Flowers) | two names: `Animals/Wildlife,Arts` (flora: `Nature,Arts`) |
| Flags | Releases empty (no model or property release) | `no, no, yes`: not editorial, not mature, an illustration |
| File | CRLF line ends; the volume file has every field quoted | LF line ends; quoted only where a field holds a comma |

The category numbers and names for each collection are in `_system/data/categories.json`; the formats are
`stock.CSV_FORMATS` in `_system/studio/scripts/stock.py` (change a format there, nowhere else). Upload the JPEGs, then the
volume CSV, in each contributor portal.

## Recommended order

| # | Platform | Why | Upload |
|---|---|---|---|
| 1 | **Adobe Stock** | the owner's target; strong buyer base inside Creative Cloud | the stock image of every item (see "similar content") |
| 2 | **Gumroad** | full price, our own licence, volumes | one product per volume, three versions |
| 3 | **Shutterstock** | the largest marketplace, same JPEGs as Adobe | the same JPEGs and the volume CSV |

Keep everything **non-exclusive** so the same images can be on every platform and on Gumroad.

## Adobe Stock

- **Illustrations: JPEG, sRGB, 4–100 MP, up to 45 MB** (Adobe's illustration requirements page, updated 2026-06-11). A
  separate PNG category takes images with transparent backgrounds; ours are opaque, so JPEG.
- **Metadata:** lead the title with the subject ("Red Fox (Vulpes vulpes) isometric voxel 3D illustration..."); the first 10
  keywords weigh most. `vf.py stock` writes both into the JPEG (XMP) and the CSV.
- **Generative AI checkbox:** tick "Created using generative AI tools" only when generative AI made or changed the
  primary subject. These images are modelled and rendered in Blender (the model is code, the render is EEVEE): no
  generative image tool is involved, so the box stays unticked. Adobe refuses both unlabelled AI content and non-AI content
  labelled as AI. Contributors report original 3D renders being refused as "AI" by moderation; keep the `.blend`,
  `model.py` and `build.json` as proof of process for an appeal to Contributor Support.
- **Similar content:** Adobe refuses near-duplicates (same subject, small changes of angle, crop or colour). We upload one
  stock image per item, so this is mostly a question of how alike the items of a collection look; spread a volume over
  several days and watch the acceptance rate.
- **Property release:** not needed for our own models; some contributors were asked for one on 3D work. If asked, answer
  with the process proof above.

## Shutterstock

- **JPEG (or TIFF without layers), at least 4 MP, highest quality.** JPEG is recommended (everything is converted to JPEG
  on approval). Mark uploads as illustrations (the CSV does: `illustration = yes`). Two categories are required.

## Gumroad: volumes and versions

One **product per volume** (every 100 items of a category: "Voxel Fauna · Vol 01 (000001 - 000100)"), sold in three
**versions** with their own files and prices (`_system/data/gumroad.json`, built by `vf.py publish`):

| Version | Price | Holds |
|---|---|---|
| **Basic** | $19 | per item: the two 4096 px masters and the looping GIF |
| **Plus** | $39 | Basic + the A5 card PDFs, English and Bahasa Indonesia |
| **Pro** | $79 | Plus + the Blender files: the model `.blend` and the rigged, animated `· Rig.blend` |

- Gumroad's own model for this is **versions**: the product's price is the first version's, every other version adds an
  "additional amount", and each version gets its own files (Product > Versions, then the Content tab: pick the version,
  add its zip). The listing text, the table to copy, the net-of-fees table and the upload steps are written for each
  volume to `05 Publish/Gumroad/<collection> · Vol 01 · Listing.md`.
- Zips: `05 Publish/Gumroad/Voxel Fauna · Vol 01 (000001 - 000100) · Basic.zip` (and `· Plus`, `· Pro`), one folder per item inside,
  a `README.txt` with the contents. A volume with fewer than 100 items is a **draft**: it is only built with
  `vf.py publish --partial` and its files say "draft".
- The brand belongs here: the cover image, the listing text and the licence terms (personal / commercial) are the owner's
  to write; `vf.py publish` writes a draft of the listing, not the licence.
- **Why these prices:** comparable voxel and low-poly animal packs sell for about $1–$10 per roughly ten models (itch.io,
  CGTrader, Cubebrush), mostly sprites or plain models without a rig. $19 for 100 items is $0.19 an item; $79 is $0.79 an
  item for rigged, animated Blender files. It is a judgement: change it after the first sales. Gumroad's fee on direct sales
  is 10% + $0.50 plus card processing (about 2.9% + $0.30), so a Basic sale keeps about $15.75, a Plus sale $33.17, a Pro sale $68.01.
  Discover sales take 30%. Third-party summaries; check gumroad.com/pricing.
- Offer a launch discount through a code (25% for the first two weeks) rather than a lower base price.

## Sources

- Adobe Stock: [illustration requirements](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-illustrations/technical-legal-requirements-illustration-submission.html),
  [PNG requirements](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-pngs/technical-requirements-png-submission.html),
  [generative AI FAQ](https://helpx.adobe.com/stock/contributor/help/generative-ai-faq.html),
  [common refusal reasons](https://helpx.adobe.com/ee/stock/contributor/content-moderation/common-reasons-content-refusal.html),
  [community: 3D renders refused as AI](https://community.adobe.com/questions-38/my-3d-renders-are-being-rejected-as-ai-what-can-i-do-316740)
- Shutterstock: [technical requirements for images](https://submit.shutterstock.com/help/en/articles/10617390-what-are-the-technical-requirements-for-images),
  [submitting illustrations](https://submit.shutterstock.com/help/en/articles/10594646-how-do-i-submit-illustrations-for-review)
- Gumroad: [setting up versions on a digital product](https://gumroad.com/help/article/126-setting-up-versions-on-a-digital-product),
  [different files per version](https://gumroad.com/blog/p/different-files-per-version),
  [fees, a third-party summary](https://checkoutpage.com/blog/gumroad-fees)
