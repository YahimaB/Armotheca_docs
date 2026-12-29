# The Workshop: Stations of the Technology Tree

> The look of the 31 researched stations and of their works, for whoever draws, models or prompts them.
> **Rules for all of them:** [L00_Props › Stations of the Technology Tree](L00_Props.md#stations-of-the-technology-tree) · **Entities:** [_Prop_List](../../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree) · **Icons:** [Technology tree](../../../GDD/02_Systems/Progression/Technology_Tree.png) · **Models:** [L00_Props › Built Models](L00_Props.md#built-models)

Hand tier. Every piece below is the station's look and follows its icon. Sizes are given against the artisan. One concept picture per station as it was before the merge: [Selected](#selected).

**One station, several works.** Seven stations do the work of several ([_Prop_List](../../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree)). Each is one model: its body stays, and only its one magical touch changes with the work it is set to. What belongs to one work alone (a paddle, drips of ink, a rim of frost) is not built. The pieces and pictures below were made for 42 stations, so eighteen of them show one station set to one of its works:

| Station | Stays: the body of | Changes with the work | Works, as the parts are named |
| --- | --- | --- | --- |
| Whirling Cauldron | `STATION_WHIRLING_CAULDRON`: black iron, three short legs, waist-high | The liquid and the swirl above it: amber with a thick amber spiral (`STATION_BINDING_CAULDRON`), violet with a whirlwind of orange and violet rings, black with a violet curl of smoke (`STATION_INK_CAULDRON`), pale cyan with a cyan swirl and one snowflake (`STATION_WINTER_CAULDRON`) | `Glue`, `Maelstrom`, `Ink`, `Frost` |
| Mingling Crucible | `STATION_MINGLING_CRUCIBLE`: dark iron, three thick legs, chest-high, iron straps | The molten metal, the chevron rune on its belly in the same colour, and what twists above it: two ribbons, orange and pale gold, or a cream-gold swirl that ends in a four-pointed star (`STATION_STAR_CRUCIBLE`) | `Steel`, `Star` |
| Grinding Maw | `STATION_GRINDING_MAW`: the boulder with the face | The heap on its bed: pale grey, yellow or dark grey. The mortar of `STATION_POWDER_MORTAR` is not built | `Flux`, `Brimstone`, `Blasting` |
| Sky Stand, Shadow Stand, Hourglass Stand | `STATION_PLINTH` | The sign and the colour of the slit: [Stands](#stands) | `Moon`, `Storm`, `Dawn`; `Blight`, `Hex`, `Hollow`; `Hourglass`, `Bloom` |
| Transmutation Circle | Nothing: the whole circle belongs to the work | Its colour, its outer line and what is shown above it: [Circles](#circles), the rows of the Transmutation Circle and the Ouroboros Circle | `Quicksilver`, `Reborn` |

- **Model must have,** for every station besides the list of [L00_Props › Workstations](L00_Props.md#workstations):
  - What changes with the work as one object for each work: `Part_Sign_<Work>` for what floats or turns (the game lets it breathe), `Part_Slit_<Work>` for what lies still (a liquid, a heap, a circle on the floor, a slit). The game shows the pair of one work.
  - Three levels of detail, and `COL_` boxes for everything that cannot be walked through; a circle has none.
- **Beside a station** stand the same three things everywhere, so each is known at first sight: a stone fire bowl with an iron band where it burns charcoal (`Socket_Hearth`), a short stone post with two brass cradles where its Bound Tool lies (`Socket_Tool`), a round stone dish on a foot for what a work leaves (`Socket_Leftover`).
- **Footprint:** two cells wide and one deep, the front on the long side. The Emberheart Forge and the Mingling Crucible take three by two; a circle lies inside two by two.
- **Glow:** the one magical touch of a station is its only light, in its [element colour](../../00_Basics/Colour_and_Light.md#3-element-colours). Two colours stand outside the elements: blight and slime `#A6D94A`, essence `#7BF0C0`.

## Makers

**`STATION_CINDER_KILN`**

```text
a squat beehive kiln of warm terracotta bricks on a low ring of cool grey stone, waist-high, closed at the top, without a chimney. An arched mouth in its front glows orange over a bed of charcoal. Two diamond-shaped cinders float above its crown, glowing orange
```

**`STATION_EMBERHEART_FORGE`**

```text
a broad hearth of rounded blue-grey stone blocks, chest-high, with a heavy arch and a keystone, without a hood or a chimney. Inside the arch floats a living coal as large as a pumpkin, shaped like a heart: a dark crust cracked with white-orange light and two bright round eyes. A stone ledge in front of the mouth
```

**`STATION_RUNE_ANVIL`**

```text
a heavy dark iron anvil on a round block of oak with an iron hoop, its face bright from striking. One diamond-shaped rune glows gold on its side. A short iron mallet with an oak handle hangs in the air above the face
```

**`STATION_CARVING_SPINDLE`**

```text
two thick oak discs, one lying on the floor and one floating at chest height above it, each ringed by a hoop of pale gold light. Between them a billet of timber stands upright and spins by itself. A brass chisel floats at its side with its edge on the wood, and one curl of shaving hangs in the air
```

**`STATION_BRAMBLE_VAT`**

```text
a wide oak tub with two iron hoops, hip-high, filled to the rim with dark green bark liquor. One thick thorny bramble vine with two large leaves winds around the tub and over its rim, glowing faint green
```

**`STATION_DRAWING_EYE`**

```text
a thick round slab of grey stone, a plain disc, standing upright on a low oak bench, chest-high, with a round hole through its middle: a rune eye. A band of orange light rings the hole. A glowing orange bar of iron floats free in the air, enters the hole from the left and leaves it on the right as one thin glowing wire that floats on through the air. The top of the bench is bare wood: only the slab stands on it
```

**`STATION_RIVET_STAMP`**

```text
a square die block of dark iron on a low square stone slab, waist-high. A heavy iron stamp block with a brass band floats free in the air a hand above it, held by nothing: open air on every side of both blocks and above them. On the middle of the die block lies one small glowing orange rivet, a short pin with a domed head
```

**`STATION_CASTING_BED`**

```text
a long, low bed of grey stone, knee-high, with the shape of a sword cut into its top and filled with glowing orange metal. One diamond-shaped violet rune glows at a corner of the bed
```

**`STATION_GRINDING_MAW`**

```text
a boulder of grey stone carved into a square face, chest-high: a heavy brow, two glowing orange eyes and a wide mouth with flat square stone teeth. A heap of pale powder lies on a plain flat stone tray under its jaw. The sides and the back of the boulder are bare rough rock
```

**`STATION_ESSENCE_ALEMBIC`**

```text
a large round glass flask on a brass tripod, chest-high, its long neck bent down to one side. It is half full of glowing violet essence, with one small pale ghost shape floating inside. One violet drop hangs under the end of the neck above a small brass cup
```

**`STATION_CRYSTAL_GARDEN`**

```text
a wide, shallow stone bowl on a short foot, waist-high, filled with glowing mint-green essence. A cluster of five tall, pale violet crystals grows out of it
```

**`STATION_FILAMENT_LOOM`**

```text
an upright oak frame as tall as the artisan: two posts and two crossbars on two feet. In its middle floats a tall quartz crystal. Copper wire winds around the crystal by itself, fed from a brass shuttle floating at the side
```

**`STATION_WISP_SNARE`**

```text
a brass hoop as wide as a shield on a slim oak post with a round stone foot, head-high. Three red feathers hang under the hoop. A small cloud of pale smoke is held inside the hoop, and one pearl of light sits on its rim
```

**`STATION_RUNE_SCRIBER`**

```text
a sloped writing desk of grey stone, waist-high, with a dark slate tablet on it that carries one glowing teal rune. A large white quill floats above the tablet, its tip on the rune. A small brass inkwell at the top of the desk
```

**`STATION_SAND_HEARTH`**

```text
a wide, shallow pan of red-brown clay on a stone foot, waist-high, filled with glowing orange molten sand. A clear glass ball as large as a head floats above the pan
```

**`STATION_THAW_FONT`**

```text
a shallow dish of grey stone on a slim foot, waist-high. A rough block of pale blue ice floats above it, and three drops of water fall from the block into the dish
```

**`STATION_SLIME_VAT`**

```text
a low oak tub with one iron hoop, knee-high. A big round lime-green slime with two dark eyes sits in it and bulges over the rim, one drip running down the staves. The hilt of an old sword sticks out of its back
```

## Mixers

All are round-bellied vessels with a swirl above them.

**`STATION_BINDING_CAULDRON`**

```text
a round-bellied black iron cauldron on three short legs, waist-high, full of amber glue. A thick amber spiral turns above it, and an oak paddle stands in the glue
```

**`STATION_MINGLING_CRUCIBLE`**

```text
a great round-bellied crucible of dark iron on three thick legs, chest-high, with one orange chevron rune glowing on its belly. Two ribbons of molten metal, one orange and one pale gold, twist around each other above it
```

**`STATION_POWDER_MORTAR`**

```text
a round-bellied mortar of pale stone on a short foot, waist-high, filled with yellow powder. An oak pestle floats in it, leaning, and a spiral of yellow dust turns above
```

**`STATION_WHIRLING_CAULDRON`**

```text
a round-bellied black iron cauldron on three short legs, waist-high, full of violet liquid. A small whirlwind of orange and violet bands, wide at the top and narrow at the bottom, spins above it
```

**`STATION_QUENCHING_FONT`**

```text
a round-bellied font of grey stone on a short foot, waist-high, full of pale teal water that glows. A white spiral of steam rises from it. A glowing orange sword blade without a hilt floats free in the air above the font, point down, with its tip in the water; open air around it and above it
```

**`STATION_STAR_CRUCIBLE`**

```text
a great round-bellied crucible of dark plum iron with a pale band under its rim, chest-high, on three thick legs. A cream-gold swirl rises from it and ends in one bright four-pointed star
```

**`STATION_INK_CAULDRON`**

```text
a small round-bellied black iron cauldron on three short legs, hip-high, with black ink running over its rim in three drips. A violet curl of smoke turns above it
```

**`STATION_WINTER_CAULDRON`**

```text
a round-bellied grey iron cauldron, waist-high, with a rim of white frost and a row of icicles hanging from it. A cyan swirl with one snowflake in its middle turns above
```

**`STATION_TWINING_FORGE`**

```text
a round-bellied firepot of red-brown clay on a stone ring, waist-high, with an arched mouth in its belly that glows orange. Above it two ribbons of grey metal twist around each other
```

## Stands

One plinth for all eight. On a stand with several works the sign and the slit change with the work; nothing else does, so what is cut into its plinth has no light.

**`STATION_PLINTH`**

```text
a waist-high plinth of cool blue-grey stone: a wide stepped foot, a column that narrows upward and a flat top slab with rounded edges. A narrow slit down the front of the column glows in the colour of the sign. The sign floats a hand above the top slab, as large as a head, and glows
```

| Stand | Set to | Sign | Colour | Its plinth alone has |
|---|---|---|---|---|
| Ember Stand | | A flame | Fire `#FF6A2B` | A stone fire bowl with an iron band beside it: the hearth |
| Spirit Stand | | A small pale ghost inside a ball of violet light | Arcane `#C04DFF` | A post with two brass cradles beside it, for the Bound Tool; one small lit sign on each half of the column |
| Sky Stand | Moonlight | A crescent moon with one four-pointed star | Physical `#F2F5F8` | A round stone dish on a foot beside it, for what a work leaves; two rings and twelve strokes cut round the slit |
| | Storm light | A lightning bolt in front of a dark ball of cloud | Lightning `#FFD83D` | |
| | Dawn light | A small sun: two rings and sixteen rays in two lengths | Holy `#FFE7A8` | |
| Shadow Stand | Blighted Steel | A sickly green drop with one eye, dripping | Blight `#A6D94A` | A foot laid of six stones; a ring with six strokes cut into the top slab |
| | Hexed Steel | A triangle pointing down with one eye in it | Arcane `#C04DFF` | |
| | Spent Shard | A dark ring with a black middle, one amber drop falling from it | Fire `#FF6A2B` | |
| Prism Stand | | A glass pyramid that splits one white ray into an orange, a yellow and a cyan ray | Holy `#FFE7A8` | Two rings, one in the other, cut into each half of the column |
| Frost Stand | | A snowflake | Frost `#4FD8F0` | Icicles under the top slab; small lit marks on the slab's edge and at the foot of the column |
| Ward Stand | | A cut teal gem under a glass bell | Essence `#7BF0C0` | A waisted column of three courses of blocks |
| Hourglass Stand | Aged Vitriol | A brass hourglass with glowing sand, floating askew | Holy `#FFE7A8` | A dial of twelve strokes cut round the slit |
| | Living Graft | A pink flower bud on a green stem with two leaves | Blight `#A6D94A` | |

- **Size:** the top slab lies 0.92 m high and takes three units side by side; the middle of the sign floats at 1.58 m. With what stands beside it a stand stays inside two cells by one.
- **Model must have,** besides the list of every station ([L00_Props › Workstations](L00_Props.md#workstations)):
  - The sign as `Part_Sign`. A stand with several works has `Part_Sign_<Work>` and `Part_Slit_<Work>` for each, all at the same place; the game shows one pair. Works: `Moon`, `Storm`, `Dawn`; `Blight`, `Hex`, `Hollow`; `Hourglass`, `Bloom`.
  - `Socket_Hearth` in the fire bowl (Ember Stand), `Socket_Tool` in the cradles (Spirit Stand), `Socket_Leftover` on the dish (Sky Stand).
  - Three levels of detail and `COL_` boxes for the foot, the column, the top slab and what stands beside.
- The small rings, dots and strokes of light round a sign in the pictures are an effect, not part of the model.

## Circles

**`STATION_CIRCLE`**

```text
a rune circle of light and nothing more: the stone floor around it is bare and empty. The floor is level ground of large plain grey stone slabs that reaches every edge of the frame. The rune circle, two steps wide, is drawn in light on these floor slabs, flat and level with them: two thin rings of light, one inside the other, with separate small rings, dots and short strokes of light between them
```

| Circle | Colour | Shown above it |
|---|---|---|
| Transmutation Circle | Arcane `#C04DFF` | A lump of grey iron on the left and a drop of quicksilver on the right, with an arrow of violet light arcing from the first to the second |
| Mirror Circle | Frost `#4FD8F0` | A thin upright pane of light across the middle, and one pale violet shard on each side of it, mirrored |
| Ouroboros Circle | Blight `#A6D94A` | The outer ring is a green snake biting its own tail; one pale ingot floats above the middle |

## Selected

One picture per station, alone on plain grey, each valid for the station's shape, materials and glow. All show the soft stylised look of [Style §2](../../00_Basics/Style.md#2-target-look). Each request is the style opener, the station's piece and the negatives; requests and AI model: [_Concepts/prompts.json](_Concepts/prompts.json).

What the pictures add to or change against the pieces:

- **In many:** carved sigils on stone and iron; ring handles on cauldrons and crucibles; small rings, dots and strokes of light around the floating sign or tool.
- **Makers:** 13 open flames in the mouth; 14 is 9:16, with tongs and a hammer on the ledge and a flat top slab; 16 brass fittings on the discs; 17 three feet and more than two leaves; 19 two oak chocks under the slab, which is carved, not plain; 20 the rivet stands upright, studs on the brass band; 24 the bed stands on stone blocks; 25 a nose; 27 a small valve wheel on the stand, the cup is a teacup on a bracket; 35 brass brackets; 41 the rune is a ring of many strokes; 47 the ice glows.
- **Mixers:** 40 a stirring stick; 48 a ladle and tongs on a bracket, three legs on a round base of stone paving; 51 the ribbons rise out of the open top of the pot and carry glowing sigils.
- **Stands:** 21 the column barely narrows; 43 sixteen rays in two lengths, the column is waisted; 45 the column is built of blocks; 54 the hourglass is tilted.
- **Circles:** 46 lies on a square of floor slabs, made before the piece named the bare floor.

**Makers**

| 13 Cinder Kiln | 14 Emberheart Forge | 15 Rune Anvil | 16 Carving Spindle |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_13_Cinder_Kiln.webp" alt="13 Cinder Kiln" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_14_Emberheart_Forge.webp" alt="14 Emberheart Forge" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_15_Rune_Anvil.webp" alt="15 Rune Anvil" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_16_Carving_Spindle.webp" alt="16 Carving Spindle" style="max-width:400px; max-height:400px;"> |

| 17 Bramble Vat | 19 Drawing Eye | 20 Rivet Stamp | 24 Casting Bed |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_17_Bramble_Vat.webp" alt="17 Bramble Vat" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_19_Drawing_Eye.webp" alt="19 Drawing Eye" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_20_Rivet_Stamp.webp" alt="20 Rivet Stamp" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_24_Casting_Bed.webp" alt="24 Casting Bed" style="max-width:400px; max-height:400px;"> |

| 25 Grinding Maw | 27 Essence Alembic | 33 Crystal Garden | 35 Filament Loom |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_25_Grinding_Maw.webp" alt="25 Grinding Maw" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_27_Essence_Alembic.webp" alt="27 Essence Alembic" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_33_Crystal_Garden.webp" alt="33 Crystal Garden" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_35_Filament_Loom.webp" alt="35 Filament Loom" style="max-width:400px; max-height:400px;"> |

| 39 Wisp Snare | 41 Rune Scriber | 42 Sand Hearth | 47 Thaw Font |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_39_Wisp_Snare.webp" alt="39 Wisp Snare" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_41_Rune_Scriber.webp" alt="41 Rune Scriber" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_42_Sand_Hearth.webp" alt="42 Sand Hearth" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_47_Thaw_Font.webp" alt="47 Thaw Font" style="max-width:400px; max-height:400px;"> |

| 49 Slime Vat |
| --- |
| <img src="_Concepts/L00_Workshop_Art_49_Slime_Vat.webp" alt="49 Slime Vat" style="max-width:400px; max-height:400px;"> |

**Mixers**

| 18 Binding Cauldron | 23 Mingling Crucible | 26 Powder Mortar | 28 Whirling Cauldron |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_18_Binding_Cauldron.webp" alt="18 Binding Cauldron" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_23_Mingling_Crucible.webp" alt="23 Mingling Crucible" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_26_Powder_Mortar.webp" alt="26 Powder Mortar" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_28_Whirling_Cauldron.webp" alt="28 Whirling Cauldron" style="max-width:400px; max-height:400px;"> |

| 30 Quenching Font | 38 Star Crucible | 40 Ink Cauldron | 48 Winter Cauldron |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_30_Quenching_Font.webp" alt="30 Quenching Font" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_38_Star_Crucible.webp" alt="38 Star Crucible" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_40_Ink_Cauldron.webp" alt="40 Ink Cauldron" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_48_Winter_Cauldron.webp" alt="48 Winter Cauldron" style="max-width:400px; max-height:400px;"> |

| 51 Twining Forge |
| --- |
| <img src="_Concepts/L00_Workshop_Art_51_Twining_Forge.webp" alt="51 Twining Forge" style="max-width:400px; max-height:400px;"> |

**Stands**

| 21 Ember Stand | 22 Spirit Stand | 29 Moon Stand | 31 Blight Stand |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_21_Ember_Stand.webp" alt="21 Ember Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_22_Spirit_Stand.webp" alt="22 Spirit Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_29_Moon_Stand.webp" alt="29 Moon Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_31_Blight_Stand.webp" alt="31 Blight Stand" style="max-width:400px; max-height:400px;"> |

| 32 Hex Stand | 34 Storm Stand | 36 Prism Stand | 43 Dawn Stand |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_32_Hex_Stand.webp" alt="32 Hex Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_34_Storm_Stand.webp" alt="34 Storm Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_36_Prism_Stand.webp" alt="36 Prism Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_43_Dawn_Stand.webp" alt="43 Dawn Stand" style="max-width:400px; max-height:400px;"> |

| 44 Frost Stand | 45 Ward Stand | 52 Bloom Stand | 53 Hollow Stand |
| --- | --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_44_Frost_Stand.webp" alt="44 Frost Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_45_Ward_Stand.webp" alt="45 Ward Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_52_Bloom_Stand.webp" alt="52 Bloom Stand" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_53_Hollow_Stand.webp" alt="53 Hollow Stand" style="max-width:400px; max-height:400px;"> |

| 54 Hourglass Stand |
| --- |
| <img src="_Concepts/L00_Workshop_Art_54_Hourglass_Stand.webp" alt="54 Hourglass Stand" style="max-width:400px; max-height:400px;"> |

**Circles**

| 37 Transmutation Circle | 46 Mirror Circle | 50 Ouroboros Circle |
| --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_37_Transmutation_Circle.webp" alt="37 Transmutation Circle" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_46_Mirror_Circle.webp" alt="46 Mirror Circle" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_50_Ouroboros_Circle.webp" alt="50 Ouroboros Circle" style="max-width:400px; max-height:400px;"> |

## Open Questions

- The glow of each station is modelled as a plain glowing part for now; it becomes VFX work ([Modeling Guidelines §8](../../../Guidelines/Modeling_Guidelines.md#8-parts-states-and-effects)).
- A furnace with a fire of its own (Cinder Kiln, Twining Forge) and the fire bowl beside it: is one of the two enough?
- The Emberheart Forge's masonry (302 px/m) and the Mingling Crucible (369 px/m) lie under the texel density of [Modeling Guidelines §6](../../../Guidelines/Modeling_Guidelines.md#6-textures--materials): a third texture set, or leave it?
