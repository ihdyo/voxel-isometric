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

Volume 1 of Flora is 100 plants: the Saguaro (`000101`, the first example plant, modelled and previewed) and 99 more, `000202`–`000300`,
created on 2026-12-06 as **records only**: `animal.json` (status Research), `docs/animal-info.md`, `docs/references.md`,
`docs/voxel-model.md` (the brief) and `overview.md`. There is no `blender/model.py` yet: each model is prompted later with
`_for human_/key-prompt.md` and its brief. Every figure, status and name in these records is a draft from general knowledge, flagged
unverified in the record's `notes` (sources 1 and 2 are lookup pages that were not opened); the research step verifies them.

| Code | Plant | Scientific name | State |
|---|---|---|---|
| `000101 · Saguaro` | Saguaro | *Carnegiea gigantea* | Preview; example, modelled; see its `overview.md` |
| `000202 · English Oak` | English Oak | *Quercus robur* | Research; records only |
| `000203 · Silver Birch` | Silver Birch | *Betula pendula* | Research; records only |
| `000204 · Weeping Willow` | Weeping Willow | *Salix babylonica* | Research; records only |
| `000205 · Sugar Maple` | Sugar Maple | *Acer saccharum* | Research; records only |
| `000206 · African Baobab` | African Baobab | *Adansonia digitata* | Research; records only |
| `000207 · Japanese Cherry` | Japanese Cherry | *Prunus serrulata* | Research; records only |
| `000208 · Banyan Tree` | Banyan Tree | *Ficus benghalensis* | Research; records only |
| `000209 · Olive Tree` | Olive Tree | *Olea europaea* | Research; records only |
| `000210 · Apple Tree` | Apple Tree | *Malus domestica* | Research; records only |
| `000211 · Ginkgo` | Ginkgo | *Ginkgo biloba* | Research; records only |
| `000212 · Jacaranda` | Jacaranda | *Jacaranda mimosifolia* | Research; records only |
| `000213 · Umbrella Thorn Acacia` | Umbrella Thorn Acacia | *Vachellia tortilis* | Research; records only |
| `000214 · Dragon Blood Tree` | Dragon Blood Tree | *Dracaena cinnabari* | Research; records only |
| `000215 · Joshua Tree` | Joshua Tree | *Yucca brevifolia* | Research; records only |
| `000216 · Rainbow Eucalyptus` | Rainbow Eucalyptus | *Eucalyptus deglupta* | Research; records only |
| `000217 · Red Mangrove` | Red Mangrove | *Rhizophora mangle* | Research; records only |
| `000218 · Giant Sequoia` | Giant Sequoia | *Sequoiadendron giganteum* | Research; records only |
| `000219 · Coast Redwood` | Coast Redwood | *Sequoia sempervirens* | Research; records only |
| `000220 · Norway Spruce` | Norway Spruce | *Picea abies* | Research; records only |
| `000221 · Scots Pine` | Scots Pine | *Pinus sylvestris* | Research; records only |
| `000222 · Bald Cypress` | Bald Cypress | *Taxodium distichum* | Research; records only |
| `000223 · Monkey Puzzle Tree` | Monkey Puzzle Tree | *Araucaria araucana* | Research; records only |
| `000224 · Douglas Fir` | Douglas Fir | *Pseudotsuga menziesii* | Research; records only |
| `000225 · Western Red Cedar` | Western Red Cedar | *Thuja plicata* | Research; records only |
| `000226 · Bristlecone Pine` | Bristlecone Pine | *Pinus longaeva* | Research; records only |
| `000227 · Cedar of Lebanon` | Cedar of Lebanon | *Cedrus libani* | Research; records only |
| `000228 · Italian Cypress` | Italian Cypress | *Cupressus sempervirens* | Research; records only |
| `000229 · Coconut Palm` | Coconut Palm | *Cocos nucifera* | Research; records only |
| `000230 · Date Palm` | Date Palm | *Phoenix dactylifera* | Research; records only |
| `000231 · Royal Palm` | Royal Palm | *Roystonea regia* | Research; records only |
| `000232 · California Fan Palm` | California Fan Palm | *Washingtonia filifera* | Research; records only |
| `000233 · Sago Palm` | Sago Palm | *Cycas revoluta* | Research; records only |
| `000234 · Traveller's Palm` | Traveller's Palm | *Ravenala madagascariensis* | Research; records only |
| `000235 · Mango Tree` | Mango Tree | *Mangifera indica* | Research; records only |
| `000236 · Cacao Tree` | Cacao Tree | *Theobroma cacao* | Research; records only |
| `000237 · Wild Strawberry` | Wild Strawberry | *Fragaria vesca* | Research; records only |
| `000238 · Monstera` | Monstera | *Monstera deliciosa* | Research; records only |
| `000239 · Pineapple` | Pineapple | *Ananas comosus* | Research; records only |
| `000240 · Fiddle-leaf Fig` | Fiddle-leaf Fig | *Ficus lyrata* | Research; records only |
| `000241 · Coffee Plant` | Coffee Plant | *Coffea arabica* | Research; records only |
| `000242 · Barrel Cactus` | Barrel Cactus | *Ferocactus wislizeni* | Research; records only |
| `000243 · Prickly Pear` | Prickly Pear | *Opuntia ficus-indica* | Research; records only |
| `000244 · Organ Pipe Cactus` | Organ Pipe Cactus | *Stenocereus thurberi* | Research; records only |
| `000245 · Golden Barrel Cactus` | Golden Barrel Cactus | *Echinocactus grusonii* | Research; records only |
| `000246 · Old Man Cactus` | Old Man Cactus | *Cephalocereus senilis* | Research; records only |
| `000247 · Christmas Cactus` | Christmas Cactus | *Schlumbergera truncata* | Research; records only |
| `000248 · Bunny Ear Cactus` | Bunny Ear Cactus | *Opuntia microdasys* | Research; records only |
| `000249 · Aloe Vera` | Aloe Vera | *Aloe vera* | Research; records only |
| `000250 · Century Plant` | Century Plant | *Agave americana* | Research; records only |
| `000251 · Hens-and-chicks` | Hens-and-chicks | *Sempervivum tectorum* | Research; records only |
| `000252 · Zebra Haworthia` | Zebra Haworthia | *Haworthiopsis attenuata* | Research; records only |
| `000253 · Living Stones` | Living Stones | *Lithops lesliei* | Research; records only |
| `000254 · Welwitschia` | Welwitschia | *Welwitschia mirabilis* | Research; records only |
| `000255 · Snake Plant` | Snake Plant | *Dracaena trifasciata* | Research; records only |
| `000256 · Jade Plant` | Jade Plant | *Crassula ovata* | Research; records only |
| `000257 · Venus Flytrap` | Venus Flytrap | *Dionaea muscipula* | Research; records only |
| `000258 · Giant Pitcher Plant` | Giant Pitcher Plant | *Nepenthes rajah* | Research; records only |
| `000259 · Round-leaved Sundew` | Round-leaved Sundew | *Drosera rotundifolia* | Research; records only |
| `000260 · Cobra Lily` | Cobra Lily | *Darlingtonia californica* | Research; records only |
| `000261 · Sensitive Plant` | Sensitive Plant | *Mimosa pudica* | Research; records only |
| `000262 · Sunflower` | Sunflower | *Helianthus annuus* | Research; records only |
| `000263 · Tulip` | Tulip | *Tulipa gesneriana* | Research; records only |
| `000264 · Dog Rose` | Dog Rose | *Rosa canina* | Research; records only |
| `000265 · Common Daisy` | Common Daisy | *Bellis perennis* | Research; records only |
| `000266 · Sacred Lotus` | Sacred Lotus | *Nelumbo nucifera* | Research; records only |
| `000267 · White Water Lily` | White Water Lily | *Nymphaea alba* | Research; records only |
| `000268 · Giant Water Lily` | Giant Water Lily | *Victoria amazonica* | Research; records only |
| `000269 · Lavender` | Lavender | *Lavandula angustifolia* | Research; records only |
| `000270 · Corn Poppy` | Corn Poppy | *Papaver rhoeas* | Research; records only |
| `000271 · Cornflower` | Cornflower | *Centaurea cyanus* | Research; records only |
| `000272 · Lily of the Valley` | Lily of the Valley | *Convallaria majalis* | Research; records only |
| `000273 · Moth Orchid` | Moth Orchid | *Phalaenopsis amabilis* | Research; records only |
| `000274 · Bearded Iris` | Bearded Iris | *Iris germanica* | Research; records only |
| `000275 · Daffodil` | Daffodil | *Narcissus pseudonarcissus* | Research; records only |
| `000276 · Snowdrop` | Snowdrop | *Galanthus nivalis* | Research; records only |
| `000277 · Foxglove` | Foxglove | *Digitalis purpurea* | Research; records only |
| `000278 · Peony` | Peony | *Paeonia lactiflora* | Research; records only |
| `000279 · Bird of Paradise` | Bird of Paradise | *Strelitzia reginae* | Research; records only |
| `000280 · Corpse Flower` | Corpse Flower | *Amorphophallus titanum* | Research; records only |
| `000281 · Edelweiss` | Edelweiss | *Leontopodium nivale* | Research; records only |
| `000282 · Hibiscus` | Hibiscus | *Hibiscus rosa-sinensis* | Research; records only |
| `000283 · Hydrangea` | Hydrangea | *Hydrangea macrophylla* | Research; records only |
| `000284 · Tea Plant` | Tea Plant | *Camellia sinensis* | Research; records only |
| `000285 · Blueberry` | Blueberry | *Vaccinium corymbosum* | Research; records only |
| `000286 · Rosemary` | Rosemary | *Salvia rosmarinus* | Research; records only |
| `000287 · Chili Pepper` | Chili Pepper | *Capsicum annuum* | Research; records only |
| `000288 · Tomato Plant` | Tomato Plant | *Solanum lycopersicum* | Research; records only |
| `000289 · Boston Fern` | Boston Fern | *Nephrolepis exaltata* | Research; records only |
| `000290 · Soft Tree Fern` | Soft Tree Fern | *Dicksonia antarctica* | Research; records only |
| `000291 · Staghorn Fern` | Staghorn Fern | *Platycerium bifurcatum* | Research; records only |
| `000292 · Moso Bamboo` | Moso Bamboo | *Phyllostachys edulis* | Research; records only |
| `000293 · Maize` | Maize | *Zea mays* | Research; records only |
| `000294 · Sugarcane` | Sugarcane | *Saccharum officinarum* | Research; records only |
| `000295 · Banana Plant` | Banana Plant | *Musa acuminata* | Research; records only |
| `000296 · Wheat` | Wheat | *Triticum aestivum* | Research; records only |
| `000297 · Rice` | Rice | *Oryza sativa* | Research; records only |
| `000298 · Pampas Grass` | Pampas Grass | *Cortaderia selloana* | Research; records only |
| `000299 · Papyrus` | Papyrus | *Cyperus papyrus* | Research; records only |
| `000300 · Pumpkin` | Pumpkin | *Cucurbita pepo* | Research; records only |
