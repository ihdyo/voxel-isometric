# Voxel Fauna · Vol 01 (000001 - 000100) · Gumroad listing

Everything for the product page, in order. Paste the text, create the three versions, add each version's zip. Written by `vf.py publish`; the prices are in `_system/data/gumroad.json`.

## Title

Voxel Fauna Vol. 1: 100 isometric voxel animals (renders, loops, print cards, Blender files)

## Description (paste)

100 isometric voxel animals, every one built, rigged and animated in Blender: a bulky, blocky toy look in flat solid colours on a soft pastel background.

**In every item**
- two 4096 px renders (a lively pose and the regular blocky pose; each crops to 1:1, 9:16 and 16:9)
- a seamless looping animation, 1080 px, 24 fps (GIF)
- an A5 print card in English and in Bahasa Indonesia (PDF, 3 mm bleed, 300 dpi) *(Plus and Pro)*
- the Blender model and the rigged, animated Blender file *(Pro)*

Pick the version you need: **Basic** for the pictures, **Plus** adds the printable cards, **Pro** adds the Blender files so you can pose, re-render and animate every item yourself.

## Versions (Gumroad: Product > Versions)

| Version | List price | Additional amount over the base price | Files (Content tab, pick the version) | Zip |
|---|---|---|---|---|
| Basic | $19 | +$0 | MASTER-DYN, MASTER-BLOCK, LOOP | `Voxel Fauna · Vol 01 (000001 - 000100) · Basic.zip` (1.24 GB) |
| Plus | $39 | +$20 | MASTER-DYN, MASTER-BLOCK, LOOP, CARD-EN, CARD-ID | `Voxel Fauna · Vol 01 (000001 - 000100) · Plus.zip` (1.38 GB) |
| Pro | $79 | +$60 | MASTER-DYN, MASTER-BLOCK, LOOP, CARD-EN, CARD-ID + .blend files | `Voxel Fauna · Vol 01 (000001 - 000100) · Pro.zip` (1.41 GB) |

Set the product's price to $19 (the Basic version) and give Plus and Pro their additional amount. First two weeks of a volume: 25% off through a Gumroad discount code (not a lower base price), then back to the list price.

## What the seller keeps (per sale, one version)

| Version | Price | You keep (direct sale) | Per item |
|---|---|---|---|
| Basic | $19 | about $15.75 | $0.19 of the price |
| Plus | $39 | about $33.17 | $0.39 of the price |
| Pro | $79 | about $68.01 | $0.79 of the price |

Fees: Gumroad direct sales: 10% + $0.50 per sale, plus card processing about 2.9% + $0.30 (read 2026-12-05 from third-party summaries; check gumroad.com/pricing before you set prices). Sales through Gumroad Discover: 30%.

## Why these prices

- Comparable voxel and low-poly animal packs on itch.io, CGTrader and Cubebrush sell for about $1 to $10 for roughly ten models (one source: 27 itch.io packs for 49.99 EUR). That is $0.10 to $1 an item, mostly sprites or plain models without a rig.
- Basic at $19 is $0.19 an item for two 4K renders and a loop: inside that range, easy to say yes to.
- Plus at $39 adds print-ready cards in two languages (a classroom or shop can print them as they are).
- Pro at $79 is $0.79 an item for a rigged, animated Blender file: a part none of the comparable packs found in a short search include, and the one that earns the price. This is a judgement, not a measured market price: change it after the first sales (Gumroad lets you edit prices any time).

## Upload steps

1. Gumroad > Products > New product > Digital product. Name and description from above; cover and thumbnails are yours (a contact sheet of the volume works; no logo is in the images).
2. Price $19. Product > Versions > add **Plus** and **Pro** with their additional amounts; the first version (Basic) keeps the base price.
3. Content tab: choose a version, add its zip; repeat for each version (a version only gets the files you add to it).
4. Licence text: yours (not written here). Put it in the description and, if you like, in a `LICENSE.txt` inside the zips.
5. `python _system/studio/scripts/vf.py log 000001 Gumroad Submitted` records the upload in the Publish Log.
