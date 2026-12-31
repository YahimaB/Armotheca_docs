---
id: Operation_Pool
type: overview
status: Draft
---

# Operation Pool

> **Vision:** [Vision](Vision.md) · **System:** [_Processing_System](../02_Systems/Processing/_Processing_System.md) · **Technical:** [_Processing_Module › Data](../../Technical_Design/Processing/_Processing_Module.md#data)

Every smithing, alchemical and magical operation that could be done to a material. A station does one or more operations of the list, and the technology tree uses some of them. The rest is the pool for alternate recipes and later stations: ideas, not yet part of the design. An operation that is adopted is named on its station in [_Prop_List › Stations of the Technology Tree](../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree).

## How to Read It

- **An operation changes a state, a condition or a form** of a material ([M_Item › Material States](../02_Systems/Inventory/M_Item.md#material-states), [M_Item_Conditions](../02_Systems/Inventory/M_Item_Conditions.md)). The tree uses only four conditions: Hot, Cold, Charged and Sealed. Any other change, such as a curse or a blessing, makes a new material there. The [Map of Changes](#map-of-changes) shows which operations turn one state into another.
- **The [Operation Lists](#operation-lists)** say for each operation what it does and why a factory would care. "Used by" names the station that does it and the first tier in which that station has a work that needs it. This can be a later tier than the station's own.
- **"—" in "Used by"** marks an operation no station does yet. [Left Out](#left-out) lists all of them in one place.
- **How much is used:** the tree uses 57 of the 103 operations: Breaking Down 5 of 10; Fire 6 of 11; Shaping 7 of 10; Joining and Mixing 6 of 9; Liquids 5 of 13; Vapours 1 of 8; Cold 4 of 6; Time and Life 4 of 8; Essence and Magic 16 of 23; Winning Back 3 of 5.

## Map of Changes

Operations that keep the state are in the lists below.

| From ↓ · To → | Solid | Powder | Paste | Liquid | Molten | Vapour | Flame | Essence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Solid** | Forge, carve, draw | Crush, calcine, char | Knead, amalgamate | Dissolve, press, render | Smelt, melt | Sublimate | Burn | Extract, sacrifice |
| **Powder** | Sinter, press, fire | Blend, sieve | Wet, bind | Dissolve, steep | Fuse | Scatter, fume | Flash | Leach |
| **Paste** | Set, cure, fire | Dry and grind | Knead | Thin | Fuse | Boil off | Burn | — |
| **Liquid** | Freeze, precipitate, crystallise | Evaporate to salt | Reduce, thicken | Mix, filter, ferment | — | Boil, distil | Ignite (oils) | Distil the spirit |
| **Molten** | Cast, quench | Shot, spray | — | — | Alloy, skim | — | — | — |
| **Vapour** | Deposit | Soot | — | Condense | — | Scrub, mix | Ignite | Capture |
| **Flame** | — | Ash | — | — | — | Smoke | Feed, bank | Kindle a spirit |
| **Essence** | Crystallise, bind into a part | — | — | Dissolve into a bath | — | Release | Discharge | Attune, purify |

## Operation Lists

### 1. Breaking Down

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Crush | Solid → powder | More surface: the next step runs faster | III · Grinding Maw |
| Saw, split | A log or block → planks, billets | One input, several sizes of output | I · Carving Spindle |
| Shred, card | Bark, pelt → fibre | Feeds every binding and winding | — |
| Press | Squeezes the liquid out of a solid | Two outputs: juice and cake | — |
| Render | Fat, bone → oil, glue | Slow heat; gives fuel and a bath liquid | II · Whirling Cauldron |
| Sieve | Sorts a powder by grain | Rejects go back to the crusher: a loop | III · Grinding Maw |
| Leach | Water washes a salt out of ash or ore | Leaves spent ash and a weak liquid to boil down | — |
| Dissolve | A solid vanishes into a solvent | The solvent is used up or must be won back | — |
| Scrap | A weapon → its parts | Rejects become stock again | VIII · Slime Vat |
| Rot | A solid decays into slime, gas and salts | Slow, smelly, and gives things nothing else gives | — |

### 2. Fire

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Char | Timber → charcoal, without air | Fuel for everything; gives tar and smoke | I · Cinder Kiln |
| Smelt | Ore → metal and slag | Yield depends on flux and heat | I · Emberheart Forge |
| Melt | Solid → molten | Molten stock sets unless kept hot | III · Mingling Crucible |
| Roast | Drives sulphur and water out of ore | Better smelting; gives fumes to catch | — |
| Calcine | Burns a solid to a white calx | Makes lime, ash and pigments for inks | — |
| Fire | Clay or sand → pottery, glass | Makes the vessels the liquids need | VI · Sand Hearth |
| Anneal | Slow cooling makes a part soft | A part must be softened before it is drawn or etched | II · Drawing Eye |
| Boil, reduce | A liquid thickens | Concentrates a bath; too far and it burns | — |
| Burn | A solid → heat and ash | Any waste can be a fuel, at some rate | — |
| Flash | A powder burns at once | A charge for a Burst; dangerous to store | III · Grinding Maw |
| Pack-fire | A part is baked in a bed of powder and takes its nature | A slow bake; the powder is spent | — |

### 3. Shaping

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Forge | Hot metal is hammered to shape | Only works while the part is hot | I · Rune Anvil |
| Cast | Molten metal sets in a mould | Many equal parts; the mould wears out | III · Casting Bed |
| Draw | A rod is pulled into wire | Each pass thinner; needs annealing between | II · Drawing Eye |
| Roll | An ingot → plate | Plates for runes, sheets for vessels | — |
| Turn, carve | Wood or bone on a lathe | Shafts, grips, moulds | I · Carving Spindle |
| Grind, hone | Gives the edge | Hand work decides the Quality | — |
| Fold | Layers of metal are welded and folded | Mixes two metals without melting them | VIII · Twining Forge |
| Wind, weave | Wire or fibre around a core | Staves, grips, coils | V · Filament Loom |
| Blow | Molten glass → vessels, lenses | Phials, bell jars, lenses for Shape | VI · Sand Hearth |
| Sinter | A pressed powder is baked solid | A way to make parts from metals that will not melt | — |

### 4. Joining and Mixing

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Alloy | Two molten metals mix by ratio | The ratio decides the metal | III · Mingling Crucible |
| Amalgamate | A metal dissolves in quicksilver into a paste | Spread it, heat it, and the metal stays as a skin: gilding | — |
| Blend | Powders are mixed by recipe | Inks, charges, fluxes | III · Grinding Maw; VI · Whirling Cauldron |
| Bind | Glue, resin or cord holds parts | Needs curing time | II · Whirling Cauldron |
| Rivet, fit | Parts are joined cold | Recipes with several inputs | II · Rivet Stamp |
| Plate, gild | A thin skin of one metal on another | A rare metal goes a long way | — |
| Inlay | A groove is filled with another material | Carries runes, wire, crystal | VI · Rune Scriber |
| Graft | A living part is joined to another | The joint must heal before use | VIII · Hourglass Stand |
| Emulsify | Oil and water are forced to mix | Unstable; separates if left | — |

### 5. Liquids

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Steep, infuse | A liquid takes a property from a solid | Time decides the strength | — |
| Soak | A solid takes up a liquid | Wood, leather and cores drink a bath | — |
| Brew | Several ingredients are cooked into one liquid | Order and timing matter | IV · Whirling Cauldron |
| Ferment | A living culture changes a liquid | Slow batches; the culture must be kept alive | VIII · Hourglass Stand |
| Distil | Boil, then condense: the strong part comes over | Two outputs, and each pass is purer | IV · Essence Alembic |
| Filter | Takes solids out of a liquid | The filter clogs and is itself a product | — |
| Settle, decant | Heavy parts sink, the clear part is poured off | Needs a still tank and time | — |
| Precipitate | A reagent makes a solid fall out | A way to win a metal back from a bath | — |
| Neutralise | An acid and a base cancel out | Makes waste safe, gives salts | — |
| Quench | A hot part is plunged in a liquid | The part takes the liquid's nature | IV · Quenching Font |
| Pickle, etch | An acid eats a solid where it is not masked | Cleans, or writes a pattern | — |
| Dye, stain | A liquid colours a solid | Marks a part as attuned | — |
| Tan | A pelt soaks in bark liquor → leather | Slow; eats bark, gives spent liquor | II · Bramble Vat |

### 6. Vapours

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Evaporate | A liquid leaves its salts behind | Wide pans, slow, free heat helps | — |
| Sublimate | A solid turns to vapour without melting | Purifies things that cannot be distilled | — |
| Condense | A vapour turns back to liquid on something cold | Needs a cold source nearby | — |
| Deposit | A vapour grows a solid crust or crystals | Coats a part, or grows a crystal from nothing | — |
| Fume, smoke | A solid sits in a vapour | Cures leather, blackens steel, preserves | — |
| Capture | A gas or a breath is caught in a vessel | Smoke, mist and miasma become stock | VI · Smoke Snare |
| Scrub | A vapour is washed through a liquid | Cleans the air and loads the liquid | — |
| Pressurise | A vapour is squeezed | Stored force: bellows, launchers | — |

### 7. Cold

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Chill | Makes and keeps something cold | A cold chain from storage to station | VII · Frost Stand |
| Freeze | Liquid → solid | A liquid can be carried as a block | VII · Frost Stand |
| Thaw | Frozen → liquid, at a set pace | The melt is a product | VII · Thaw Font |
| Shatter | A frozen part is broken into shards | Crushes what cannot be crushed warm | — |
| Freeze out | Cold separates a mixture | Distilling without fire | — |
| Preserve | Cold stops rot and fading | Buys time for perishables | VII · Ward Stand |

### 8. Time and Life

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Season, dry | Green timber → worked timber | Stock that must be laid in early | — |
| Cure | A paste or a hide sets with time | A buffer the line has to wait for | II · Bramble Vat |
| Age | A liquid or a part matures | The longer, the stronger: storage as a machine | VIII · Hourglass Stand |
| Grow | A seed crystal or a plant gains mass | Slow; a bigger harvest for patience | V · Crystal Garden |
| Cultivate | A fungus, a mould or a slime is kept and fed | A living station that dies if starved | VIII · Slime Vat |
| Hatch | An egg or a spore becomes a creature | Makes a raw without an expedition | — |
| Compost | Waste → soil and gas | Closes the loop for every organic waste | — |
| Petrify | A living thing turns to stone | Makes a rare stone from a common plant | — |

### 9. Essence and Magic

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Extract | Pulls the essence out of an essence core | What is left of the core can be a second output | II · Essence Extractor |
| Bind | Puts an essence or a spirit into a vessel or a part | The vessel must be good enough to hold it | II · Spirit Stand |
| Imbue | An essence soaks into a solid | The solid must be prepared: soft, clean, cold | — |
| Attune | Gives a material one Element | What stands next to the station decides the Element | V · Prism Stand |
| Purify | Takes the taint out | Makes a tainted waste that must go somewhere | IV · Sky Stand |
| Corrupt | Adds taint on purpose | Some recipes want it | IV · Shadow Stand |
| Charge | Stores energy in a crystal or a part | Charge leaks; lines want it fresh | V · Sky Stand |
| Discharge | Lets the energy out in one stroke | Welds, splits, shocks a bath | V · Mingling Crucible; VIII · Shadow Stand |
| Inscribe | Cuts or inks a rune | The rune is a part in itself, built in ranks | VI · Rune Scriber |
| Seal, ward | Stops a condition from fading | Lets a hot, cold or charged part travel | VII · Ward Stand |
| Awaken | Makes a made thing act by itself | Automation: engines, pixies, golems | II · Spirit Stand |
| Consecrate | Blesses a thing | Needs a pure input and a clean room | VI · Sky Stand |
| Curse | Lays a curse on a thing | Paid with a sacrifice | IV · Shadow Stand |
| Sacrifice | Destroys an item for a boon | A sink for weapons and rare raws | — |
| Transmute | Turns one material into another, at a loss | Common raws stay useful | V · Transmutation Circle |
| Multiply | A seed of a thing makes more of it | Needs a first piece from a realm | V · Crystal Garden |
| Resonate | Two parts are tuned to the same pitch | Two lines must deliver a matched pair | — |
| Mirror | Copies a property from one part to another | A master part feeds many copies, and wears out | VII · Mirror Circle |
| Expose | A part lies under a moon, a storm, a realm's sky | Only works at certain times or places | IV · Sky Stand |
| Conjure | Draws a material out of the void | Raws without an expedition, for a price | — |
| Banish | Sends waste to the void | A paid way out when a loop is not closed | — |
| Quicken, still | Speeds up or slows down time in one station | Spends essence to cut a waiting time | — |
| Name | The maker gives the finished weapon its name | A last rite done by hand | — |

### 10. Winning Back

| Operation | What it does | Why it is interesting | Used by |
| --- | --- | --- | --- |
| Skim | Takes slag off a melt | The slag is a raw for flux | III · Mingling Crucible |
| Regenerate | A spent reagent is made fresh | Reagents circle; they are not eaten | VIII · Transmutation Circle |
| Re-smelt | Scrap goes back to the melt | Rejects cost time, not raws | VIII · Transmutation Circle |
| Wash out | A bath's metal is won back before it is dumped | The dearest baths pay for the wash | — |
| Burn off | A waste is burned for heat | Every loop ends in a fire | — |

## Left Out

Shred, card; Press; Leach; Dissolve; Rot; Roast; Calcine; Boil, reduce; Burn; Pack-fire; Roll; Grind, hone; Sinter; Amalgamate; Plate, gild; Emulsify; Steep, infuse; Soak; Filter; Settle, decant; Precipitate; Neutralise; Pickle, etch; Dye, stain; Evaporate; Sublimate; Condense; Deposit; Fume, smoke; Scrub; Pressurise; Shatter; Freeze out; Season, dry; Hatch; Compost; Petrify; Imbue; Sacrifice; Resonate; Conjure; Banish; Quicken, still; Name; Wash out; Burn off.

## Open Questions

- Alternate recipes come later, from the blueprints that Academy and Collectors already pay with ([M_Currencies](../02_Systems/Progression/M_Currencies.md)). Which operation makes the first ones worth having?
