# 03 Fauna (Nilant) · animal assets for the Nilant videos

The animals Nilant's sets and model library use (`../Nilant`, `explained-by-nilant`), remade in the Voxel Fauna style,
rigged and animated for its 60 fps footage (owner, 2026-12-06). **Internal:** the deliverable is each animal's rig,
`blender/<code> · <Name> · Rig.blend` (with `· Rig.glb`). No cards, no card text, no documents, no stock, no Gumroad, no
registry; `vf.py publish`, `register`, `stock` and `registry` skip this folder.

- **Pose:** neutral (standing square, the head straight ahead, both sides alike), so a set can turn and move the animal.
- **Face:** neutral (owner, 2026-12-06): plain black square eyes, as Nilant draws them; no whites, glints, brows, lashes,
  mouth lines or smiles.
- **Shape:** each on the nearest Voxel Fauna animal (owner, 2026-12-06: "some animals not in my style of voxel fauna"):
  the deer on the reindeer, the camel on the Bactrian camel, the dog on the wolf, the sheep on the mountain goat, the cow
  on the highland cattle, the cat on the big cats, the pigeon on the puffin; the zebra's and horse's necks straight and
  upright, the head held level in front of the top of the neck and the mane as the Voxel Fauna zebra's (owner,
  2026-12-06: "the horse and zebra hair is ugly formatted"): the zebra's an upright striped brush three voxels wide over
  the top of the neck and down its back; the horse's a slim dark crest lying along the back and top of the neck, the
  neck's back edge dark on both sides, running on over the poll to a forelock.
- **Codes:** `N-001`, `N-002`, ... (owner, 2026-12-06: "should start from N-001"; `categories.json` → `code_prefix`), the
  folder's own count, outside the running six-digit number of the sold categories; the files follow it
  (`N-001 · Niyu · Rig.blend`).
- **Colours:** Nilant's own for each animal, as hexes; the six animals Voxel Fauna already has keep its model and colours.
- **Motion:** the approved library of `vf_rig.py` plus the video acts of `_system/studio/blender/vf_rig_video.py`
  (graze, trot, peck, look, paddle), keyed at `motion.fps` = 60; approved and locked (owner, 2026-12-06: "yes looks
  good. lock now"). Nilant's acts map as: walk = walk, trot = trot,
  graze = graze, rest = idle, peck = peck, hop = hop, swim = swim (a duck: paddle), fly = flap.
- **Build:** `python _system/studio/scripts/vf.py preview <code>` (the .blend, LOW stills, the rig, the loops);
  `vf.py lineups --category nilant` (the sheets in `_preview/`); a new animal: `vf.py new "<Name>" "<Genus species>"
  --category nilant`. The loops are previews only (`_system/cache/preview/<code>/anim/`, 12 fps GIFs).

| Code | Animal | Actions (besides pose) | Replaces in Nilant · used in |
|---|---|---|---|
| `N-001` | Niyu (Nilant's mascot: white with calico patches, as `forma/niyu.forma`) | idle, walk, trot, look, sniff | `nilant_beasts.niyu` · brand |
| `N-002` | Lion | idle, walk, look | `nilant_beasts.lion` · animals (rest) |
| `N-003` | African Elephant | idle, walk, graze, fan | `nilant_beasts.elephant` · animals (graze) |
| `N-004` | Zebra | idle, walk, trot, graze | `nilant_beasts.zebra` · animals (graze) |
| `N-005` | Giraffe | idle, walk, graze | `nilant_beasts.giraffe` · animals (graze, walk) |
| `N-006` | Deer | idle, walk, trot, graze, look | `nilant_beasts.deer` · animals, earth (graze, walk, rest) |
| `N-007` | Turtle | idle, walk, look | `nilant_beasts.turtle` · animals (walk) |
| `N-008` | Camel | idle, walk, look | `nilant_beasts.camel` · history (walk) |
| `N-009` | Brown Bear | idle, walk, sniff, look | `nilant_beasts.bear` · earth (walk) |
| `N-010` | Polar Bear | idle, walk, sniff | `sets/arctic.polar_bear` · arctic |
| `N-011` | Seal | idle, waddle, swim, look | `sets/arctic.seal` · arctic |
| `N-012` | Pigeon | idle, peck, hop, flap, look | `nilant_beasts.pigeon` · city, mind (peck) |
| `N-013` | Rabbit | idle, hop, graze, look | `nilant_beasts.rabbit` · earth, farm (hop) |
| `N-014` | Frog | idle, hop, look | `nilant_beasts.frog` · farm (rest) |
| `N-015` | Fish | idle, swim | `nilant_beasts.fish` · berg, earth, lakeice (swim) |
| `N-016` | Honey Bee | idle, flap | `nilant_beasts.bee` · farm (fly), hive, alexandria (rest) |
| `N-017` | Octopus | idle, walk, look | `nilant_beasts.octopus` · lineup |
| `N-018` | Owl | idle, flap, look | `nilant_beasts.owl` · lineup |
| `N-019` | Cat | idle, walk, trot, look | `nilant_beasts.cat` · farm, lineup (rest, walk) |
| `N-020` | Horse | idle, walk, trot, graze | `nilant_props.horse` · farm (graze), farmsnow (walk) |
| `N-021` | Duck | idle, paddle, waddle, peck, flap | `nilant_props.duck` · city, earth, farm (swim), maptable (rest) |
| `N-022` | Dog | idle, walk, trot, look, sniff | `nilant_props.dog` · farm, mind (trot), geneva (rest) |
| `N-023` | Sheep | idle, walk, graze | `nilant_world.sheep` · farm |
| `N-024` | Cow | idle, walk, graze | `nilant_world.cow` · farm |
| `N-025` | Pig | idle, walk, graze, sniff | `nilant_world.pig` · farm |
| `N-026` | Red Fox | idle, walk, trot, look, sniff | `nilant_world.fox` |
| `N-027` | Chicken | idle, peck, hop, flap | `nilant_world.chicken` · farm |
| `N-028` | Gull | idle, flap, look | `nilant_live.bird` · the birds circling over the sets (fly) |
