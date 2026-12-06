# RPG Game — Art & Item Asset Production Backlog

> Purpose: a practical, categorized checklist of the item and UI artwork that should be created or upgraded for the RPG game.
>
> Source of truth: `src/scripts/011/04-data.js` on the repository's default branch. Names below are taken from the current game data. Items marked **verify** are represented indirectly or share an existing icon key; do not invent new gameplay items without checking the code first.

## Art direction and shared production rules

- [ ] Use the same **2D hand-painted, cartoon-realistic fantasy RPG** rendering as the existing goblin/character artwork.
- [ ] Use the character image as a style reference, not as content to copy.
- [ ] No pixel art, no 3D render, no photorealistic photography.
- [ ] Transparent background; clean silhouette; centered object; consistent camera angle, outline quality, light direction, highlights and shadows.
- [ ] Create separate usable icons (or a correctly aligned sheet with a documented grid); do not bake labels, UI frames, text or backgrounds into assets.
- [ ] Keep original item IDs and display names unchanged when integrating artwork.
- [ ] Export transparent PNG masters. Create WebP derivatives only where the game pipeline requires them.
- [ ] Verify every sprite's crop, padding, alpha channel and in-game scale before marking complete.

## 1. Mining resources

### 1.1 Ores — 5 items
- [ ] Copper Ore (`copper`)
- [ ] Iron Ore (`iron`)
- [ ] Silver Ore (`silver`)
- [ ] Gold Ore (`gold`)
- [ ] Mithril Ore (`mithril`)

### 1.2 Additional mining materials — 4 items
- [ ] Coal (`coal`)
- [ ] Crystal Shard (`crystal`)
- [ ] Obsidian (`obsidian`)
- [ ] Crystal Focus (`focus`)

### 1.3 Metal bars and alloys — 8 items
- [ ] Copper Bar (`cbar`)
- [ ] Iron Bar (`ibar`)
- [ ] Silver Bar (`sbar`)
- [ ] Gold Bar (`gbar`)
- [ ] Mithril Bar (`mbar`)
- [ ] Steel Bar (`steel`)
- [ ] Obsidian Alloy (`obsal`)
- [ ] Starsteel Bar (`starsteel`)

## 2. Woodcutting and natural rare resources

### 2.1 Logs — 5 items
- [ ] Oak Log (`oak`)
- [ ] Birch Log (`birch`)
- [ ] Pine Log (`pine`)
- [ ] Ironwood Log (`ironwood`)
- [ ] Elderwood Log (`elder`)

### 2.2 Rare resources grouped with the wood materials data — 2 items
- [ ] Arcane Gem (`agem`)
- [ ] Starstone (`starstone`)

## 3. Fishing

### 3.1 Original fish — 5 items
- [ ] Sardine (`sardine`)
- [ ] Bass (`bass`)
- [ ] Pufferfish (`puffer`)
- [ ] Squid (`squid`)
- [ ] Shark (`shark`)

### 3.2 Additional fish — 8 items
- [ ] Carp (`carp`)
- [ ] Trout (`trout`)
- [ ] Salmon (`salmon`)
- [ ] Tuna (`tuna`)
- [ ] Swordfish (`swordfish`)
- [ ] Abyss Eel (`eel`)
- [ ] Anglerfish (`angler`)
- [ ] Baby Kraken (`kraken`)

## 4. Monster drops and creature materials

- [ ] Slime Gel (`gel`)
- [ ] Hide (`hide`)
- [ ] Wolf Fur (`fur`)
- [ ] Fang (`fang`)
- [ ] Bone (`bone`)
- [ ] Bat Wing (`wing`)
- [ ] Spider Silk (`silk`)
- [ ] Horn (`horn`)
- [ ] Wisp Essence (`wisp`)
- [ ] Magic Core (`core`)
- [ ] Dragon Scale (`scale`)

## 5. Farming, crops and herbs

### 5.1 Crops — 17 items
- [ ] Radish
- [ ] Wheat
- [ ] Herbs
- [ ] Pumpkin
- [ ] Tomato
- [ ] Melon
- [ ] Hay
- [ ] Clover
- [ ] Corn
- [ ] Potato
- [ ] Turnip
- [ ] Cabbage
- [ ] Garlic
- [ ] Strawberry
- [ ] Rice
- [ ] Grapes
- [ ] Apple

### 5.2 Farming consumables / crop-related materials
- [ ] Healing Herb (`herb`) — shared material used in recipes
- [ ] Manure (`manure`)
- [ ] Compost (craftable item; verify its inventory icon)
- [ ] Bone Meal (craftable item; verify its inventory icon)

## 6. Husbandry and animal products

- [ ] Egg (`egg`)
- [ ] Feather (`feather`)
- [ ] Wool (`wool`)
- [ ] Milk (`milk`)
- [ ] Honey (`honey`)
- [ ] Manure (`manure`; reuse the same item art)
- [ ] Goat Milk (`gmilk`)
- [ ] Duck Egg (`duckegg`)
- [ ] Rabbit Pelt (`pelt`)
- [ ] Llama Wool (`llama`)

Animals producing these goods in the current data include Chicken, Sheep, Bees, Cow, Duck, Goat, Pig and Llama. Their creature portraits/sprites are a separate art task from the product icons.

## 7. Tailoring, leatherworking and arcane crafting materials

- [ ] Mana Dust (`mana`)
- [ ] Rune Shard (`rune`)
- [ ] Arcane Essence (`essence`)
- [ ] Thread (`thread`)
- [ ] Cloth (`cloth`)
- [ ] Silk Cloth (`silkcloth`)
- [ ] Leather (`leather`)
- [ ] Cured Leather (`cured`)
- [ ] Pearl (`pearl`)

## 8. Potions, buffs and farming products

Create distinct bottle silhouettes and consistent bottle rendering for:
- [ ] Greater Healing
- [ ] Shield Tonic
- [ ] Attack Tonic
- [ ] Swift Draught
- [ ] Sharp Eye
- [ ] Ironskin
- [ ] Growth Tonic
- [ ] Angler’s Brew

Also verify dedicated icons for farming products:
- [ ] Compost
- [ ] Bone Meal

## 9. Trading goods

- [ ] Grain (`t_grain`)
- [ ] Salted Fish (`t_fish`)
- [ ] Wool Cloth (`t_cloth`)
- [ ] Iron Ingots (`t_iron`)

## 10. Equipment, tools and upgrade icons

Create or review icons for equipment and craftable objects referenced by the game:
- [ ] Weapons: starter and standard weapons, plus the woodcutting class weapons (Oak Bow, Pine Longbow, Elder Warbow, Oak Staff, Birch Stave, Elder Staff, Birch Stiletto, Ironwood Fang).
- [ ] Armor: clothing, leather, fur, silk, plate/mail, brute and dragon-scale armor.
- [ ] Farming tools/upgrades: Wooden Can, Copper Can, Sprinkler, Hand Spreader, Wheel Spreader, Mist Sprayer, Scarecrow tiers, Hoe, Plow, Tractor.
- [ ] Husbandry upgrades: Feed Trough tiers, stalls, Brush, Grooming Kit, Spa Corner, Manure Pile, Compost Bin, Fermenter.
- [ ] Fishing gear/upgrades: Bamboo Rod, Steel Rod, Master Rod, Worms, Bait Box, Chum Barrel, Feather Lure, Glow Lure, Deep Lure.
- [ ] Woodcutting upgrades: Hatchet, Felling Axe, Giant Axe, Hand Saw, Bow Saw, Sawmill.
- [ ] Mining and smithing station/tool icons: inspect current UI and data before adding missing items; do not invent item IDs.

## 11. UI and integration work

- [ ] Replace placeholder/shared icons with the new item artwork while preserving item IDs and gameplay values.
- [ ] Ensure inventory, crafting recipes, shop/trading, fishing, farming, mining, woodcutting and equipment screens use the correct matching icon.
- [ ] Add consistent selected/hover/disabled states only if the UI currently supports them.
- [ ] Check icons at actual inventory size and at enlarged preview size.
- [ ] Confirm transparent edges do not show halos or leftover background pixels.
- [ ] Test all icons in-game and check that no icon is stretched, clipped or assigned to the wrong item.

## 12. Suggested SpriteCook production batches

Use the same style guide and art direction for every batch. Prefer 3x3 item sets; leave unused cells empty and transparent. Keep each batch focused on one material family.

1. [ ] Mining Ores — 5 icons (3x3 sheet)
2. [ ] Mining Crystals & Coal — 4 icons (3x3 sheet)
3. [ ] Metal Bars & Alloys — 8 icons (3x3 sheet)
4. [ ] Wood Logs — 5 icons (3x3 sheet)
5. [ ] Arcane Gem & Starstone — 2 icons (2 icons or a 3x3 sheet)
6. [ ] Fish Set A — 9 icons (3x3 sheet)
7. [ ] Fish Set B — 4 icons (3x3 sheet)
8. [ ] Monster Materials — 9 icons (3x3 sheet; split if needed)
9. [ ] Crops Set A — 9 icons (3x3 sheet)
10. [ ] Crops Set B — 8 icons (3x3 sheet)
11. [ ] Animal Products — 9 icons (3x3 sheet; remaining items in a second batch)
12. [ ] Crafting Materials — 9 icons (3x3 sheet; split if needed)
13. [ ] Potions — 8 icons (3x3 sheet)
14. [ ] Trading Goods — 4 icons (3x3 sheet)
15. [ ] Tools, weapons and armor — separate focused sets by category

## Completion tracking

For each batch, record:
- Source prompt and style reference used.
- SpriteCook model and settings.
- Original exported filename and dimensions.
- Whether background transparency was verified.
- Final in-game asset path and item IDs mapped.
- In-game test result and any corrections needed.

---
Generated as an art-production checklist from the current game data file. Re-check the source file before adding any new item names or IDs.
