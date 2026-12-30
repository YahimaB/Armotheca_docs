---
id: _Item_List
type: roster
status: Draft
---

# Item List

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **System:** [_Inventory_System](../../02_Systems/Inventory/_Inventory_System.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [Items › Data](../../../Technical_Design/Inventory/Items.md#data)

## Overview

Every item of the game: weapons, weapon components, materials, helpers, letters and catalysts ([M_Item › Kinds of Items](../../02_Systems/Inventory/M_Item.md#kinds-of-items)). Weapons, components and catalysts have their own docs; the others are listed here until they need rules of their own. Look and modeling requirements of weapon components: [Items › Weapon Components](../../../Art_Direction/01_Shared/Items.md#weapon-components).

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

A raw comes from a realm, and no station makes it. Every raw is a solid: a mob's essence comes home as its essence core, and sap comes home as a clot.

Four of them are timbers, one for each realm: Ironwood, Ash Wood, Ebony and Willow.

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

| Material | State | A name for | Mark |
| --- | --- | --- | --- |
| Charcoal | Solid |  |  |
| Iron Ingot | Solid |  |  |
| Glowing Ingot | Solid | Iron Ingot that is Hot |  |
| Forged Head | Solid |  |  |
| Turned Shaft | Solid |  |  |
| Leather | Solid |  |  |
| Hide Glue | Paste |  |  |
| Verdant Essence | Essence |  |  |
| Wire | Solid |  |  |
| Rivets | Solid |  |  |
| Harvest Rig | Solid |  |  |
| Molten Steel | Molten |  |  |
| Cast Steel | Solid |  |  |
| Flux | Powder |  |  |
| Brimstone Powder | Powder |  |  |
| Blasting Powder | Powder |  | Bursts |
| Salamander Essence | Essence |  |  |
| Essence Concentrate | Liquid |  |  |
| Maelstrom Draught | Liquid |  |  |
| Moonwater | Liquid |  |  |
| Quenched Steel | Solid |  |  |
| Blighted Steel | Solid |  |  |
| Hexed Steel | Solid |  |  |
| Shard | Solid |  |  |
| Charged Shard | Solid | Shard that is Charged |  |
| Filament | Solid |  |  |
| Attuned Shard | Solid |  |  |
| Quicksilver | Liquid |  |  |
| Star-steel | Solid |  |  |
| Bound Smoke | Vapour |  |  |
| Smoke Ink | Liquid |  |  |
| Smoke Rune | Solid |  |  |
| Lens | Solid |  |  |
| Blessed Steel | Solid |  |  |
| Rimed Steel | Solid | Cast Steel that is Cold |  |
| Frozen Shard | Solid | Shard that is Cold |  |
| Warded Shard | Solid | Shard that is Cold and Sealed |  |
| Twin Shards | Solid |  |  |
| Meltwater | Liquid |  |  |
| Wraith Essence | Essence |  |  |
| Frost Draught | Liquid |  |  |
| Void Essence | Essence |  |  |
| Scrap | Solid |  |  |
| Reborn Ingot | Solid |  |  |
| Layered Billet | Solid |  |  |
| Living Graft | Solid |  |  |
| Spent Shard | Solid |  |  |
| Aged Vitriol | Liquid |  |  |

Two Shards show what they are: an Attuned Shard turns towards its Element, and a Spent Shard is empty and thirsty.

### Fire

The one material in the state Flame ([M_Item › Flame](../../02_Systems/Inventory/M_Item.md#flame)).

| Material | State |
| --- | --- |
| Ember | Flame |

## Helpers

What works a station or moves a material without a player.

| Helper |
| --- |
| Imp |
| Pixie |
| Nixie |

## Letters

| Letter |
| --- |
| Letter |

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

- **The recipes:** the tier of every material, the station that makes it, what goes in, what is left over and what it goes into; where every raw comes from; the two recipes that give a unit back, thawing and sealing. With Processing, Research and Exploration.
- **The Rejected Weapon,** the raw of Scrap. It is any finished weapon that the team puts into the Slime Vat, so it is a weapon and no item of its own; its row returns with the recipes.
- **What a helper is made from, what it does and how two are merged:** with Processing.
- **The stocks of the components** and what each sets on a weapon, and the modifiers that the materials go into: with Crafting.
- **The docs of the weapons and of the components:** with Crafting. **The doc of the catalysts,** with their guardians and their pedestal: with Endgame.
- **What a letter says:** with Orders.
