# Donut SMP Money Farms — Cheap, Advanced & Compact Redstone Designs

Seven redstone farm designs for the current Donut SMP economy. All are **cheap to build, compact, and profitable**. Prices are top buy-order prices (Nov–Dec 2026) — always re-check `/orders` before a big build, as prices move. Farms only run while you're nearby (loaded), so AFK within 24–128 blocks.

> **How selling works now:** `/shop` is gone. `/sell` fills live buy orders (tax-free for the seller). `/orders` shows what buyers pay and how deep the demand is. `/ah` is for listing rare items at your own price. Buy inputs via `/orders` (cheaper than the AH). Macros/auto-clickers are banned — everything here is vanilla redstone.

---

## At a glance

| # | Farm | Product | Price | Est. income/hr | Build cost | Size | AFK? |
|---|------|---------|-------|---------------|------------|------|------|
| 1 | Portal Gold Farm | Gold nuggets | $293 | ~$30–60K | Cheap | Compact | Yes |
| 2 | Wither Skull Farm | Wither skulls | $37.6K | ~$225–300K | Cheap | Compact | Semi |
| 3 | Auto-Bartering | Soul Speed books/boots, pearls | varies | ~$100K+ | Cheap* | Compact | Yes |
| 4 | Kelp Factory | Dried kelp blocks | $730 | ~$40–80K | Cheap | Compact | Yes |
| 5 | Chest Minecart Crafter | Chest minecarts | ~$900 profit | ~$90–180K | Cheap* | Tiny | Yes |
| 6 | Cleric XP Hall | XP bottles | $4K | ~$50K+/session | Cheap | Compact | Active |
| 7 | Stacked Sugarcane | Sugar cane / Paper | ~$442 cane top order* / $130 paper buy | ~$137–464K | Cheap | Compact (stacked) | Yes |

\* Farms 3 & 5 need gold ingots / chests + minecarts (buy via `/orders`).

---

## 1 · Portal Piglin Gold Farm — "The Money Printer"

**~$30–60K/hr · Fully AFK · Compact · Difficulty: Easy–Medium**

Gold nuggets have the deepest buyer pool on the server (~1.9M wanted near top price), so you can sell all day without crashing the price.

### How it works
Zombified piglins spawn **inside lit nether portal blocks in the Overworld**. Each portal block gets random ticks; on Normal difficulty each has a **0.1% chance per tick** to spawn a piglin at the bottom of the portal. Bigger portal = more blocks = more rolls = more piglins. Piglins wander off the platform, fall into a kill chamber, and hoppers collect the drops (0–2 nuggets each, plus flesh and rare golden swords).

> **Key mechanic:** Gold *ingots* only drop on **player** kills, but nuggets drop regardless. Since nuggets are the money, a fully automatic lava/fall kill chamber is perfect — no looting needed.

### Build steps
1. Pick a spot in the Overworld (underground is ideal — keeps the mob cap free and hides the farm).
2. Build a medium portal (~10×10 interior, ~300 obsidian). Light it.
3. Platform around the portal with a drop at the edge. (Turtle eggs act as a magnet — piglins pathfind toward them, herding them to the drop.)
4. Kill chamber below: a ~23-block drop into **lava** or onto **magma blocks** (or entity cramming).
5. Hoppers under the kill chamber → chest. Optional hopper sorter to split nuggets from flesh/swords.
6. AFK within 24–128 blocks.

### Income
~150 nuggets/hr × $293 ≈ **$44K/hr**, plus flesh/swords (smelt swords into nuggets). Scale with a bigger portal or a second portal feeding the same chamber. **Pro move:** craft nuggets into ingots (9:1) and feed Farm #3 for a zero-input money loop.

---

## 2 · Wither Skeleton Skull Farm — "The Jackpot"

**~$225–300K/hr · Semi-AFK · Compact · Difficulty: Medium**

The highest-value item on the server. Skulls are rare, but at $37.6K each even a slow drip is serious money.

### How it works
Wither skeletons only spawn **inside nether fortress bounding boxes** at light level **0–7**. A skull drops at a **2.5% base rate**, but **Looting adds +1% per level** → Looting III = **5.5%** (more than double). The skull **only drops if a player (or tamed wolf) lands the kill** — fall/lava/wither-rose kills drop nothing. So the farm funnels skeletons to a spot where you tap them once with a Looting III sword.

> **Non-negotiable:** Get **Looting III** first. Without it: ~40 kills/skull. With it: ~18. It doubles your money.

### Build steps (drop-tube design)
1. Find a fortress. Use `F3 + G` (Java) to see chunk borders / fortress bounding box.
2. **Spawn-proof** the rest of the fortress with slabs/buttons so the mob cap is forced onto your platforms. Keep only your kill area dark (light 0–7).
3. Build a spawning platform (~20×20 solid blocks) inside the bounding box.
4. Funnel spawns into a **drop tube** — they fall ~22 blocks to land at **1 HP** (not dead).
5. Stand at the bottom and hit each skeleton **once** with Looting III.
6. Hoppers under the kill spot collect coal, bones, skulls.

### Income
~7 skulls/hr × $37.6K ≈ **$263K/hr**, plus coal/bones. The simpler "light-suppression box" (3–5/hr) still clears $113–188K/hr. **Full-AFK upgrade:** a **trident killer** deals player-attributed damage automatically, so skulls drop while you're away.

---

## 3 · Auto-Bartering Station — "The Alchemist"

**~$100K+/hr · Fully AFK · Compact · Difficulty: Medium–Advanced**

Turn gold ingots into premium drops automatically. The most "advanced redstone" build here — hopper-fed piglins, timed feeding, output sorting. Pairs with Farm #1.

### How it works
Throw a gold ingot to an adult piglin; it **examines it for 6 seconds**, then throws a random item from the bartering loot table. Cycle ≈ 6.05s → **~595 trades/hr per piglin**. Jackpots: **Soul Speed books (1.07%)** and **Soul Speed iron boots (1.71%)** — *only* obtainable through bartering, so they sell for a premium. Also ender pearls (2.13%, 2–4 each), quartz, obsidian, crying obsidian, iron nuggets.

> **Myth-bust:** Bartering does **not** drop netherite scrap. The money is Soul Speed gear + pearls. Build the pen **in the Nether** or the piglin zombifies.

### Build steps
1. Small pen in the Nether (glass/fences or a boat) so the piglin can't wander.
2. **Hopper** above the pen drips gold ingots in (or a dispenser on a clock).
3. Hoppers under/around the pen catch thrown items.
4. **Hopper sorter** splits Soul Speed books/boots + pearls (premium chest) from bulk (quartz, nuggets, soul sand).
5. Add more pens — each is another ~595 trades/hr, all fed from one ingot line.

### Income
Profit = (drop value) − (gold cost). Community testing: ~$900K gold → ~$1.5M direct + ~$400K on the AH. Best when gold is cheap (your own gold farm or low `/orders` prices).

---

## 4 · Kelp Block Factory — "The Passive Printer"

**~$40–80K/hr · Fully AFK · Compact · Difficulty: Medium**

Best truly-passive income. ~2M buyers waiting, cheap build, runs itself — including its own fuel.

### How it works
Kelp grows in water via **random ticks** (~14% chance/tick at the tip, ~7.4 blocks/hr per plant, max age 25). An **observer** watches each column's top; when kelp grows into view it fires a **piston** that snaps it off. Broken kelp floats up a **water stream** to **hoppers** → **smokers/furnaces** → dried kelp → a **Crafter block** auto-crafts 9 dried kelp → 1 dried kelp block. Dried kelp blocks are **fuel** (smelt 20 items each), so the factory powers itself.

### Build steps
1. Grid of water columns (e.g. 8×8 = 64 plants), 3–5 blocks tall, **source** water. Plant kelp at each base.
2. At each column top: an **observer** facing the column + a **piston** to break kelp on growth. Wire observer → piston.
3. Water stream along the top carries kelp to a hopper. (Still water on both sides makes cut kelp float up instead of despawning.)
4. Hoppers feed **smokers** (~1 per 100 kelp/hr; 128 plants ≈ 950/hr → ~3 smokers).
5. **Crafter block** (all 9 slots enabled, fed one item type) on a clock crafts dried kelp blocks → hopper → chest.
6. Route a few blocks back as smoker fuel. Fully self-running.

### Income
64 plants ≈ 53 blocks/hr × $730 ≈ **$38K/hr**. 128 plants ≈ 105/hr ≈ **$77K/hr**. Fully AFK. (Column stopped growing? Kelp hit max age — break & replant.)

---

## 5 · Chest Minecart Auto-Crafter — "The Crafter"

**~$90–180K/hr · Fully AFK · Tiny (1 block) · Difficulty: Advanced**

The most advanced redstone here, built on the 1.21 **Crafter block**. Auto-crafts chest minecarts for ~$900 profit each.

### How it works (Crafter mechanics)
The **Crafter** is a 3×3 auto-crafting block. On a redstone pulse it checks its 9 slots for a recipe, consumes one item per used slot, and ejects the result from its front.
- **Shapeless recipe:** chest minecart = 1 chest + 1 minecart (any slots).
- **Slot disabling:** click empty slots to stop hoppers filling them.
- **Hopper feeding:** inserts into the lowest-count matching slot, reading order.
- **Comparator output:** signal = filled/disabled slots (9 = ready) → auto-trigger crafting only when loaded.
- **Pulse crafting:** crafts once per rising edge → use a clock or comparator auto-trigger.

### Build steps
1. Craft a Crafter (5 iron, 1 crafting table, 1 dropper, 2 redstone). Place it facing a **hopper** → chest.
2. Hopper on top, fed from a chest, drips **chests + minecarts** in. Keep the input to *only* these two items.
3. Clock it, or use a **comparator** reading the Crafter (signal 9 = ready) to auto-pulse only when full.
4. Hopper in front catches every chest minecart.
5. Restock the input chest (buy chests/minecarts via `/orders`).

### Income
~$900 profit each. At ~100–200/hr ≈ **$90–180K/hr**. The limit is **order volume**, not the machine — check `/orders` depth before scaling. This same Crafter tech auto-crafts kelp blocks, bone meal, and bone blocks.

---

## 6 · Cleric XP Bottle Hall — "The Discount"

**~$50K+/session · Active (restock 2×/day) · Compact · Difficulty: Medium**

A trading hall, not a mob farm. Bottles o' enchanting sell for $4K with 1.45M buyers. The trick: a cured villager's permanent discount.

### How it works
Bottles o' enchanting **can't be crafted or filled** — only a **Master Cleric** sells them. Let a **zombie infect your cleric**, then cure it (splash **Potion of Weakness** + **golden apple**). The cured villager gives a **huge permanent discount** (~1 emerald/trade). Buy for ~1 emerald, sell for $4K.

### Build steps
1. Get clerics (breed/transport), give them **brewing stands**, level to **Master** by trading.
2. Trap a cleric where a zombie can hit it → it becomes a **zombie villager**.
3. Splash **Potion of Weakness**, feed a **golden apple** → cured cleric with permanent discount.
4. Cure each cleric once (discount stacks up to a cap).
5. Buy out XP bottle trades, `/sell` the bottles. Restock 2×/day — more clerics = more volume.

### Income
~1 emerald cost vs $4K sell. **Check both prices first** — if emeralds spike above the bottle price, the margin dies.

---

## 7 · Stacked Sugarcane Paper Farm — "The Silent Stack"

**~$137–464K/hr depending on cane orders · Fully AFK · Compact (stacked 5-high) · Difficulty: Easy–Medium**

**Verdict: yes, build it — and sell raw cane into `/orders` or paper, whichever book pays more that day.** Zero purchased inputs, works underground, stacks vertically so the footprint stays tiny. The catch is market depth: paper demand is real but far thinner than gold or kelp, so compact-and-stacked beats the giant flying-machine farms.

### How it works
Sugarcane only grows on dirt/sand **directly beside water**, maxes at **3 blocks tall**, grows on **random ticks** (~18 min per new block per plant ≈ 3.3 cane/hr/plant), needs **no light** — so it can run hidden underground near your base. It **can't be bonemealed on Java** (Bedrock only). An **observer** watches the empty spot where block #3 will grow; the instant it appears, the observer pulses and a **piston** at block #2 height snaps off blocks #2 and #3. The planted base is never touched, so it replants itself forever: **plant once, harvest forever**.

> **The librarian trap:** Generic guides say "trade paper to librarians for emeralds." At live Donut prices that's a loss — 24 paper is worth ~$9.6K at market prices, and 1 emerald only ~$1.2K (about −87%). **Sell cane or paper directly** — raw cane fills `/orders` buy orders, paper fills paper orders/AH.

### Build steps
1. **Dig underground, near where you AFK.** Cane only grows in loaded chunks, and it needs no light — underground also keeps it hidden from raiders.
2. **Row layout:** a water channel with a dirt row directly beside it (water must touch the dirt horizontally). Cover the water with solid blocks level with the dirt so drops bounce onto the dirt instead of scattering.
3. **Lossless collection:** under each dirt row, lay a rail with a **hopper minecart** — it vacuums cane up *through* the dirt block. End the rail at an unpowered station feeding a hopper + chest. Add a **glass wall** in front of the row so strays bounce back onto the dirt for the minecart.
4. **Harvester per plant:** behind the cane (opposite the water), place a regular **piston** at the height of cane block #2, facing the cane. Put an **observer** directly on top of the piston, facing the cane so it watches block #3's spot. In Java, the observer's pulse triggers the piston below it via **quasi-connectivity** — no dust wiring per plant.
5. **Stack it:** repeat the layer every **6 blocks** (dirt levels at +0/+6/+12/+18/+24). 64 plants × 5 layers = **320 plants** in a body 5 wide × 38 long (≈7×40 dug room). Double-sided rows (two dirt rows sharing one water channel) halve the water/dirt space. Full blueprint below and in [SUGARCANE-DESIGN.md](SUGARCANE-DESIGN.md).
6. **Plant once.** One cane per dirt block. Bases regrow forever.
7. **Two exits — pick daily by checking both order books:** **(A) Raw cane (simplest, default):** let cane pile up in the chest, then `/sell` — it fills cane buy orders tax-free at the full bid price. No crafting step at all. **(B) Paper (advanced):** feed cane into a **Crafter block** (Farm #5 tech): disable 6 slots, leave one row of 3 enabled → 3 cane craft into 3 paper for paper orders or the AH premium. Compare the cane book vs the paper book (top price *and* depth — 1st vs 10th order) and sell into whichever pays more for your volume.

### Income
320 plants ≈ 1,050 cane/hr ≈ 1,050 paper/hr (3 cane → 3 paper, 1:1). **Raw-cane exit:** cane's top order was reported at ~$442 (Nov 28) with tens of millions wanted across the book — if deep orders near that price take your full volume, that's up to ~$464K/hr, but always estimate at a price *below* the top order, because your own selling fills the top bids first and walks the price down. **Paper exit:** $130 buy order ≈ $137K/hr; AH asking prices run $400–467, but reported paper volume is only ~18K/day, so treat AH money as a bonus for part of your output. A 128-plant starter (~422/hr) is enough to test both books before stacking higher. **Don't build the mega version:** flying-machine farms with 30K+ plants exist on Donut and claim $10M/hr — they break constantly on lag, get raided, and flood the paper market until the price dies for everyone. **Cheap variant:** a redstone clock firing whole rows of pistons saves the quartz for observers, but fires on empty stalks and harvests early — noisier, laggier, less output. One Nether quartz run for observers is worth it.

### Blueprint spec — the 320-plant stack (full version: [SUGARCANE-DESIGN.md](SUGARCANE-DESIGN.md))

- **Module:** double-sided — 2 dirt rows (32 plants each) share one central water channel; piston+observer column behind each row. 64 plants/layer × 5 layers = **320 plants**, pitch **6 blocks** (dirt levels +0/+6/+12/+18/+24), body 5 wide × 38 long in a ~7×40 underground room.
- **Per plant (Y relative to dirt):** dirt Y0 with rail + hopper minecart under it (Y−1) · water Y0 beside dirt (source every 7 blocks) · cover Y1 · glass Y2–3 · piston Y2 facing cane · observer Y3 on top of piston (quasi-connectivity, no dust).
- **Collection:** 1 hopper minecart per row (10 total) loops under the dirt; station at the south end (Z32–37) unloads over a hopper into per-layer chests. **Keep powered rails ≥3 normal rails away from the unload hopper** or the cart locks its items and won't deposit.
- **Materials:** 320 pistons, 320 observers, 320 dirt + 320 cane, ~320 rails + ~60 powered rails, 10 hopper minecarts, ~23 hoppers, 5,442 glass (v2 see-through shell/floors), 175 blue ice channel floors, 30 glow lichen (flow-stops + light), 160 cover blocks (in glass total), ≈74 iron blocks, 60 gold, 320 quartz, ~750 redstone. **Litematica file (v2 Glass Edition): `sugarcane-silent-stack-v2.litematic`** (7×31×41 — add the 10 hopper minecarts manually; item-by-item guide in SUGARCANE-DESIGN.md §11). V2: glass tower you can see into, blue-ice floors speed items sliding in water (0.989 slipperiness), waterlogged glow lichen stops the channel water flowing into the station and lights the tower.
- **Build order:** dig room → **one layer first** → test 1 hour (~210 cane expected) → stack layers 2–5 → storage room + ladder shaft. Rate ≈ 211/hr/layer, ~1,050/hr total.
- **Paper corner (optional):** bottom storage room — cane chest → hopper → Crafter (3 slots enabled) → paper chest, comparator auto-trigger.

---

## More options

- **🌸 Wildflower Farm (high-end meta):** Bonemeal a grass block in a **birch forest** → spawns **4–6 wildflowers** on nearby grass (~$10 each = $40–60/bone meal). Needs a birch forest + cheap bone meal. Automate with a dispenser + clock and shulker loaders. **Verify the margin** — bonemealing a *placed* flower is only 1:1, so the grass method is the profitable one.
- **🦑 Ender Pearl Farm (utility):** Compact ender mite + pearl setup in the End. Low-medium money, always useful. Very cheap.
- **🦴 Bone Meal Farm (A-tier):** Two **Crafter blocks** on an observer clock — bones → bone meal → bone blocks (~$500). Needs a bone supply (skeleton farm or purchased skeleton spawner; spawners are a closed, player-traded supply).
- **🗿 Cobblestone Farm (A-tier):** Lava + water generator with piston/hopper collector. Simple, nearly free, steady buyers.
- **💀 Totem / Raid Farm (A-tier):** Bad Omen raids → evokers → totems. Complex but premium.
- **🌿 Nether Wart (~$100) & 🐑 White Wool (~$301):** Cheap, slow, fully passive background income.

---

## Redstone 101 — mechanics these farms exploit

- **Random ticks & portal spawning:** Plants/portals act on random ticks, not timers. Kelp tip ~14%/tick; portal block 0.1%/tick (Normal). More blocks = more rolls = faster.
- **Mob spawning:** Light 0–7, within 24–128 blocks of a player, despawn >128. Nothing spawns within 24 blocks. Mob cap is shared — spawn-proof (slabs) everywhere but your farm to force spawns onto it. Wither skeletons also need a fortress bounding box.
- **Hoppers:** Move 1 item / 3 redstone ticks (~6.7/sec, ~24K/hr max). Pull from above, push to the faced container. A **hopper sorter** (hopper locked by a comparator reading a partially-filled container) splits items by type.
- **Observers & pistons:** Observer pulses when the faced block updates. Observer → piston = auto-harvest (kelp factory).
- **Sugarcane & quasi-connectivity:** Cane grows beside water to max 3 blocks on random ticks — no light needed, no bone meal on Java. Observer on top of a piston watches where cane block #3 will appear; its pulse powers the block above the piston, and Java's **quasi-connectivity** fires the piston anyway, breaking #2 + #3 while the base regrows. A hopper minecart under the dirt collects drops through the block itself (Farm #7).
- **Dispensers & clocks:** Dispenser fires contents on pulse (bone meal, ingots, shears). A redstone clock repeats pulses. The Crafter crafts once per rising edge, so clocks keep it cycling.
- **Crafter block (1.21):** 3×3 auto-crafter. Disable slots to control placement. Comparator reads filled/disabled slots (9 = ready) for auto-triggering. Powers Farms #4 and #5.
- **Looting & kill attribution:** Rare drops (skulls, ingots) need a **player kill**. Looting +1%/level to skull rate (2.5% → 5.5% at III). Fall/lava kills get no rare drops — why the skull farm needs you (or a trident killer) but the gold farm doesn't.
- **Bartering & curing:** Piglin examines 6s then drops a weighted item (~595/hr/piglin). Curing a zombie villager (weakness + golden apple) = permanent trade discount.

---

## How to get paid

1. `/sell` — fills buy orders, **tax-free for you** (the 2% tax hits the buyer). Fastest cash-out.
2. `/orders` — check **top price** and **order depth** (how many buyers still want it near that price). Thin depth = your selling crashes the price.
3. `/ah` — list rare singles (skulls, Soul Speed books) at your own price.
4. Buy inputs via `/orders`, not the AH.
5. **Test before scaling:** buy $100–500K of input, run one batch, sell, check profit. A farm isn't profitable until it pays back its build.
6. **Hide your farms** — big farms are raid magnets. Build far out, keep coordinates private, split storage.

---

*Prices reflect live buy-order data (Nov–Dec 2026) and move constantly. Mechanics are Java Edition (Donut SMP is a Java server). Sources: DonutOrders order data & farm rankings, DonutSMP Wiki, Minecraft Wiki (Crafter, Bartering, Bone Meal, Wildflowers, Wither Skeleton), community farm testing (ggwtb, u7buy, Elyxir).*
