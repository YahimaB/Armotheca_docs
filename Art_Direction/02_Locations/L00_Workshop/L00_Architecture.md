# The Workshop: Architecture

> The look of each part of the workshop's building, as pieces to paste into a prompt and as a description to build from. All of it is World tier.
> **Scene:** [L00_Scene](L00_Scene.md) · **Layout:** [L00_Plan](L00_Plan.md) · **Place:** [L00_Workshop](../../../GDD/04_Locations/L00_Workshop/L00_Workshop.md) · **Tiers:** [Style §2](../../00_Basics/Style.md#2-target-look)

## From Outside

**`L00_ANVIL`**

```text
A colossal blacksmith's anvil, the size of a mountain, floats alone in black space full of stars, with a vast stone hall on its flat top. The anvil is dark blue-grey iron, with thin crisp edges worn slightly lighter and many small shallow hammer dents, with the classic outline of a blacksmith's anvil seen from the side: a thick top whose edges curve smoothly down into the body, with no ledge; at one end the horn grows out of that curve; at the other end the heel, overhanging, its underside curving down into the waist; a waist pinched in the middle and circled by exactly two narrow bronze rings, each with one thin line of tiny glowing violet marks; and at the bottom a wide, heavy base, wider than the waist, standing on four feet with an arch between them. Thin veils of fine golden dust fall straight down off its top edges and fade into the void. Its top is cut flat into the same six-sided shape as the hall, only a few steps wider on every side, so the anvil's six straight edges run alongside the hall's six sides. From one corner juts the horn; from the opposite corner the top narrows into a short, broad, square heel that carries the tower.
```

**`L00_HORN`**: the broken horn with the ruined Crucible Hall.

```text
The horn is short, thick and blunt, no longer than a third of the hall's width, bare iron with no path or bridge. Near its root it has snapped clean through: the stump ends in a jagged face edged with a thin line of violet sigils. A few metres beyond, across an empty gap with iron fragments hanging in it, floats the broken-off tip: a thick blunt cone of the same iron, continuing the horn's curve to its rounded point, tilted down and drifting away. On it stands the ruined Crucible Hall: roofless round walls of dark red-brown stone fallen to jagged stumps, and at its centre a great crucible of black iron, cold and dark. Nothing there glows.
```

**`L00_HALL_OUTSIDE`**

```text
The hall is wide and low, with exactly six sides, like a honeycomb cell. Each side is long, about as long as the hall is tall up to the top of its roof, so only three sides face us. It is held up by exactly five massive Gothic pillars of blue-grey stone, each more than forty courses of small blocks high, with glowing violet sigil panels and faceted bronze capitals, one at each of five corners; the sixth corner, on the right, is the tower. Between two neighbouring pillars there is one wide opening and nothing else, no extra columns. A carved beam with a thin line of glowing sigils runs from corner to corner. The sides facing us are open, so we look straight into the hall: in the far wall stand exactly four tall pointed doorways, a third as tall as the wall: three filled edge to edge with one even sheet of glowing light, lime, orange and violet from left to right, the fourth dark and closed. The floor is pale blue-grey matte flagstone in small slabs, almost empty. At its centre stands one long oak bench, tiny against the hall, on a round crystal window ringed with glowing violet sigils.
```

**`L00_ROOF_OUTSIDE`**

```text
The roof is a six-faced glass vault, like the roof of a hexagonal lantern. Exactly six thick stone-and-iron ribs with glowing sigil channels, one rising from each corner, curve up to a round stone ring at the top; there are no other ribs. Between each pair of ribs lies one broad, gently bulging triangle of translucent lilac glass, as wide at its base as the whole side below it, made of hundreds of small arch-shaped panes like fish scales, round end up, in staggered rows that overlap like roof shingles, more than thirty rows from the beam to the ring, with hair-thin gold leading. From outside the roof reads as six big faces.
```

**`L00_TOWER_OUTSIDE`**

```text
The tower stands on the heel in the hall's right-hand corner: round, of blue-grey stone, more than sixty courses of small blocks high, narrower than the hall and lower than the dome, with thin violet sigil bands and Gothic windows on three levels, a few glowing cyan. The hall's wall runs straight into it, and towards the hall it opens in one wide, tall arch. Its top ends in a stone collar, with loose stone blocks floating above it in a ring of violet light.
```

**`L00_FORGE_HEART`**

```text
In the middle of the anvil's waist, between the two bronze rings and seen through a wide crack, burns the forge-heart: a sphere of white-orange molten metal in a cage of dark iron and violet sigils, its light running out through the cracks of the waist like veins of fire. The light rises up a shaft through the anvil to the crystal window under the bench.
```

## From Inside

**`L00_STONE`**: the masonry of walls, pillars and tower.

```text
cool blue-grey stone, laid in many courses of small blocks with thin crisp edges, each no bigger than a loaf of bread
```

Built as the material `Weathered_Blocks`: blocks about 48 × 28 cm in even courses, to be squared to the 1–3% bevel of [Style §2](../../00_Basics/Style.md#2-target-look). The piece names a smaller block because image models enlarge it. Soot and water runs are decals over the wall.

**`L00_WALL`**

```text
A wall nine metres high, five times the artisan's height, of <L00_STONE>, with thin bands of glowing violet sigils.
```

**`L00_PILLAR`**

```text
a massive Gothic corner pillar of the same stone, more than forty courses high, with a tall glowing violet sigil panel and a faceted bronze capital
```

**`L00_BEAM`**

```text
A carved stone beam with one thin line of glowing sigils runs from pillar to pillar, nine metres above the floor, five times the artisan's height.
```

**`L00_DOME_INSIDE`**

```text
High above, the inside of a curved glass dome rises on thick stone-and-iron ribs: translucent lilac glass made of small panes shaped like fish scales, each row overlapping the row below like roof shingles, with gold-glinting leading, not Gothic window tracery, stars faintly showing through.
```

**`L00_FLOOR`**

```text
The floor is pale blue-grey matte flagstones, each about a metre across. At the centre of the hall a round window of clear crystal is set flush into the floor, ringed with glowing violet sigils, with a faint orange glow deep below it.
```

Built as the material `Worn_Flagstone`: slabs about 1.2 m long.

**`L00_OPEN_SIDE`**: where the hall has no wall.

```text
The flagstones end at a band of dark riveted iron plates, clearly darker than the floor, level with it and three metres wide. Beyond its straight edge lies only black space full of stars, with golden dust drifting off the edge.
```

**`L00_TOWER_INSIDE`**

```text
The inside of a round stone tower, fourteen metres across. At ground level the wall opens in one wide, tall arch straight onto the hall, with no door. The wall is <L00_STONE>, with thin bands of glowing violet sigils, rising in three levels five metres apart. On every level eight tall arched door frames of stone, iron and brass stand evenly round the wall, each one and a half times a person's height. In front of them a flat stone walkway, two people wide, rings the wall, with a faint glowing rim on its inner edge. Nothing joins the levels: the walkways are flat rings one above another, with open air between them. Above the third level the tower is open and unfinished: loose stone blocks hang still in a ring, and the outline of a fourth level with its eight door frames is drawn faintly in glowing violet lines against the sky.
```

## Built Materials

Every surface of the building is our own procedural material, made from pictures 06 and 07 only. None is clean yet as [Shapes and Materials §2](../../00_Basics/Shapes_and_Materials.md#2-surface) asks: each carries fine pores, grain and weathering. The kinds and the layout stay. Sources: `Sources/Materials/`. Rule for kinds and presets: [3D Modeling Guidelines §6](../../../Guidelines/Modeling_Guidelines.md#6-textures--materials).

| Surface | Material | Kinds |
|---|---|---|
| Hall and tower walls; the ruined Crucible Hall | `Stone/Weathered_Blocks` | Wall, Ruin |
| Floors | `Stone/Worn_Flagstone` | |
| Pillars, beams, sigil courses, ribs; stone props | `Stone/Dressed_Stone` | Ashlar, Band, Plain |
| Anvil island, ribs, hood, anvil, racks, tools | `Metal/Forged_Iron` | Plate, Wrought, Face |
| Capitals, rings, fittings | `Metal/Bronze_Brass` | Bronze, Brass |
| Bench, crates, racks, cart | `Wood/Oak` | Solid, Planks (grey: not baked yet) |
| Bellows | `Leather/Thick_Leather` | |
| Canopy, cloth | `Fabric/Linen_Weave` | undyed; dyed in Unity |
| Dome glass | `Glass/Scale_Glass` | |

Soot, water runs, floor dirt and puddles are decals (`Sources/Materials/Modifiers/`).

## Built Models

Walls and floors are generated surfaces with the materials above. Everything carved, moulded or cut is a model, shaped after pictures 08 to 12. Sources: `Sources/Models/L00_Workshop/`; in Unity: `Art/Shop/Architecture/HallKit/`, `TowerKit/` and `AnvilIsle/`.

| Piece | Model | As built |
|---|---|---|
| Corner pillar | `Pillar` | 8.4 m: two heavy stone steps with a thin bronze band, shaft of large blocks, one inset panel that glows violet behind thick sigils, in a dark bronze frame, plain faceted bronze capital |
| Beam | `Beam`, `Beam_02` | 4.5 m segments, four to a side: plain long stones, one line of sigils between two ledges, on both faces |
| Sigil band | `SigilCourse`, `SigilCourse_Short` | 42 cm course of dark blocks with thick sigils 25 cm high: one continuous band on the two walls at 6.15 m, short pieces between the portals at 1 m; bent round the tower outside at 8 and 12.9 m; short flush pieces without ledges between the portals and beside every tower door |
| Tower entrance | `TowerArch` | Three orders of wedge stones on piers with imposts, on the outer and the inner face |
| Dome | `DomeRib`, `DomeRing` | Six stone ribs with a riveted strap of dark bronze, two thin bronze ribs in every bay, a stone crown of 5 m radius |
| Floor centre | `CrystalWindow` | Round step 3.9 m across and 6 cm high: ring of cut sigils, bronze lip, disc of dark amber crystal; a violet line in the floor runs from it to each portal |
| Tower, inside | `TowerGallery`, `TowerBracket`, `TowerDoor` with `_Lit` or `_Dark`, `RuneLift` | Two walkways on brackets with pilasters, up to eight doors to a level, about a third of them lit; the lift disc hangs between the levels and does not move yet; the fourth level is drawn in violet lines |
| Tower, top | `TowerCrown`, `TowerBlock` | Broken battlement of heavy slabs, 16 loose stones above it |
| Anvil | `AnvilIsle`, `ForgeHeart` | Flat struck planes with riveted corners: six-sided top, heel, stump of the horn, waist, base on four feet; the heart is a caged ball of molten metal in a framed panel split by veins of fire |
| Horn tip | `CrucibleIslet` | Broken islet of red-brown rock with a kerb of stones and the torn iron collar; the gap is a step wide at the top, so that the way over it stays walkable |
| Ruined Crucible Hall | `RuinWall_01`, `RuinWall_02` | Curved wall stumps of dark red-brown blocks with fallen stones |

Other than in the prompt pieces above: the waist carries a framed panel as in picture 12, not two bronze rings; the ribs have a bronze strap, not sigil channels.

The tower's galleries are built 1.4 m wide, so that the upper doors and the open top show from below as in picture 10. The game's walkway at the same place is 2.4 m wide, has no collision, and nobody walks on it yet: whoever makes the galleries walkable has to bring the two widths together.

## Known Failures

- **Six, not eight.** Image models turn a "six-sided" domed hall into an octagonal gazebo. Count the sides and the pillars, say what stands at each corner, make the sides long ("only three sides face us"), and describe the roof as six broad glass faces with one rib per corner: a "dome" with many ribs comes out with eight sides. If it still comes out with eight, give the model the [blockout](L00_Workshop_Blockout.png) as the reference image.
- **Tracery in the dome** → keep `not Gothic window tracery` in the dome piece.
- **Dome panes as a grid of circles** → `each row overlapping the row below like roof shingles`.
- **The hall shrinks to a small room; walls of big rounded blocks** → keep the wall's height in artisans (`L00_WALL`, `L00_BEAM`) and the size of a block (`L00_STONE`).
- **From outside, the anvil reads as a tabletop model** → not fixed for the side view, `SHOT_L00_01`, which reads as an overview. For size, show it from its foot, looking up, with the hall small on the rim: `SHOT_L00_06`.
- **An extra wall or pillar closes an open side** → say what the opening holds: `a single empty rectangle of black space full of stars`, and `the hall's other pillars stand behind the camera`.
- **A waiting void-room door with a seam** → it is a single stone slab with no seam down the middle.
