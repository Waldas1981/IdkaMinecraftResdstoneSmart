# Sugarcane Paper Farm — Full Blueprint ("The Silent Stack")

**320 plants · 5 stacked layers · ~1,050 cane/hr · underground, hidden, zero inputs**
Companion to Farm #7 in [FARMS.md](FARMS.md) / index.html. Build **one layer first**, test it for an hour, then stack the rest.

---

## 1. Design spec

| Spec | Value |
|---|---|
| Plants | 320 (64 per layer × 5 layers) |
| Rows | 2 rows per layer, sharing one central water channel (double-sided) |
| Plants per row | 32 |
| Layer pitch | 6 blocks (dirt level of next layer = +6) |
| Farm body footprint | 5 wide × 38 long (plus 1-block shell each side ≈ 7 × 40 dug room) |
| Total height | ~29 blocks (bottom rail to top observer + cap) |
| Harvester | 1 observer (on top of piston, quasi-connectivity) + 1 piston per plant |
| Collection | 1 hopper minecart per row (10 total), rail **under** the dirt row, unloading station at the south end |
| Output | ~211 cane/hr per layer, ~1,050/hr total |
| Inputs consumed | None. No bone meal (Java), no fuel, no water flow needed for collection |

### Why this layout
- **Double-sided rows** share one water channel → half the water/dirt of single rows.
- **Hopper minecart under the dirt** picks drops up *through* the dirt block, so cane that lands on the dirt isn't lost (water-stream designs lose a large share of drops this way).
- **Observer on top of piston (quasi-connectivity):** the observer watches the empty spot where cane block #3 will grow; its pulse fires the piston below it. No per-plant dust wiring.
- **Vertical stacking** keeps the footprint tiny and the whole farm underground (cane needs no light) for raid safety.
- **Per-layer chests** at the south stations — no giant hopper chains; empty them from the ladder shaft.

---

## 2. Coordinates (one layer)

Relative coordinates. **X** = across the farm (5 wide), **Z** = along the rows (0–37), **Y** = up, relative to the layer's dirt level (dirt Y=0).

| X | Block | Y |
|---|---|---|
| 0 | Support column (stone/cobble/dirt under piston) | −1 (rail floor), 0, 1 |
| 0 | **Piston** facing +X (toward cane), at cane-block-#2 height | 2 |
| 0 | **Observer** on top of piston, face looking +X at the cane | 3 |
| 1 | **Dirt** (planting block) | 0 |
| 1 | Rail + hopper minecart **under** the dirt | −1 |
| 2 | Channel floor (**blue ice** directly under the water) | −1 |
| 2 | Water channel (source every 7 blocks: z = 0, 7, 14, 21, 28) | 0 |
| 2 | Solid cover block over the water | 1 |
| 2 | Glass wall (stops strays flying over the channel) | 2, 3 |
| 3 | **Dirt** (planting block, row B) | 0 |
| 3 | Rail + hopper minecart under the dirt | −1 |
| 4 | Support column / piston / observer (mirror of X=0) | 0–3 |

- Cane occupies X=1 and X=3 at Y=1 (base), 2, 3.
- **Next layer dirt level = Y+6.** Layers 1–5 dirt at Y = 0, 6, 12, 18, 24.
- Z: plants at Z=0–31. Stations at Z=32–37 (see §4). End buffer blocks at Z=−1 and Z=38.

### Top view (one layer)
```
Z=0..31  [support][dirt A][water+glass][dirt B][support]     <- 32 plants per row
Z=32..37 station: powered rail ... normal rails ... rail over unload hopper -> chest
         rails run under BOTH dirt rows (X=1 and X=3), Y=-1
```

### Side view (one plant, already in the guide)
```
            observer (face watching block #3 spot)
               |
            piston ──▶  · · ·   (empty: block #3 grows here)
                      [cane #2]  ◀── piston breaks this + #3
   water ▓▓▓▓ [cane #1 planted]
   ───────────────────────────────
   rail + hopper minecart under the dirt
```

---

## 3. Materials (320 plants)

| Item | Count | Notes |
|---|---|---|
| Pistons (regular, **not** sticky) | 320 | 1 per plant |
| Observers | 320 | 1 Nether quartz each — one quartz run |
| Dirt | 320 | planting blocks |
| Sugar cane | 320 | initial planting (rivers/beaches) — regrows forever |
| Glass (shell, floors, roof, supports, cover) | 5,442 | exact schematic count (v2; v1 used 5,272 cobblestone) — fully see-through, still solid for rails/pistons |
| Cover blocks (over water) | 160 (in glass total) | glass, 32 per layer |
| Blue ice | 175 | channel floors (160) + extensions/aisle tiles — mined with Silk Touch or crafted (81 ice each); packed ice is the cheap swap (see §11) |
| Glow lichen | 30 | flow-stops + light strips — harvest with shears, spread with bone meal (see §11) |
| Rails | ~320 | under-row tracks |
| Powered rails | ~60 | every ~8 blocks + both ends of each track |
| Hopper minecarts | 10 | 1 per row per layer |
| Hoppers | ~23 | 20 station + 3 for the Crafter corner |
| Chests | ~14 | 2 per layer station + storage/Crafter |
| Iron | ~665 (≈74 iron blocks) | pistons 320, rails ~120, powered rails 60, carts 50, hoppers ~115 |
| Gold ingots | 60 | powered rails |
| Redstone dust | ~750 | pistons, observers, powered rails, torches |
| Nether quartz | 320 | observers |
| Planks/wood | ~600 | pistons, chests, sticks |
| Buckets | 1 (reused) | fill water sources from the ocean/river |
| Water sources | 25 | 5 per layer channel (every 7 blocks — flow only reaches 7) |

---

## 4. Collection stations (the part everyone gets wrong)

Each row's rail runs the length of the farm (Z=−1 → 37) at Y=−1 under the dirt, with a hopper minecart looping back and forth.

**Station sequence at the south end (per row):**
1. **3+ normal rails** — leave at least 3 unpowered rails between the unloading hopper and any powered rail. *A cart on/near powered rails locks its items and will not deposit.*
2. **Rail over the unload hopper** (crouch to place the rail on the hopper). Hopper points into a second hopper → double chest at the station.
3. **End powered rail** lit by a redstone block placed 2–3 blocks away from the unload hopper (not beside it — that locks the station hopper). The powered end rail bounces the cart back up the row.
4. Powered rails every ~8 blocks along the row (lit by redstone torches placed under the rail line) so the cart keeps speed.

Each layer gets its own pair of station chests, emptyed from the ladder shaft at the south-east corner. The shaft runs the full height beside the stations with a ladder/lift back to the surface — **never teleport strangers to it**.

---

## 5. Paper conversion corner (optional, bottom storage room)

Only build this if paper's order book beats raw cane's (see §7):
- A buffer chest of cane → hopper → **Crafter block** (Farm #5 tech): disable 6 slots, leave one row of 3 enabled (3 cane → 3 paper).
- Comparator reading the Crafter auto-triggers it only when loaded (signal 9 = ready).
- Front hopper → paper chest. Keep the input chest cane-only.

---

## 6. Build order

1. **Dig the room** (~9 × 40 footprint, full height ~30) underground near where you AFK. Farms only grow in loaded chunks — stay within 24–128 blocks.
2. **Build ONE layer first** (bottom layer, Layer 1): rails + cart + station, dirt/water, pistons/observers, cover + glass, plant. Power the ends, drop the cart in.
3. **Test Layer 1 for 1 hour** (see §7 checklist). Expected: ~210 cane/hr (± variance).
4. **Stack Layers 2–5** at pitch 6, reusing the same Z/X layout. Build each layer fully before planting the next.
5. **Storage room** at the bottom south end: station chests per layer + ladder shaft. Add the Crafter corner if you're doing the paper exit.
6. **Camouflage the entrance** — hidden staircase/shaft, no torches trail to the coords.

### Per-layer checklist (before planting)
- [ ] Every dirt block touches water **horizontally at the same Y** (diagonal doesn't count)
- [ ] Water sources every ≤7 blocks (flowing water is fine)
- [ ] Piston at cane-#2 height (Y=2), facing the cane — **not** at Y=1 (that breaks the base)
- [ ] Observer on top of piston at Y=3, face toward the cane watching block #3's spot
- [ ] Rail + cart under **both** dirt rows; cart actually loops the full row
- [ ] ≥3 normal rails around the unload hopper; powered rails kept away from it
- [ ] Glass wall up (Y=2–3) so strays bounce onto the dirt for the cart

---

## 7. Rates, income & selling

- **Growth:** each plant yields 2 cane per ~36-min cycle ≈ **3.3 cane/hr/plant** → 64 plants/layer ≈ **211/hr** → 320 plants ≈ **1,050/hr**.
- **Raw-cane exit (default):** pile cane in the station chests, `/sell` to fill cane buy orders (tax-free, full bid price). Cane top order was reported ~$442 (Nov 28) with tens of millions wanted across the book — but estimate income at a price **below** the top order: your selling fills the top bids first.
- **Paper exit:** Crafter corner → paper orders ($130 buy order) / AH ($400–467 asking, only ~18K/day volume — bonus, not the whole run).
- **Daily routine:** check `/orders` for *both* sugar cane and paper (top price + depth, 1st vs 10th order), sell into whichever pays more for your volume.
- **Realistic planning range:** $105–137K/hr at conservative prices; upside to ~$464K/hr if deep ~$442 cane orders hold. Prices swing hard — recheck before expanding.
- **Don't** trade paper to librarians for emeralds (24 paper ≈ $9.6K market value → 1 emerald ≈ $1.2K, ≈ −87%).

### Test protocol (after Layer 1)
1. Empty the station chest. AFK at the farm for 1 hour.
2. Count cane collected. **Pass:** ~150–260 (random-tick variance). **Fail:** near zero → check §8.
3. Check the dirt rows: **no cane sitting on the dirt** after a harvest (cart missed a row) and **no cane on the glass/cover** (add/raise glass).
4. Only then stack Layers 2–5.

---

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Cane pops off as soon as planted | Dirt not horizontally adjacent to water at same Y | Move water flush beside the dirt row |
| Piston fires constantly | Observer facing the wrong way (watching piston/dust) | Face must look at the cane (block #3 spot) |
| Base cane block keeps breaking | Piston at Y=1 (too low) | Piston must be at block-#2 height (Y=2) |
| Harvests only 1 cane, cycle feels short | Observer watching block #2 instead of #3 | Move observer up: it sits at Y=3 on the piston |
| Cart never deposits at station | Powered rail too close to unload hopper (locks items) | ≥3 normal rails around the unload hopper; redstone block 2–3 blocks past the end powered rail, not beside the hopper |
| Cart stuck mid-row | Not enough powered rails | Powered rail every ~8 blocks, lit from below |
| Cane rotting on the dirt | Cart not passing under that row / rail missing | One cart + continuous rail per dirt row |
| Nothing grows | AFK spot >128 blocks away, or chunk unloaded | AFK within 24–128 blocks, near your base |
| Rate ~half of expected | Observer at #2 height harvesting early, or only one row planted | Both rows planted; observer at Y=3 |

---

## 9. Expansion (later, only if the market holds)

- **Add layers 6–7** (+211/hr each) using the same pitch-6 stack — cheapest growth, same footprint.
- **Lengthen rows** 32 → 48 plants per row per layer (+525/hr total) — do this before going past 5 layers.
- **Cap recommended size:** ~448–600 plants. Beyond that you're feeding the market-flooding problem that crashes cane prices for everyone (and creating a raid target). Mega flying-machine farms (12K–33K plants) break on lag and get raided — skip them.
- Re-invest profits into the next tier (kelp → gold) instead of endlessly scaling cane.

---

## 10. Litematica schematic

**File: `sugarcane-silent-stack-v2.litematic`** (7 × 31 × 41, Minecraft 1.21.x, 8,207 blocks) — v2 Glass Edition. The v1 cobblestone schematic (`sugarcane-silent-stack.litematic`) is still in the repo/release v1.0.0.

- Load it in Litematica as a placement (visual guide — Donut SMP bans printer features). Default rotation 0 matches the coordinates in §2: X across (piston columns on the outside), Z along the rows, stations at the +Z (south) end, where each layer has a 2-high doorway in the center aisle.
- **Manually add after building:** 1 hopper minecart per row (10 total) on the rails under the dirt rows, and water sources every 7 blocks if you build by hand (the schematic stores flowing-water levels between sources).
- **Verified before shipping:** every piston/observer facing, water support, rail/hopper spacing, and block count was checked programmatically against the saved file (0 errors). Previews in `previews-v2/` (cross-section, longitudinal section, layer isometric). Flow-stop detail: at (X3, dirt level, Z32) sits a **waterlogged glow lichen** on a glass end cap (Z33) — stationary water that will not flow south into the station.
- Regenerate any time with `python3 tools/build_sugarcane_schematic.py` (needs `pip install litemapy pillow`).

## 11. V2 upgrades — why each item is there

| Item | What it does | Where / why |
|---|---|---|
| **Glass blocks** (5,442) | Transparent but **solid**: rails, pistons, observers and hoppers sit on glass exactly like cobblestone. Chain: shell, floors, roof, supports and the water cover are all glass, so you can watch every cart, piston and water cell from outside (and see down through the floors). | Everywhere v1 used cobblestone. Budget variant: glass *panes* for the outer walls only (6 panes per block crafted) — keep full blocks under rails/pistons. |
| **Blue ice** (175) | The slipperiest block (0.989 vs packed ice 0.98): **items in water above blue ice slide much faster**, closing the "dead zones" where items stall between water sources. Never melts near light. Needs Silk Touch to mine, or 81 ice per crafted block — the one splurge item. | Channel floors under all 160 water cells + south extensions + station aisle tiles (you slide fast while emptying barrels too). **Cheap swap:** packed ice floors work the same way, just slightly slower — replace the 175 blocks. |
| **Glow lichen** (30) | Non-solid, emits **light 7**, can be **waterlogged**, and flowing water cannot break it — so it **controls/stops water flow**. A waterlogged lichen cell holds stationary water that does not flow onward, unlike a normal source. | (a) **Flow-stop:** one waterlogged lichen at the south end of each channel (X3, Z32) against a glass end cap (Z33) — channel water can't leak south into the station. (b) **Light strips:** aisle tiles and station walls, so no torches are needed inside the glass tower. Harvest with shears; spread with bone meal to cover more. |
| Signs / pressure plates (not used) | The classic alternative flow-stoppers between 7-block water segments (items slide past, water doesn't flow back). | Glow lichen replaces them here because it also gives light and has no hitbox. |
| Observer + piston (unchanged) | Observer watches cane block #3's spot; its pulse fires the piston below via quasi-connectivity. | 320 harvesters — the timing brain. |
| Hopper minecarts (unchanged) | Pick drops up *through* the dirt block — lossless, which water-stream-only designs are not. | 10 carts, 1 per row. |
