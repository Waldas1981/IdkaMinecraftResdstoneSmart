#!/usr/bin/env python3
"""
Generate the "Silent Stack" sugarcane schematic (.litematic) for Litematica.

Design: 320 sugarcane plants, 5 stacked layers of 64 (2 double-sided rows x 32).
Per plant: observer (on piston, quasi-connectivity) + piston, dirt row with a
hopper minecart looping on rails underneath, center water/glass channel.

V2 (Glass Edition) changes vs v1:
- All structural cobblestone -> GLASS blocks (see-through tower; glass is a full
  solid block, so rails/pistons/hoppers behave exactly as on cobble).
- Channel floors -> BLUE ICE (slipperiness 0.989: dropped items in the water
  slide much faster; blue ice never melts).
- GLOW LICHEN: waterlogged flow-stop cell at the south end of each water
  channel (stops water leaking into the station), plus light strips (level 7)
  on the station aisle and walls - no torches needed.

Coordinate system (schematic region):
  X 0..6   across the farm (0/6 = shell walls, 1/5 = piston columns,
           2/4 = dirt+rail rows, 3 = water/glass/aisle)
  Y 0..30  up. Layer L (0..4): floor Y=6L, rail Y=6L+1, dirt/water Y=6L+2,
           cover/cane#1 Y=6L+3, piston/cane#2/glass Y=6L+4, observer/cane#3/glass Y=6L+5
  Z(local) 0..40 maps to world Z -2..38. Plants Z 0..31, stations Z 32..37,
           end walls Z -2 and 38 with a 2-high doorway per layer at X=3 (south).

Requires: litemapy (pip install litemapy), pillow (pip install pillow)
Output:   sugarcane-silent-stack-v2.litematic + preview PNGs in previews-v2/
"""
import os
import sys
from collections import Counter

# Local fallback for the sandbox (package installed to /tmp/pylibs there)
for candidate in ("/tmp/pylibs", os.path.join(os.path.dirname(__file__), "..", ".litemapy_pkg")):
    if os.path.isdir(candidate) and candidate not in sys.path:
        sys.path.insert(0, candidate)

from litemapy import BlockState, Region, Schematic  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "sugarcane-silent-stack-v2.litematic")
PREVIEW_DIR = os.path.join(ROOT, "previews-v2")

W, H, D = 7, 31, 41          # region size (x, y, z)
Z_OFF = 2                    # region z = world z + 2
POWERED_Z = {-1, 7, 15, 23, 31, 37}   # powered-rail positions per track
STATION_HOPPERS = {(2, 34): "east", (4, 34): "west",
                   (3, 34): "south", (3, 35): "south", (3, 36): "south"}
BARREL_POS = (3, 37)

_cache = {}
def B(block_id, **props):
    key = (block_id, tuple(sorted(props.items())))
    if key not in _cache:
        _cache[key] = BlockState(block_id, **props)
    return _cache[key]

STRUCT = B("minecraft:glass")  # v2: structural block is glass (v1 used cobblestone)
BLUE_ICE = B("minecraft:blue_ice")
AIR = B("minecraft:air")

reg = Region(0, 0, 0, W, H, D)
blocks = {}  # (x, y, zworld) -> BlockState, for counting/previews
conflicts = []

def put(x, y, zw, state):
    """Place a block; record conflicts instead of silently overwriting."""
    if not (0 <= x < W and 0 <= y < H and -2 <= zw <= 38):
        raise ValueError(f"out of bounds {(x, y, zw)}")
    key = (x, y, zw)
    old = blocks.get(key)
    if old is not None and str(old) != str(state):
        conflicts.append((key, str(old), str(state)))
        return
    blocks[key] = state
    reg[x, y, zw + Z_OFF] = state

# ---------------------------------------------------------------- shell ----
for y in range(H):
    for zw in range(-2, 39):
        put(0, y, zw, STRUCT)
        put(W - 1, y, zw, STRUCT)
for x in range(W):
    for y in range(H):
        put(x, y, -2, STRUCT)
        put(x, y, 38, STRUCT)
for x in range(W):
    for zw in range(-2, 39):
        put(x, H - 1, zw, STRUCT)  # roof at Y=30

# ------------------------------------------------------------- layers ------
for layer in range(5):
    base = 6 * layer            # floor Y
    rail_y = base + 1
    dirt_y = base + 2

    # floor (with station holes left empty for hoppers/barrel)
    for x in range(W):
        for zw in range(-2, 39):
            if (x, zw) in STATION_HOPPERS or (x, zw) == BARREL_POS or (x, zw) in ((3, 32), (3, 33)):
                continue
            put(x, base, zw, STRUCT)

    # station plumbing in the floor line
    for (hx, hz), facing in STATION_HOPPERS.items():
        put(hx, base, hz, B("minecraft:hopper", facing=facing))
    put(BARREL_POS[0], base, BARREL_POS[1], B("minecraft:barrel", facing="up"))

    # south doorway (2 high) at the center aisle, per layer: remove wall blocks
    blocks.pop((3, base + 1, 38), None)
    blocks.pop((3, base + 2, 38), None)
    reg[3, base + 1, 38 + Z_OFF] = AIR
    reg[3, base + 2, 38 + Z_OFF] = AIR

    # piston support columns (X=1 west row, X=5 east row)
    for sx in (1, 5):
        for zw in range(-1, 38):
            put(sx, rail_y, zw, B("minecraft:redstone_block") if zw in POWERED_Z else STRUCT)
        for zw in range(0, 32):
            put(sx, dirt_y, zw, STRUCT)
            put(sx, dirt_y + 1, zw, STRUCT)

    # rails + powered rails under each dirt row
    for rx in (2, 4):
        for zw in range(-1, 38):
            if zw in POWERED_Z:
                put(rx, rail_y, zw, B("minecraft:powered_rail", shape="north_south", powered="true"))
            else:
                put(rx, rail_y, zw, B("minecraft:rail", shape="north_south"))

    # plants, water, glass, pistons, observers
    for zw in range(0, 32):
        level = str(zw % 7)  # sources at 0,7,14,21,28 flow up to 7 blocks
        put(3, dirt_y - 1, zw, BLUE_ICE)  # blue-ice channel floor: supports water, items slide fast
        put(3, dirt_y, zw, B("minecraft:water", level=level))
        put(3, dirt_y + 1, zw, STRUCT)
        put(3, dirt_y + 2, zw, B("minecraft:glass"))
        put(3, dirt_y + 3, zw, B("minecraft:glass"))
        for dx, pface in ((2, "east"), (4, "west")):
            put(dx, dirt_y, zw, B("minecraft:dirt"))
            for dy in (1, 2, 3):
                put(dx, dirt_y + dy, zw, B("minecraft:sugar_cane", age="0"))
            px = 1 if dx == 2 else 5
            put(px, dirt_y + 2, zw, B("minecraft:piston", facing=pface, extended="false"))
            put(px, dirt_y + 3, zw, B("minecraft:observer", facing=pface))

    # --- v2: glow-lichen flow-stop at channel end + blue-ice aisle + lichen lights ---
    put(3, dirt_y - 1, 32, BLUE_ICE)   # channel floor extension under the lichen cell
    put(3, dirt_y, 33, STRUCT)         # glass end cap behind the lichen
    put(3, dirt_y + 1, 32, STRUCT)     # cover extension over the lichen cell
    put(3, dirt_y + 2, 32, B("minecraft:glass"))
    put(3, dirt_y + 3, 32, B("minecraft:glass"))
    # waterlogged lichen on the cap's north face: stationary water that will not
    # flow south into the station (glow lichen controls/stops water flow)
    put(3, dirt_y, 32, B("minecraft:glow_lichen", north="true", south="false", east="false", west="false", up="false", waterlogged="true"))
    for az in (32, 33):
        put(3, base, az, BLUE_ICE)     # fast-slide aisle tiles (player + strays)
    # (z32 at base+1 is the blue-ice channel floor above, so the aisle light sits at z33)
    put(3, base + 1, 33, B("minecraft:glow_lichen", up="true", waterlogged="false"))
    for az in (32, 35):
        put(1, dirt_y, az, B("minecraft:glow_lichen", east="true", waterlogged="false"))
        put(5, dirt_y, az, B("minecraft:glow_lichen", west="true", waterlogged="false"))

if conflicts:
    print("CONFLICTS (first 20):")
    for c in conflicts[:20]:
        print(" ", c)
    raise SystemExit(f"{len(conflicts)} block conflicts - aborting")

# ---------------------------------------------------------------- save -----
schem = Schematic(
    name="Silent Stack Sugarcane 320 v2 Glass",
    author="RedstoneSmart",
    description=("V2 Glass Edition: 320 sugarcane (5 layers x 64), observer+piston "
                 "per plant, hopper-minecart collection under dirt rows (add 1 cart "
                 "per row manually, 10 total). Glass shell/floors, blue-ice channel "
                 "floors, glow-lichen flow-stops and light strips. 7x31x41. "
                 "See SUGARCANE-DESIGN.md."),
    regions={"SilentStack": reg},
    mc_version=3953,  # 1.21.x
)
schem.save(OUT)
print(f"saved {OUT} ({os.path.getsize(OUT)} bytes)")

# ------------------------------------------------------------- verify ------
counts = Counter(str(s).split("[")[0] for s in blocks.values())
print("\nBlock counts:")
for name, n in sorted(counts.items()):
    print(f"  {n:5d}  {name}")
print(f"  total placed: {sum(counts.values())}")

expected = {
    "minecraft:piston": 320,
    "minecraft:observer": 320,
    "minecraft:dirt": 320,
    "minecraft:sugar_cane": 960,
    "minecraft:glass": 5442,
    "minecraft:blue_ice": 175,
    "minecraft:glow_lichen": 30,
    "minecraft:water": 160,
    "minecraft:powered_rail": 60,
    "minecraft:rail": 330,
    "minecraft:hopper": 25,
    "minecraft:barrel": 5,
    "minecraft:redstone_block": 60,
}
for name, want in expected.items():
    got = counts.get(name, 0)
    status = "OK " if got == want else "MISMATCH"
    print(f"  [{status}] {name}: got {got}, want {want}")
    assert got == want, name

# round-trip: load the file back and recount a few key blocks
loaded = Schematic.load(OUT)
lreg = list(loaded.regions.values())[0]
lc = Counter()
for x, y, z in lreg.block_positions():
    b = lreg[x, y, z]
    if str(b) != "minecraft:air":
        lc[str(b).split("[")[0]] += 1
for name, want in expected.items():
    assert lc.get(name, 0) == want, f"roundtrip {name}: {lc.get(name, 0)} != {want}"
print("round-trip load-back counts: OK")
print(f"schematic size: {loaded.width} x {loaded.height} x {loaded.length}")

# ------------------------------------------------------------ previews -----
COLORS = {
    "cobblestone": (128, 128, 128), "dirt": (134, 96, 67),
    "sugar_cane": (90, 200, 90), "glass": (190, 230, 240),
    "water": (50, 110, 230), "piston": (190, 160, 110),
    "observer": (70, 60, 60), "rail": (150, 150, 150),
    "powered_rail": (200, 170, 60), "hopper": (120, 110, 90),
    "barrel": (170, 130, 80), "redstone_block": (230, 40, 40),
    "blue_ice": (90, 180, 255), "glow_lichen": (140, 220, 150),
}
def color_of(state_str):
    if "glow_lichen" in state_str:  # check first: its state contains "waterlogged"
        return COLORS["glow_lichen"]
    for k, v in COLORS.items():
        if k in state_str:
            return v
    return (255, 0, 255)

SHORT = {"cobblestone": "Co", "dirt": "Di", "sugar_cane": "SC", "glass": "Gl",
         "water": "Wa", "piston": "Pi", "observer": "Ob", "rail": "Ra",
         "powered_rail": "PR", "hopper": "Ho", "barrel": "Ba",
         "redstone_block": "RB", "blue_ice": "BI", "glow_lichen": "Li"}
def short_of(state_str):
    if "glow_lichen" in state_str:
        return SHORT["glow_lichen"]
    for k, v in SHORT.items():
        if k in state_str:
            return v
    return "??"

os.makedirs(PREVIEW_DIR, exist_ok=True)
CELL = 30

def grid_section(title, cols, rows, getter):
    """cols x rows engineering section; getter(cx, ry) -> state str or None (ry 0=top)."""
    img = Image.new("RGB", (cols * CELL + 16, rows * CELL + 16), (18, 18, 24))
    d = ImageDraw.Draw(img)
    for cx in range(cols):
        for ry in range(rows):
            st = getter(cx, ry)
            x0, y0 = 8 + cx * CELL, 8 + ry * CELL
            if st is None:
                d.rectangle([x0, y0, x0 + CELL - 1, y0 + CELL - 1], fill=(30, 32, 40), outline=(70, 70, 90))
            else:
                d.rectangle([x0, y0, x0 + CELL - 1, y0 + CELL - 1], fill=color_of(st), outline=(40, 40, 48))
                d.text((x0 + 8, y0 + 10), short_of(st), fill=(10, 10, 10))
    path = os.path.join(PREVIEW_DIR, title)
    img.save(path)
    print(f"preview: {path}")

# cross-section at Z=16 (mid-row plant), X across, Y up (drawn top-down)
def cross_section(cx, ry):
    st = blocks.get((cx, H - 1 - ry, 16))
    return None if st is None else str(st)
grid_section("cross-section-Z16.png", W, H, cross_section)

# longitudinal section at X=3 (water/glass/aisle/station chain), Z across
def long_section(cx, ry):
    st = blocks.get((3, H - 1 - ry, cx - 2))
    return None if st is None else str(st)
grid_section("long-section-X3.png", D, H, long_section)

# isometric: one layer only, shell walls omitted so the inside shows
def iso_layer():
    layer_blocks = {(x, y, z): s for (x, y, z), s in blocks.items()
                    if y < 6 and 0 < x < 6 and 0 < z < 32}
    S = 16
    def raw_proj(x, y, z):
        return ((x - z) * 0.866 * S, (x + z) * 0.5 * S - y * S)
    pts = [raw_proj(x, y, z) for (x, y, z) in list(layer_blocks) + [(7, 6, 32), (0, 0, 0)]]
    minx = min(p[0] for p in pts); maxx = max(p[0] for p in pts)
    miny = min(p[1] for p in pts); maxy = max(p[1] for p in pts)
    OX, OY = -minx + 20, -miny + 20
    def proj(x, y, z):
        px, py = raw_proj(x, y, z)
        return (px + OX, py + OY)
    img = Image.new("RGB", (int(maxx - minx) + 40, int(maxy - miny) + 40), (18, 18, 24))
    d = ImageDraw.Draw(img)
    def shade(c, f):
        return tuple(max(0, min(255, int(v * f))) for v in c)
    for (x, y, z), s in sorted(layer_blocks.items(), key=lambda kv: (kv[0][0] + kv[0][2], kv[0][1])):
        c = color_of(str(s))
        corners = {  # top face corners of the unit cube at (x,y,z)
            "t0": proj(x, y + 1, z), "t1": proj(x + 1, y + 1, z),
            "t2": proj(x + 1, y + 1, z + 1), "t3": proj(x, y + 1, z + 1)}
        bx, by = proj(x, y, z)
        # left face (toward -z viewer side) and right face (+x side)
        d.polygon([corners["t3"], corners["t2"], proj(x + 1, y, z + 1), proj(x, y, z + 1)], fill=shade(c, 0.62))
        d.polygon([corners["t1"], corners["t2"], proj(x + 1, y, z + 1), proj(x + 1, y, z)], fill=shade(c, 0.8))
        d.polygon([corners["t0"], corners["t1"], corners["t2"], corners["t3"]], fill=c)
    # offset all drawing by -min
    path = os.path.join(PREVIEW_DIR, "layer1-isometric.png")
    img.save(path)
    print(f"preview: {path} (note: drawn raw proj coords may clip - regenerate offset if needed)")

iso_layer()
print("done")
