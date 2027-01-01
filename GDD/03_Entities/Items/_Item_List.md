---
id: _Item_List
type: roster
status: Draft
---

# Item List

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **System:** [_Inventory_System](../../02_Systems/Inventory/_Inventory_System.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [Items › Data](../../../Technical_Design/Inventory/Items.md#data)

## Overview

Every item of the game: weapons, weapon components, materials, helpers and catalysts ([M_Item › Kinds of Items](../../02_Systems/Inventory/M_Item.md#kinds-of-items)). Weapons, components and catalysts have their own docs; the others are listed here until they need rules of their own. Look and modeling requirements of weapon components: [Items › Weapon Components](../../../Art_Direction/01_Shared/Items.md#weapon-components).

Every row of a table below is one item, of the kind its table stands for. The row of the catalysts in the Roster is their doc; the four items are in their own table.

## Roster

The items with a doc of their own.

| ID | Name | Group | Appears In | Status |
| --- | --- | --- | --- | --- |
| [E_Sword](Weapons/E_Sword/E_Sword.md) | Sword | Weapons | Workshop, realms | Draft |
| [E_Wand](Weapons/E_Wand/E_Wand.md) | Wand | Weapons | Workshop, realms | Draft |
| [E_Staff](Weapons/E_Staff/E_Staff.md) | Staff | Weapons | Workshop, realms | Draft |
| [E_Blade](Components/E_Blade/E_Blade.md) | Blade | Components | Workshop | Draft |
| [E_Core](Components/E_Core/E_Core.md) | Core | Components | Workshop | Draft |
| [E_Hilt](Components/E_Hilt/E_Hilt.md) | Hilt | Components | Workshop | Draft |
| [E_Short_Shaft](Components/E_Short_Shaft/E_Short_Shaft.md) | Short Shaft | Components | Workshop | Draft |
| [E_Long_Shaft](Components/E_Long_Shaft/E_Long_Shaft.md) | Long Shaft | Components | Workshop | Draft |
| [E_Primordial_Catalyst](Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) | Primordial Catalysts | Catalysts | Apex Arenas, workshop pedestal | Draft |

## Materials

Everything the workshop's chains run on. States are those of [M_Item](../../02_Systems/Inventory/M_Item.md#material-states).

A material has an identity that letters, names and looks use. It has no Element.

### Raw Materials

A raw comes from a realm, and no station makes it. With which tier of the technology tree each comes: [M_Research › The Tree](../../02_Systems/Progression/M_Research.md#the-tree). Every raw is a solid: a mob's essence comes home as its essence core, and sap comes home as a clot.

Four of them are timbers, one for each realm: Ironwood, Ash Wood, Ebony and Willow. They are the stocks of every Hilt and shaft ([M_Quality › Stocks](../../02_Systems/Crafting/M_Quality.md#stocks)).

| Raw |
| --- |
| Iron Ore |
| Bog Oak |
| Ironwood |
| Thorned Pelt |
| Bark |
| Brimstone |
| Obsidian |
| Verdant Essence Core |
| Salamander Essence Core |
| Quartz |
| Star Metal |
| Glacial Ice-Ore |
| Wraith Essence Core |
| Void Essence Core |
| Sap |
| Ash Wood |
| Ebony |
| Willow |

### Leftovers

What a station leaves over besides its product. The mark says that Smoke drifts ([M_Item › Shaped](../../02_Systems/Inventory/M_Item.md#shaped)).

| Leftover | State | Mark |
| --- | --- | --- |
| Smoke | Vapour | Drifts |
| Slag | Solid |  |
| Taint | Solid |  |

### Made Materials

What the stations make. Five of them are a name for another material with a condition on it, which is what the third column says: when the condition fades, the unit is the plain material again ([M_Item_Conditions › Where Conditions Are Used](../../02_Systems/Inventory/M_Item_Conditions.md#where-conditions-are-used)). The mark says which material bursts ([M_Item_Conditions › Clocks](../../02_Systems/Inventory/M_Item_Conditions.md#one-clock-per-material)).

The last three columns are the recipe ([M_Material_Processing › Recipes](../../02_Systems/Processing/M_Material_Processing.md#recipes)): the station, what goes in and what is left over. One unit of each ingredient goes in unless a number stands before it, and one unit comes out. Which of the stations are in the game: [_Prop_List › Stations](../Props/_Prop_List.md#stations). A Turned Shaft keeps the timber it is made from as its stock ([M_Quality › Stocks](../../02_Systems/Crafting/M_Quality.md#stocks)). Which materials go into a modifier: [M_Weapon_Modifiers › The Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md#the-modifiers).

| Material | State | A name for | Mark | Made at | From | Leaves |
| --- | --- | --- | --- | --- | --- | --- |
| Charcoal | Solid |  |  | Cinder Kiln | Bog Oak | Smoke |
| Iron Ingot | Solid |  |  | Emberheart Forge | Iron Ore + Charcoal | Smoke |
| Glowing Ingot | Solid | Iron Ingot that is Hot |  | Ember Stand | Iron Ingot |  |
| Forged Head | Solid |  |  | Rune Anvil | Glowing Ingot |  |
| Turned Shaft | Solid |  |  | Carving Spindle | Ironwood, Ash Wood, Ebony or Willow |  |
| Leather | Solid |  |  | Bramble Vat | Thorned Pelt + Bark |  |
| Hide Glue | Paste |  |  | Whirling Cauldron | Thorned Pelt + Bark |  |
| Verdant Essence | Essence |  |  | Essence Extractor | Verdant Essence Core |  |
| Wire | Solid |  |  | Drawing Eye | Glowing Ingot |  |
| Rivets | Solid |  |  | Rivet Stamp | Wire |  |
| Harvest Rig | Solid |  |  | Rivet Stamp | Imp Tier 1 + Turned Shaft + Rivets |  |
| Molten Steel | Molten |  |  | Mingling Crucible | 2 Iron Ingot + Charcoal | Slag |
| Cast Steel | Solid |  |  | Casting Bed | Molten Steel |  |
| Flux | Powder |  |  | Grinding Maw | Slag + Obsidian |  |
| Brimstone Powder | Powder |  |  | Grinding Maw | Brimstone |  |
| Blasting Powder | Powder |  | Bursts | Grinding Maw | Brimstone Powder + Charcoal |  |
| Salamander Essence | Essence |  |  | Essence Extractor | Salamander Essence Core |  |
| Essence Concentrate | Liquid |  |  | Essence Alembic | Verdant Essence |  |
| Maelstrom Draught | Liquid |  |  | Whirling Cauldron | Essence Concentrate + Salamander Essence |  |
| Moonwater | Liquid |  |  | Sky Stand | Essence Concentrate | Taint |
| Quenched Steel | Solid |  |  | Quenching Font | Cast Steel that is Hot + Moonwater |  |
| Blighted Steel | Solid |  |  | Shadow Stand | Cast Steel + Taint |  |
| Hexed Steel | Solid |  |  | Shadow Stand | Blighted Steel |  |
| Shard | Solid |  |  | Crystal Garden | Quartz + Essence Concentrate |  |
| Charged Shard | Solid | Shard that is Charged |  | Sky Stand | Shard |  |
| Filament | Solid |  |  | Filament Loom | Wire + Quartz |  |
| Attuned Shard | Solid |  |  | Prism Stand | Shard |  |
| Quicksilver | Liquid |  |  | Transmutation Circle | 2 Iron Ingot + Charged Shard |  |
| Star-steel | Solid |  |  | Mingling Crucible | Cast Steel + Star Metal + Flux |  |
| Bound Smoke | Vapour |  |  | Smoke Snare | Smoke |  |
| Smoke Ink | Liquid |  |  | Whirling Cauldron | Essence Concentrate + Bound Smoke |  |
| Smoke Rune | Solid |  |  | Rune Scriber | Iron Ingot + Smoke Ink |  |
| Lens | Solid |  |  | Sand Hearth | Quartz + Flux |  |
| Blessed Steel | Solid |  |  | Sky Stand | Cast Steel |  |
| Rimed Steel | Solid | Cast Steel that is Cold |  | Frost Stand | Cast Steel |  |
| Frozen Shard | Solid | Shard that is Cold |  | Frost Stand | Shard |  |
| Warded Shard | Solid | Shard that is Cold and Sealed |  | Ward Stand | Frozen Shard |  |
| Twin Shards | Solid |  |  | Mirror Circle | 2 Warded Shard |  |
| Meltwater | Liquid |  |  | Thaw Font | Glacial Ice-Ore |  |
| Wraith Essence | Essence |  |  | Essence Extractor | Wraith Essence Core |  |
| Frost Draught | Liquid |  |  | Whirling Cauldron | Meltwater + Wraith Essence |  |
| Void Essence | Essence |  |  | Essence Extractor | Void Essence Core |  |
| Scrap | Solid |  |  | Slime Vat | Rejected Weapon + Void Essence |  |
| Reborn Ingot | Solid |  |  | Transmutation Circle | 2 Scrap |  |
| Layered Billet | Solid |  |  | Twining Forge | Reborn Ingot + Cast Steel that is Hot |  |
| Living Graft | Solid |  |  | Hourglass Stand | Leather + Sap |  |
| Spent Shard | Solid |  |  | Shadow Stand | Charged Shard |  |
| Aged Vitriol | Liquid |  |  | Hourglass Stand | Sap |  |

Two Shards show what they are: an Attuned Shard turns towards its Element, and a Spent Shard is empty and thirsty.

### Blade Metals

What the Ember Stand makes Hot, and what a Blade is forged from. Only the hot Iron Ingot has a name of its own.

| Blade metal |
| --- |
| Iron Ingot |
| Cast Steel |
| Star-steel |
| Layered Billet |

### Components

The two parts of a weapon ([M_Assembly › Foundation and Payload](../../02_Systems/Crafting/M_Assembly.md#foundation-and-payload)). They are made at stations as a material is, and the columns say the same. The first ingredient is the stock of the component: any of the materials it names, or the timber of the Turned Shaft ([M_Quality › Stocks](../../02_Systems/Crafting/M_Quality.md#stocks)).

| Component | Made at | From |
| --- | --- | --- |
| Blade | Rune Anvil | Iron Ingot, Cast Steel, Star-steel or Layered Billet that is Hot |
| Hilt | Carving Spindle | Turned Shaft |
| Short Shaft | Carving Spindle | Turned Shaft |
| Long Shaft | Carving Spindle | Turned Shaft |
| Core | Spirit Stand | Verdant Essence, Salamander Essence, Wraith Essence or Void Essence + Wire |

### Fire

The one material in the state Flame ([M_Item › Flame](../../02_Systems/Inventory/M_Item.md#flame)).

| Material | State |
| --- | --- |
| Ember | Flame |

## Helpers

What works a station or moves a material without a player ([M_Helpers](../../02_Systems/Transport/M_Helpers.md)). Each tier is an item of its own.

| Helper | Made at | From |
| --- | --- | --- |
| Imp Tier 1 | Spirit Stand | Forged Head |
| Imp Tier 2 | Spirit Stand | 2 Imp Tier 1 |
| Imp Tier 3 | Spirit Stand | 2 Imp Tier 2 |
| Pixie Tier 1 | Spirit Stand | Turned Shaft |
| Pixie Tier 2 | Spirit Stand | 2 Pixie Tier 1 |
| Pixie Tier 3 | Spirit Stand | 2 Pixie Tier 2 |
| Nixie Tier 1 | Spirit Stand | Pixie Tier 1 + anything Shapeless |
| Nixie Tier 2 | Spirit Stand | Pixie Tier 2 + anything Shapeless, or 2 Nixie Tier 1 |
| Nixie Tier 3 | Spirit Stand | Pixie Tier 3 + anything Shapeless, or 2 Nixie Tier 2 |

## Catalysts

The four Primordial Catalysts ([E_Primordial_Catalyst](Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md)).

| Catalyst |
| --- |
| Ignis Core |
| Astral Prism |
| Sylvan Spire |
| Glacial Heart |

## Gaps

- Materials named in examples that the list does not have: Ancient Bog-Wood, Sun-Forged metal, Phoenix Feather.

## Waits for Later Steps

What the list holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Where every raw comes from:** with Exploration. Until then the merchant sells them ([Progression › Goods](../../06_Balancing/Progression.md#goods)).
- **The Rejected Weapon,** the raw of Scrap. It is any finished weapon that the team puts into the Slime Vat, so it is a weapon and no item of its own; its row returns with the Slime Vat.
- **The doc of the catalysts,** with their guardians and their pedestal: with Endgame.
