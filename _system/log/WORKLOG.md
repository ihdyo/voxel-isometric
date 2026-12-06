# Voxel Isometric · work log

## 2026-11-15 · Project initialised (Claude, with the owner's answers)
- Read the brief (`00 TODO/voxel-isometric.txt`) and Nilant: `CLAUDE.md`, `README.md`, `STRUCTURE.md`, the studio
  skills (`nilant-modelling`, `-materials`, `-lighting`, `-lens-look`, `-render`, `-camera`), the engine
  (`nilant_stage`, `nilant_kit.render_setup`, `nilant_farm.pro_light`, `nilant_look`, `intro_overhaul.polish_set`,
  `nilant_takes.LENSES`), the workbook, `Master Prompt.txt`.
- Owner's answers: 4096 px long side; own registry workbook here; no brand in the exports; init = set up and prove
  the engine with a test render, then stop.
- Research on platforms (Adobe Stock: JPEG sRGB 4–100 MP ≤ 45 MB, similar-content refusals, the generative-AI
  checkbox; Shutterstock: JPEG ≥ 4 MP; Freepik renamed Magnific in April 2026). Written up in
  `01 Guide/Voxel Fauna · Stock Platforms.md`.
- Built the structure (Nilant's numbered folders mapped: `02 Animals`, `animal.json`), the skill
  `voxel-animal-production`, the engine (`vf_standards`, `vf_voxel`, `vf_scene`, `vf_job`), the command line
  (`vf.py`, `infographic`, `registry`, `stock`), the template, the registry workbook, guides and logs. Copied Poppins,
  the Tailwind palette and four generic `bsk-*` Blender skills from Nilant.
- Experiments in Blender 5.3.0: (1) a white-albedo ground under Nilant's rig in AgX renders at RGB 170,175,184, so
  pastel backgrounds cannot come from a lit ground; (2) EEVEE ignores `is_shadow_catcher`; holdout works and keeps
  shadows and depth. → two-pass composite over the exact hex.
- First LOW render with Nilant's rig exactly: a shadow 2.25× the animal's height running off the frame, plus a second
  shadow from the rim. Per-voxel cubes drew a grid on every face. Compare sheet of rig (`nilant`, `iso_top`) ×
  geometry (`block`, `merged`): `_system/cache/selftest/compare-sheet.png`. Provisional choice `iso_top` + `merged`,
  awaiting the owner (DECISIONS).
- Background exactness: a hard 0.985 cut-off left only 44–75 % of open pixels at the exact hex (LOW sampling noise,
  a few percent of falloff at the frame edges). A blurred shadow factor with a 3 % dead zone fixed every corner.
- Information layouts tuned against maximum-length text (21-character two-line name): 1:1 header 79 %, 9:16 header
  96 % and lower box 94 %, 16:9 column 97 % of their boxes. Poppins' line metrics replaced by a one-em line box.
- LOW selftest, six compositions: 0.4–1.7 s per image, 10 s for the whole run including the .blend.
- Sandboxed flow test (in `_system/cache/flowtest`, deleted after): `new` refuses a second folder for a species;
  `check` catches facts without sources; `register` twice gives 1 animal row and 6 image rows; `stock` writes 16.8 /
  9.4 MP JPEGs, both CSVs and the Gumroad zip.
- ULTRA on the RTX 3050 Laptop (4 GB): 4096×4096 renders (3.8 GB of VRAM). With 256 samples on both passes: ILL 1x1
  418 s (animal 232, shadow 186), INF 1x1 392 s. The shadow pass then kept 64 samples (it is blurred): ILL 16x9 78 s
  (animal 56, shadow 22), INF 16x9 84 s. Estimate per animal: 15–20 min. At 100 % the image is clean (no sampling
  noise, soft contact occlusion in concave corners, thin bevel highlights, exact background).
- Standards locked as v1.0 (provisional rig and geometry); `vf.py verify`: 0 problems.
- The owner approved the look (`iso_top` + `merged`). The compare sheet is now the first reference still
  (`03 Design/Reference/look · 2026-11-15 · rig and geometry.png`); `vf_standards.py` comments say APPROVED; relocked.

## 2026-11-16 · Colour, Duolingo cards, render.bat, key prompt, publish log, ten animals (Claude)
Owner: the model colour is pale; the info text reads like AI slop (make it Duolingo-style); put a real photo on the
infographic; at least 10 example animals with info and a voxel md; a publish log like Nilant; copy Nilant's render.bat
to render every built .blend offline; a root key-prompt.md that lets Sonnet in a browser write the model script from
two files; commit to GitHub.
- **Colour:** measured the lit top face of orange-400 under six treatments. AgX Base Contrast + blue sky
  (197,118,59) → Khronos PBR Neutral + slate-100 fill (241,123,40). Adopted (`vf_standards.COLOR`, `SKY`).
- **Cards:** `infographic.py` rewritten: white rounded cards with a lip, kicker pill, IUCN chip in status colour,
  2×2 / column stat tiles, Home turf / On the menu / Fun fact! cards, a framed real photo with its credit. Layouts
  tuned until every one of the ten animals' copy fits all three ratios (`vf.py check` caught 16 overflows first).
  Numbers now stay with their unit when lines wrap.
- **Build/render split:** `vf_job.py` can open a built `.blend` and render it; `vf.py build`, staleness from the model,
  look and build-standards hashes, `render-all`, resume (skips finished images). `render.bat` + `render_cli.py`
  ported from Nilant (finds and remembers Blender and a Python with Pillow/openpyxl; colour menu; Ctrl+C pauses).
- **Photos:** Wikimedia Commons API search filtered to PD / CC0 / CC BY (most top hits are CC BY-SA), contact sheets
  reviewed, 20 photos downloaded at 1600 px (HTTP 429 → retry with backoff); one candidate dropped because it was a
  mislabelled greater flamingo.
- **Research:** ADW accounts read for all ten; their IUCN statuses were stale for five species, so statuses come from
  the IUCN assessments, whose DOIs (and two papers') were checked on Crossref (two wrong DOIs from memory caught:
  the flamingo one was the Chilean flamingo, the lion one did not exist).
- **Models:** ten `model.py` written following `key-prompt.md`; first lineup → giraffe neck too short, lion mane
  behind the face, capybara too boxy with an invisible eye → fixed. All ten build and render; LOW previews done.
- **Publish log:** registry gains a Publish Log sheet; `vf.py log` writes it and the markdown log (tested in a sandbox).
- Stock packaging now defaults to the illustrations only (the information artworks carry a third-party photo).

## 2026-11-16 · The blocky-mob look, three rounds, and five more animals (Claude, with the owner)
- **Round 1** (owner: "make it have minecraft mobs vibes"): geometry `mob` (sharp boxes, matte), one box per part, the
  face on the front of the head. A pixel-shaded texel skin was tried on the fox and dropped (owner: "keep the texture
  flat solid"). Style rules from Blockbench's Minecraft style guide; `vf.py check` refuses game names in stock metadata.
- **Round 2** (owner's reference images: bulky, rotated sections, flat feet): `vf_voxel` joints with parents and
  mirrored `_l`/`_r` parts, plates, the posed animal grounded by the engine; voxels scaled to real size; `vf_color.py`
  (hex colours, OKLCH); a pose and an expression per species; backgrounds muted ×0.55.
- **Round 3** (owner: no holes, flat faces, "vivid but pastel", better flamingo feet, five more animals): one voxel
  layer per part; faces painted flat; backgrounds as capped-chroma pastels (the ×0.55 mute greyed soft colours); the
  panda moved to the hex #BFD7A7 (every Tailwind lime/green pastel sat within ΔE 30 of its white fur).
- **Five more animals** 000011 to 000015: ADW accounts; IUCN DOIs found and checked on Crossref (ADW stale for the
  elephant, EN not VU, and the hedgehog, NT since 2024); papers for the fun facts checked on Crossref; 10 photos from
  Commons (licences re-checked at download). "Hippopotamus" did not fit the 16:9 header (type never shrinks), so the
  folder and name are "Hippo".
- Lessons: a white hole in a black eye patch reads as a letter (panda); two dark voxels on a muzzle read as a second
  pair of eyes (giraffe); a straight trunk reads as a pipe, curl it up (elephant); a box bill needs a taper (toucan).
- Owner approved the look; standards relocked as v2.0.

## 2026-11-17 · The animation rig and motion library, proposed (Claude)
- Owner: "rig the animal now" (the rigging plan added on 2026-11-16).
- **`vf_rig.py`** (new, not in the lock): opens the built still `.blend`, adds the armature `VF · armature` (root on
  the ground → body → one bone per `g.joint` section on its hinge, parented like the joints), puts every section
  back in the model's drawn pose and skins it (see below), keys the actions, frames a scene `ANIM 1x1` on
  everything every action does, saves `<code> · <Name> · Rig.blend` and exports `· Rig.glb`. The action `pose`
  reproduces the still to 1.4 µm (fox, checked section by section against the still `.blend`).
- **Motion library:** every action is the still plus offsets in each section's own axes, converted to the bone's
  frame; walking legs replace their still angles; each frame is grounded on its posed voxel corners (numpy), so
  planted feet stay planted and the walk gets its bob for free. Actions per animal in `animal.json → motion`.
- **Previews:** the stills' two-pass shadow composite at 512 px and LOW samples, each pass rendered as one animation
  (switching holdouts per frame made EEVEE resync: 2.5 s a frame before, about 1.9 s after), GIFs at 12 fps.
- **Commands:** `vf.py rig <code>`, `vf.py rig-all --jobs 3` (three Blender runs at once, ~1.75× faster on the RTX
  3050), render.bat `R`; `verify` notes stale rigs; `check` validates `motion`. Docs: skill section 3, CLAUDE.md,
  PLAN.md, key-prompt.md (section names the rig relies on), How to Render.
- **Owner: "the rig still not rigging all the armature, the head for most animal still not rigged, the ear and gills
  also, the dolphin tail ... check whether the animal is rigged properly or not yet at T posed render".** The first
  version bone-parented each section: the parts followed their bones, but the mesh had no Armature modifier and no
  weights (nothing shows as rigged in weight paint or the modifier stack), and the head and ear motion was too small
  to read. Now the sections are joined into one mesh `VF · animal`, a vertex group per bone at weight 1.0, deformed by
  an Armature modifier; head turns doubled (±10°), ear flicks 26°, gills ±18°.
- **`vf.py rig-check`** (also inside every `rig`): one full weight per vertex; each bone bent 30° in turn must move its
  section and everything below it and nothing else; Workbench renders of the T-pose and of every bone bent, sections
  coloured by bone, bones drawn on top in yellow. All twenty-five PASS (7 to 19 bones each). The skinned `pose` action
  matches the still vertex by vertex to 5 µm (fox, elephant, axolotl, wolf, dolphin).
- **Six models reworked** (owner's list): polar bear (no neck; `body` + `torso` at the waist, front legs and head on the torso), flamingo (`leg` + `shin` + `foot` both sides, the folded leg bent at the knee), frog (thigh + shank-and-foot, upper arm + forearm-and-hand), koala, wolf and rabbit standing on four feet (koala: body raised on longer legs and the head lifted, the first try hid the front legs; wolf: knees, a neck ruff, the howl standing with neck and head raised 20° + 22°). Motion: the hop drives the lower legs, the walk rolls an upper body, the howl lifts the neck. All six pass `vf.py check` and the rig check; lineups refreshed.
- **Rabbit and frog after the owner's reference images, flamingo feet:** the rabbit and frog rebuilt (the frog first came out 19.4 voxels long, over its 16–18 budget: body and feet one voxel shorter, head turn eased); the folded flamingo foot drawn with the same `foot()` as the standing one (`d = -1`, toes back). All three pass the rig check; their loops re-rendered.
- **Every animal all the way to rigged and animated** (owner): `check` requires `motion`, `preview` and render.bat 2 rig and animate after the stills, `verify` fails without a current, passing rig; template and brief updated.
- **Turtle, rabbit, frog, flamingo, goat, zebra** (owner's list): the shell and the rabbit's rump lose their top layer, the rabbit's front legs grow to 6 voxels and its hind feet flatten to 1, the frog's feet sit under the thighs, the goat's hump goes, the zebra's mane runs down the back of the neck (the first, one-voxel mane hid behind the 7-wide neck from the camera: neck narrowed to 5, mane 3 wide and 3 deep). The flamingo's folded leg was drawn folded, so it could not walk: both legs are now built the same and the still lifts one within the 40° joints; `vf_rig` gains a two-legged walk (`_biped`, RIG leg_swing_biped 20°, knee_fold_biped 45°), the flamingo's actions are pose, idle, walk, flap.
- **Flamingo feet smaller** (owner): `foot()` now 3 × 3 on both legs; re-previewed, rigged (check PASS) and looped; lineups refreshed.

## 2026-11-17 · Approvals, the motion lock and the export package (Claude, with the owner)
- Owner: all 25 models good; answers: approve previews + motion, 4096 masters, GIF loop 1080, two cards (one per language), render.bat renders only and a second bat packages offline. 25 preview approvals recorded; `RIG` moved to `vf_standards.MOTION`, `vf_rig.py` added to the lock, `vf.py lock` (v2.2), stills and rigs rebuilt (verify clean).
- `blender/vf_export.py`: the two masters from the rig (`pose` action / rest pose grounded), framed in the centre safe square (FRAMING MASTER at run time), the stills' two-pass composite with dither, the animal pass kept as the card cut-out; the loop's frames at a LOOP profile (64 samples, 1080). `scripts/package.py`: stock crop, GIF, A5 card PDF via PyMuPDF (trim and bleed boxes) on the approved card system (infographic.Pen), Indonesian through a language context (headings, IUCN names) and `animal.json → i18n.id`; the ihdyo mark rendered from its SVG by PyMuPDF.
- `vf.py final` renders the package (resumes), `--low` for layouts; `vf.py package` / `package-all`; stock.py (the stock image only; the Gumroad zip of the package), registry.py (the six package items), check (the masters once Final; `i18n.id` once approved), overview, render_cli (option 3), `package.bat`.
- The first ULTRA test crashed the GPU (Vulkan device lost, empty passes), on OpenGL too, and the approved stills pipeline the same way: this PC has an Intel UHD 730. ULTRA runs on the RTX 3050; LOW validated everything here.
- **Card redesign** (owner): front without the photo, minimal and playful (package.py `_front`); the footer ink by background luminance (`ink_on`). All 25 cards fit in English and Indonesian at LOW.
- **Card v3** (owner: push the design, judge by best practice): audit of v2 (no clear second focal point, eight unrelated sizes, 5.7 pt labels, cramped bottom, divider noise, random confetti, no contrast check), then the rebuild; the circle sized from the larger of the model's width and 0.66 of its height so tall animals (giraffe, flamingo) get one too. All 25 pass in both languages.
- **Card v4** (owner): `_front` reads the shadow factor from the dynamic master (master / background; under the animal's edge the darkest ground nearby, so no halo), particles drawn before the shadow; FRONT.particles. **Giraffe** without the tongue: model.py, animal.json palette, voxel brief; rebuilt, rigged, loops, preview re-approved on the owner's word, LOW masters re-rendered.
- **Card v5** (owner): `_front` centres the animal's alpha box and scales so the wider half (with the shadow) fits; FRONT.particles count 12, shades 400-600; `_nilant()` places the Nilant logo by `ink_on`. All 25 repackaged at LOW; sheets `02 Animals/Voxel Fauna · Twenty-five examples · cards (EN|ID).jpg`.
- **Card v5 final** (owner): the Nilant head removed, the wordmark SVG alone (`_nilant()` renders it with PyMuPDF); all 25 repackaged at LOW. **Export package approved and locked** as standards v2.2 + the export package (`vf_export.py`, `package.py` in `LOCKED_FILES`).
- **Tone + motion v2** (owner): `vf_color.tone()` + `ANIMAL_TONE` in `vf_scene.plastic`; `vf_rig._alive()` on idle, walk (four legs, two legs, sprawl), flap, hop, swim, waddle; `MOTION.cycles`, `MOTION.life`. Reference sheet kept out of git (third-party image) in `_system/cache/reference/`. Before frames in `_system/cache/before-v2/`.

## 2026-11-21 · The owner's list: six-digit codes, hex colours, one-chroma backgrounds, the registry split, model fixes, candid poses, the face layer test (Claude)
- **Codes:** a one-off script renamed every `26-NNN` folder, file and text mention to `000NNN` (1115 text files, 1512
  names, the cache included); `vflib.animal_dirs` globs six digits, `next_code` gives `000101`; docs updated.
- **Colours:** `vf_color` without the Tailwind palette (hex, `"#RRGGBB-700"` ramp shades, `background()`, `ramp()`,
  `nearest_shade()`); every animal.json palette converted to the exact hex; new backgrounds (the first 25 chosen one by
  one: habitat or complement; 26–100 keeping their hue) at OKLCH chroma 0.06, lightness 0.87 or lowered for contrast;
  briefs' palette tables and background lines synced; infographic, package and stock on the ramp and the background
  name; `vf.py check` on hex and the background rule.
- **Registry:** `registry.py` rewritten (the Animals sheet with the information; six platform workbooks with Items and
  Publish Log); `vf.py registry`; `vf.py log` per platform; the old workbook (no typed data) rebuilt.
- **Engine:** `Grid.anchor()` + the loose-section check, `Grid.decal/eye/brow/mouth`, `face_meta`, decal shift in
  `scaled()` and `mirror()`; nested stacking in `vf_scene.stack_level`; `vf_rig`: `Pose.loc/scl` keyed for face
  bones, `_face()` (glances, blinks, brows), `_trunk()`, the walking yawn and the howl lift as `motion.options`, bird
  feet in hop and flap.
- **Models:** the fixes and poses (see DECISIONS); briefs' sizes, parts, pose lines and proportion tables refreshed.
- **Renders:** all 25 rebuilt and previewed at LOW (stills, rig, rig check, loops); before images kept in
  `_system/cache/before-2026-11-21/`; before/after sheets in `02 Animals/`.
- **Owner's follow-up:** "undo the expression change for all models. the animal should still see the camera in
  dynamic pose, otherwise make them look straight forward": the fox's painted face restored as committed; every head
  turned to the camera (yaw −14 to −16, its neck, mane or torso straight), the penguin, flamingo, toucan, macaw and
  dolphin straight ahead; briefs, docstrings, skill, key-prompt, CLAUDE.md updated; all 25 rebuilt again.
- **Owner, again:** "undo everything that face related, to make it look at camera except for the static basic
  pose": the face-layer code removed from `vf_voxel`, `vf_rig` and `vf_standards`; the birds' and the dolphin's
  heads turned to the camera too; the life layer centred on the camera (look 7°, bias 0, tilt 5°); all 25 rebuilt.
- **Render menu v2** (owner, 2026-11-23): every step (build, LOW previews, ULTRA renders, package, rig) opens one job screen: which animals (the ones that need it, all, or a hand-picked list by number, range, code, name, /find, filters) and what (checkboxes; Package = GIF, card EN, card ID, stock JPEG, CSVs, Gumroad zip, registry with presets full / stock / pdf / gif / gumroad; renders = dyn, block, loop; force, LOW, jobs, shut down when done), choices kept in `render_options.json`, the same options on the command line; ASCII cover (`render_art.py`), decorated render.bat; `vf.final(parts=)`, `stock.package(parts=)`.

## 2026-11-21 · The second prompt: 000026–000100 (Claude)
- The first prompt committed and pushed (`7e8f531`, standards v2.3), `readme first.txt` removed.
- Information: over-limit copy rewritten, IUCN codes fixed, names shortened and folders renamed, motion mapped;
  photos left pending (no download without the owner's OK: `info.photo.planned_file`).
- Models: the drafts kept in `_system/cache/drafts-2026-11-21/`; 26 resampled to their budgets (a resampler that
  rebuilds a draft, scales it about the mirror plane, keeps vanishing details and writes boxes); kangaroo, sloth,
  hummingbird, barn owl and kingfisher fixed; 25 new models; briefs refreshed (sizes, parts, hex colour maps).
- All 75 built, rigged, looped and carded at LOW (the information plates wait for photos); `vf.py lineups` writes
  the review sheets per 25 into `02 Animals/_preview/`; registry rebuilt; overviews regenerated.

## 2026-11-21 · Photo removed, backgrounds to the Tailwind-200 saturation (Claude, on the owner's word)
- The real photograph left the information artworks completely ("remove the photo of the real animal completely"):
  `photo()` and the photo blocks deleted from `infographic.py`, the photo boxes out of `INFO_LAYOUTS` (the header
  takes its place on 1:1 and 16:9), the 9:16 animal takes the photo's zone (`FRAMING`), `info.photo` deleted from
  every animal.json, the photo checks out of `vf.py check` and the registry's Photo credit column dropped. The
  reference photographs in `assets/photos/` stay (modelling references, never on the artwork).
- Backgrounds: "slightly increase the saturation so the saturation equals to the level of around 200 of the tailwind
  color" — the Tailwind-200 shades' level is OKLCH chroma ~0.073-0.077, so `BACKGROUND_RULE` chroma 0.06 -> 0.075
  (`max_chroma` 0.07 -> 0.11; `vf_color.gamut_max` for the deep blues and reds that cannot hold 0.075 in sRGB).
  Every animal's background re-written in place at its own hue and lightness; where the rule needed delta-E 20 the
  lightness moved inside the band (e.g. 000008 Lion to 0.79, 000026 Snow Leopard to 0.83). No delta-E failures.
- All 100 re-rendered at LOW (stills, plates, cards, contact sheets, overviews); registry to be rebuilt; the rigs and
  loop GIFs still carry the old backgrounds (re-rig on the RTX 3050). Standards not relocked: `vf.py verify` reports
  the changed engine files until the owner approves and `vf.py lock` runs.

## 2026-11-22 · The third prompt: 000026–000100 rebuilt to the standard, in three parts (Claude)
- `00 TODO/26-100 new todo.txt`: the models were drafted elsewhere and missed the collection's requirements (box
  soups or thin sketches, no mirror, `tail_1`/`tail_2` the rig never moves, `leg_l` on four-legged apes, tiny heads,
  thin legs, faces of a few dots, stiff poses, `eye` keys unused). All 75 rewritten by hand from their briefs, 25 at a
  time, each checked with `vf.py check` and a quick software isometric preview (scratch tool), then fixed where it
  read wrong (the jaguar's rosettes read as glyphs, the meerkat's dark ears as a second pair of eyes, the macaque's
  dark saddle as a hole, the proboscis monkey's belly as a plank, the chameleon as a box, the blue-ringed octopus's
  rings as goggles, detached tongue forks and octopus arms, the manta floating, three size budgets).
- Part 1 (000026–000050): the big cats, foxes, raccoon, otter, meerkat, binturong, hyena (low hindquarters and a tall
  `torso`), the apes on their knuckles, lemur, macaques, tarsier (a hopper; `pupil` key added), the rhinos, tapir
  (`trunk_1`/`trunk_2`), okapi, llama, alpaca, camel.
- Part 2 (000051–000075): moose (palmate antlers), reindeer, bison (shaggy `torso`), Highland cattle (one eye under
  the fringe), kangaroo and squirrel (hoppers), wombat, platypus (a swimmer with flippers), echidna, sloth (crawling on
  its arms), anteater, pangolin, beaver; the birds with `wing_l` slabs, `leg_l` (+ `shin_l` on the walkers) and
  `foot_l`.
- Part 3 (000076–000100): paradise bird, Komodo dragon and cobra (forked `tongue`), chameleon, iguana, gecko and
  salamander (sprawlers), crocodile (`jaw`), tortoise, poison frog (clapperboard legs), the whales, narwhal (the tusk
  after the mirror), beluga (a `neck`), manatee, walrus (`tusk_l`, `jaw`), shark, manta, clownfish, the octopuses,
  butterfly, moth, beetle.
- Briefs: size, parts, personality / pose / expression, a Motion section (plan, actions, the sections the rig drives),
  the proportions table and the background line regenerated from each model; motions set in animal.json.
- Renders: 000026–000028 complete at LOW (stills, rig check PASS, loops); 000029–000100 stills, rig and rig check
  (phase A), the loops and the LOW cards after (phase B: `vf.py rig <code> --force`, `vf.py final <code> --low`,
  `vf.py package <code> --low`); the GPU was shared with two games, so every frame rendered about 15× slower than
  usual. The old loop frames, cards and lineups are kept in `_system/cache/before-2026-11-22/`.
- **Second pass** (owner: "the gemini design model is slightly different with my 1-25 design logic ... the kangoroo
  body should separated from upper and bottom body while the upper body smaller ... the shape i see is still deformed
  a bit"): the 100 models measured (head / body width, height and volume, leg thickness and length, section boxes);
  the outliers against 000001–000025 reworked: kangaroo (lower `body` + smaller `torso`), white and Javan rhinos,
  tapir, camel (humps, head, neck), okapi, llama, reindeer, Highland cattle (bigger heads), orangutan (flat flanged
  face), meerkat (long snout), cassowary (rounded body), hornbill (upright). The loop and card renders were stopped and
  restarted after it so only the final models are rendered.
- Renders finished after the second pass (the GPU free again): stills, rigs (all 75 rig checks PASS), loops and LOW
  cards; 11 Indonesian cards that never built (names with the English in brackets, one fact too long, 000060 named
  after the pangolin) fixed and packaged; lineups and before/after sheets per 25 rewritten; registry rebuilt;
  `vf.py verify`: only the three engine files changed before this work and awaiting the owner's relock.
- **The owner's four fixes:** the clouded leopard's clouds as irregular blotches (`cloud_in` key), the meerkat upright
  again as a sentry (lower body, smaller chest, tucked arms, tail tripod; plan `sitter`), the gorilla in a cool dark
  grey (two tries: a warm grey rendered brown), the king cobra rebuilt (tiered coil, hood facing the front, bigger
  head); all four rendered at LOW (stills, rig check PASS, loops, cards), lineups and registry refreshed.
- **Meerkat:** the body one single upright block (owner), re-rendered at LOW (rig check PASS, loops, cards).
- **Jaws, clapperboard legs, fish tails** (owner): `vf_rig.py` gains the clapperboard for L-shaped hind legs (hop and
  walk) and the side-to-side tail (`motion.options.tail_side`, shark and clownfish); twelve big-mouthed animals get a
  separate `jaw` and the `yawn`; the meerkat hops. Every rig went stale with the engine change: all 100 re-rigged with
  their loops; stills and LOW cards of the changed animals re-rendered. `vf_rig.py` now differs from the lock as well
  (the owner relocks after seeing the loops).
- **The jaw edit undone** (owner): the twelve models and their actions restored (the lion and the tiger from the last commit); yawning only on the hippo, crocodile, shark and walrus, which had a separate jaw already.
  The twelve re-rendered (stills, force-rigged with rig check PASS, loops with no yawn left, LOW cards); lineups of all four batches, the before/after sheets and the registry rebuilt; `verify`: only the four lock FAILs (`vf_standards`, `vf_color`, `infographic`, `vf_rig`), waiting for the owner's relock.

## 2026-11-24 · voxel.bat overhaul (Claude)
- Merged origin/main (render menu v2, `animal_path.txt`; two conflicts in WORKLOG and `stock.py` resolved by keeping both).
- `_system/studio/render/` moved to `_for human_/` (`voxel.bat`, `Voxel Fauna · How to Use.md`, `STATUS.md` = the generated status); the data beside the script is `_for human_/module/` (`header.txt`, `settings.json`, `options.json`, `python_path.txt`, `README.md`); `render_cli.py` renamed `studio.py`.
- `studio.py`: settings table (paths, export copy, render, look), rebindable hotkeys, single-key home screen, ASCII header, export copy job (`render_jobs.collect_many`: masters, GIF, stock JPEG, PDFs, zip, CSVs; layout animal/flat/type; overwrite newer/always/never; fallback `_temp/`), approve job (type `approve`), new animal, tools, open folder, help; command line `collect`, `approve`, `set`, `get`, `vf`, `verify`, `doctor`, `new`.
- `vflib.py`: `HUMAN`, `MODULE`, `TEMP_DIR`, `read_settings`, `write_settings`; Blender found by `find_blender()` (settings, then the old text file); animals folder from `paths.animals`. `vf.py` and `stock.py` only changed messages and the status file path.
- Docs updated: CLAUDE.md, README, STRUCTURE, key-prompt, the skill, 01 Guide, 02 Animals and 05 Publish READMEs, `.gitignore` (module data and `_temp/`).

## 2026-12-05 · Voxel Isometric (Claude, the owner's list)
- **Restructure:** `02 Animals` → `02 Voxels/01 Fauna` (moved with PowerShell: Git Bash was refused while a shell stood inside
  it), `02 Voxels/02 Flora` added; `_system/data/categories.json` (categories), `vflib` (`VOXELS`, `CATEGORIES`,
  `category_of`, `template_dir`, `volumes`, `registry_path`), `vf.py new --category`, `list`/`STATUS.md` with the category,
  `paths.animals` → `paths.voxels` (`VF_VOXELS`), every doc and per-item brief re-pointed (the briefs got `Category: fauna`).
- **Key prompt:** `key-prompt.md` → `_for human_/key-prompt.md`, rewritten with a category switch (Part A common, B fauna,
  C flora, D any other kind).
- **Logo:** `nilant-wordmark-*.svg` deleted, `package._nilant` and the card front's top-right logo removed, the cover's
  byline and `brand.json` cleaned, the 200 cards rebuilt from the cached plates (`studio.py package all --parts card_en,card_id
  --force`). The standards lock was not refreshed (it already differed in four files since 2026-11-21).
- **Publishing:** `stock.CSV_FORMATS` (the Stock.rar format: Adobe quote-all in the volume file, CRLF; Shutterstock
  `Filename,Description,Keywords,Categories,Editorial,Mature content,illustration`, LF, `Animals/Wildlife,Arts`), `publish.py`
  (volume CSVs, Gumroad zips by version, the listing), `vf.py publish`, `gumroad.json` (versions and prices),
  `registry.py` (three platforms, a Volumes sheet for Gumroad). The 202 generated CSVs are byte-identical to the owner's.

## 2026-12-06 · Records only: Fauna volume 2 and Flora volume 1 (Claude, the owner's prompt)
- **Asked:** "create 101-201 fauna records and 1-100 flora records. just create the records first and its mds. the model is later
  prompted but not now." Codes are one running number, `000101` is the Saguaro, so the records are `000102`–`000201` (fauna, 100) and
  `000202`–`000300` (flora, 99; with the Saguaro that is the 100 of volume 1). See the DECISIONS row of today.
- **Fauna (100):** 000102 Leopard … 000201 Common Cuttlefish: carnivorans, hoofed and heavy mammals, primates, small mammals, marsupials,
  a bat, a sirenian, birds, lizards, snakes, a crocodilian, a turtle, amphibians, fish and sharks, insects, arachnids, a crustacean and a
  cephalopod, each on one of the body plans of the production skill (motion plan and actions set in `animal.json → motion`).
  **Flora (99):** 000202 English Oak … 000300 Pumpkin: broadleaf trees, conifers, palms and cycads, cacti, succulents, carnivorous plants,
  flowers, water plants, shrubs, ferns, grasses and crops, on the plant plans of Part C (tree, conifer, palm, cactus, rosette, flower,
  bush, grass, stalk, groundfruit, trap, fern, pad; all `sitter` + idle).
- **Made with a throwaway generator** (not in the repo): compact per-species data (names, palette, card copy, stats, brief) turned into the
  five files per item and validated with `vf.check_animal` (limits, palette vs brief, background contrast ΔE ≥ 20, card fit): 199 records,
  0 errors. The template's `blender/model.py` stub was removed from each new folder so `verify` does not read a placeholder as a model.
- **Open (the research step, per item):** read the species page and the IUCN assessment and replace sources 1–2; verify every figure and
  the IUCN code (the ones I was least sure of carry a line in `notes`); fill `conservation.assessed` and `trend`; then the models, one at a time.
  No photographs: removed for every item (owner), so the new records have no photo sections. The Indonesian copy (`i18n.id`) was generated the same day.
  `i18n.id` is a draft translation of the unverified English copy for all 199 (checked against the card limits and the 9x16 fact box); re-translate any line whose English changes in the research step.
## 2026-12-06 · Fauna (Nilant): the animals of the Nilant videos in the voxel style (Claude, the owner's prompt)
- **Asked:** a new folder "Fauna (Nilant)" listing the fauna Nilant uses, generated in the voxel style, rigged and animated with the poses
  a Nilant video needs; no card text and no over-description; the deliverable is the `.blend`; LOW render previews to look at.
- **The list** came from Nilant's code (`explained-by-nilant/_system/studio/blender`: `nilant_beasts`, `nilant_props`, `nilant_world`,
  `sets/arctic`, `nilant_live.bird`) and the acts its sets ask of each animal (`L.creature(..., act=...)`): 28 animals, `000301`–`000328`
  in `02 Voxels/03 Fauna (Nilant)/` (README there: code, animal, actions, the Nilant builder it replaces and the sets that use it).
- **Category `nilant`** (`_system/data/categories.json`, `"internal": true`, `"motion_engine": "vf_rig_video.py"`): `vflib.is_internal`,
  `public_keys`; `vf.py check` asks an internal item for names, look, model and motion only; registry, publish, register, stock, overview
  and the fauna batches skip it; previews render the 1:1 still only; `vf.py lineups --category nilant` writes the stills, rig check,
  motion and one all-actions GIF per animal into its `_preview/`.
- **Models:** the six Voxel Fauna already has (lion, elephant, zebra, giraffe, polar bear, red fox) copied in a neutral pose (standing
  square, the head straight ahead, symmetric: a set turns and moves them); rabbit, frog, octopus on the fauna shapes in Nilant's colours;
  19 new (Niyu the golden retriever, deer, turtle, camel, brown bear, seal, pigeon, fish, honey bee, owl, cat, horse, duck, dog, sheep,
  cow, pig, chicken, gull), in Nilant's colours as hexes, each inside its size budget, `check` 0 errors.
- **Motion:** `_system/studio/blender/vf_rig_video.py` (new, not locked) = `vf_rig.py` untouched plus five acts named after Nilant's:
  graze (neck and head down, nibble, chew, glance; an elephant plucks with its trunk), trot, peck, look (a lion turns with its mane),
  paddle (a duck afloat); every action keyed at `motion.fps` = 60 (frame counts scaled from 24 fps, same seconds). The Voxel Fauna rigs
  are not affected (their rig state still hashes `vf_rig.py` alone).
- **Built and checked:** all 28 built, rigged and looped at LOW at 60 fps; rig check PASS on all 28 (6 to 19 bones). Every action was
  reviewed frame by frame and fixed where it read wrong: the elephant's graze became the trunk pluck, the neckless grazers (cow, pig,
  sheep) dip 40°, the lion's mane copied with the fauna's camera turn was set straight, the deer's dark back moved to its top face.
  `vf.py verify`: nothing on `000301`–`000328`; its 105 problems all predate this work (5 locked files changed since 2026-11-21, 100
  Voxel Fauna animals without reference photos). For the owner: `02 Voxels/03 Fauna (Nilant)/_preview/` (illustrations, rig check,
  motion GIF, `actions/` one GIF per animal with all its actions). Open: the deer's and horse's grazes stop at mid-leg height (the neck
  is short for the legs); the owner's look decides whether that needs a longer neck or a deeper bend.
## 2026-12-06 · Fauna (Nilant): neutral faces, Voxel Fauna shapes, the manes, codes N-001 (Claude, the owner's two prompts)
- **Asked:** "the voxel animal for nilant shouldnt be having the expression face … horse and zebra, i think the neck is ugly …
  the cat also ugly formatted. some animals not in my style of voxel fauna. fix it"; then "the horse and zebra hair is ugly
  formatted, fix them. then also the folder inside fauna for nilant should start from N-001 (nilant 001)".
- **Faces:** every face is plain black square eyes (2 x 2, 1 x 1 on a head five wide or less, white on the bee): the lion's,
  elephant's, giraffe's, turtle's, bears', rabbit's, frog's, fish's, bee's, octopus's, owl's, duck's and fox's whites, glints,
  pupils, lashes, smiles and mouth lines removed; unused palette keys dropped.
- **Models on Voxel Fauna shapes (11 rebuilt):** Niyu as Nilant's own model (`forma/niyu.forma`: white, black and orange
  calico); the deer on the reindeer; the camel on the Bactrian camel; the pigeon on the puffin; the cat on the big cats; the
  dog on the wolf; the sheep on the mountain goat; the cow on the highland cattle; the pig on the hippo and wombat; the zebra
  and horse on `000025 · Plains Zebra` with the neck straight and upright and the head held level in front of its top. The
  manes: the zebra's the fauna zebra's striped brush (three wide, over the top of the neck and down its back); the horse's a
  slim dark crest lying along the back and top of the neck with the neck's back edge dark, on over the poll to a forelock
  (a first try with the zebra's full brush read as a dark slab behind the head).
- **Codes `N-001`–`N-028`** (the old order; `000301` → `N-001` … `000328` → `N-028`): `categories.json` → nilant
  `code_prefix` "N-", `code_digits` 3; `vflib.code_format(key)`, `animal_dirs` globs each category's own pattern,
  `next_code(key)` counts per prefix (the sold categories go on at `000301`, Fauna (Nilant) at `N-029`); `vf.py new` passes
  the category. Each item's built files were removed, the code set in `animal.json` (with a history line) and the model's
  docstring, the folder renamed, the old preview cache and action GIFs dropped, then all 28 rebuilt.
- **Built and checked:** all 28 built, rigged and looped at LOW (rig check PASS 28/28); the loops of the rebuilt models
  reviewed frame by frame (Niyu, zebra, horse, deer, camel, pigeon, cat, dog, sheep, cow, pig); `vf.py lineups --category
  nilant` rewrote `_preview/` (illustrations, rig check, motion, 28 action GIFs named `N-0NN · …`). `vf.py verify`: 105
  problems, the same as before and none on `N-001`–`N-028` (5 locked files changed since 2026-11-21, 100 Voxel Fauna
  animals without reference photos). Docs: CLAUDE.md, `02 Voxels/README.md`, the Nilant README, SKILL.md, DECISIONS.
- **Open:** the owner's look at `_preview/`; on the OK, `vf_rig_video.py` into the lock. The deer's and horse's grazes still
  stop near mid-leg (the necks are short for the legs).
- **Locked** (owner: "yes looks good. lock now"): `vf_rig_video.py` added to `vflib.LOCKED_FILES` and locked alone with the new
  `vf.py lock "..." --only <file>` (it updates only the files named and records the lock under `partial` in
  `standards.lock.json`; `verify` names each file's own lock date). The five files changed since the lock of 2026-11-21 were
  not relocked (they wait for the owner's look). `vf.py standards --write` run; `verify`: 105 problems, as before.
- **Relocked** (owner: "relock"): `vf.py lock "..."`, every locked file (10) at its current state, standards v2.3 dated
  2026-12-06; `vf.py standards --write`. `verify`: 100 problems, all Voxel Fauna 000001–000100 without reference photographs
  (`assets/photos/` emptied in the working tree before this session).
