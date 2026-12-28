---
id: _Item_List
type: roster
status: Draft
---

# Item List

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **Balancing:** [Crafting](../../06_Balancing/Crafting.md)

## Overview

Everything a player can hold: weapons, weapon components, raw materials, the materials made from them and catalysts. Weapons and components have their own docs; raws and made materials are listed here until they need rules of their own. Look and modeling requirements of weapon components: [Items › Weapon Components](../../../Art_Direction/01_Shared/Items.md#weapon-components).

## Roster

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

Everything the workshop's chains run on. A recipe is one row: what goes in, at which station, and what is left over. One unit of each input goes in unless a number stands before it, and one unit comes out ([M_Resource_Processing](../../02_Systems/Processing/M_Resource_Processing.md)). Tiers are those of the technology tree ([M_Research](../../02_Systems/Progression/M_Research.md)); states are those of [M_Material_States](../../02_Systems/Processing/M_Material_States.md). A name in bold is a weapon modifier ([M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

A material has an identity that letters, names and looks use. It has no Element: a weapon gets its Element from a treatment ([M_Element_Effects](../../02_Systems/Combat/M_Element_Effects.md)). Base Damage of a payload: [Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage).

### Raw Materials

They come only from the realms, except for the Rejected Weapon. The tier is the first one that uses the raw. Every raw is a solid. Where each one comes from holds for now and is still open as a design: [Gaps](#gaps). Weights and chances: [Exploration › Nodes](../../06_Balancing/Exploration.md#nodes), [Combat › Mob Drops](../../06_Balancing/Combat.md#mob-drops).

Four of them are timbers for Hilts and shafts, one for each realm: Ironwood, Ash Wood, Ebony and Willow. Bog Oak is burned to Charcoal only.

| Raw | Tier | Goes into | Comes from |
| --- | --- | --- | --- |
| Iron Ore | I | Iron Ingot | Iron Veins in L01, L02 and L04 |
| Bog Oak | I | Charcoal | Trees in L01 |
| Ironwood | I | Turned Shaft | Trees in L01 |
| Thorned Pelt | II | Leather, Hide Glue | Bramble Stalkers and Barkbacks in L01 |
| Bark | II | Leather, Hide Glue | A chance extra of every tree in L01 |
| Brimstone | III | Brimstone Powder | Veins in L02 |
| Obsidian | III | Flux | Veins in L02 |
| Verdant Essence | II | Core, Essence | The horde of L01 |
| Salamander Ichor | IV | Maelstrom Draught, Core | Fire Salamanders and the horde of L02 |
| Quartz | V | Shard, Filament, Lens | Clusters in L03 |
| Star Metal | V | Star-steel | Veins in L03 |
| Glacial Ice-Ore | VII | Meltwater | Veins in L04 |
| Wraith Essence | VII | Frost Draught, Core | Frost Wraiths and the horde of L04 |
| Void Slime Core | VIII | Scrap, Core | The horde of L03 |
| Sap | VIII | Living Graft, Aged Vitriol | A rarer chance extra of every tree in L01 |
| Rejected Weapon | VIII | Scrap | The workshop: any finished weapon the team puts into the Slime Vat |
| Ash Wood | III | Turned Shaft | Trees in L02 |
| Ebony | V | Turned Shaft | Trees in L03 |
| Willow | VII | Turned Shaft | Trees in L04 |

### Leftovers

What a station leaves over besides its product. Another station takes it.

| Leftover | State | Left by | Goes into |
| --- | --- | --- | --- |
| Smoke | Vapour | Cinder Kiln (I), Emberheart Forge (I) | Smoke Wisp |
| Slag | Solid | Mingling Crucible (III) | Flux |
| Taint | Solid, and Tainted: it spoils what is Pure beside it | Sky Stand (IV), set to moonlight | Blighted Steel |

### Made Materials

A material of a later tier may be made at a station of an earlier one: the station learns that work in the material's tier ([_Prop_List › Stations of the Technology Tree](../Props/_Prop_List.md#stations-of-the-technology-tree)).

| Material | Tier | State | Made at | From | Leaves | Goes into |
| --- | --- | --- | --- | --- | --- | --- |
| Charcoal | I | Solid | Cinder Kiln | Bog Oak | Smoke | Iron Ingot, Molten Steel, Blasting Powder |
| Iron Ingot | I | Solid | Emberheart Forge | Iron Ore + Charcoal | Smoke | Glowing Ingot, Molten Steel, Quicksilver, Wisp Rune, **Heavy** |
| Glowing Ingot | I | Solid | Ember Stand | Iron Ingot |  | Forged Head, Wire, Blade |
| Forged Head | I | Solid | Rune Anvil | Glowing Ingot |  | Bound Tool, **Pierce**, **Forked** |
| Turned Shaft | I | Solid | Carving Spindle | Ironwood, or Ash Wood, Ebony or Willow |  | Hilt, Short Shaft, Long Shaft, **Long** |
| Leather | II | Solid | Bramble Vat | Thorned Pelt + Bark |  | Living Graft, **Swift** |
| Hide Glue | II | Paste | Whirling Cauldron | Thorned Pelt + Bark |  | **Swift** |
| Wire | II | Solid | Drawing Eye | Glowing Ingot |  | Rivets, Core, Filament, **Impact** |
| Rivets | II | Solid | Rivet Stamp | Wire |  | Harvest Rig, **Forked** |
| Bound Tool | II | Solid | Spirit Stand | Forged Head |  | Harvest Rig, or nothing: a helper that works a station |
| Harvest Rig | II | Solid | Rivet Stamp | Bound Tool + Turned Shaft + Rivets |  | Nothing: it is planted in a realm ([M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md)) |
| Molten Steel | III | Molten | Mingling Crucible | 2 Iron Ingot + Charcoal | Slag | Cast Steel |
| Cast Steel | III | Solid | Casting Bed | Molten Steel |  | Quenched Steel, Blighted Steel, Star-steel, Blessed Steel, Rimed Steel, Layered Billet, Blade, **Keen** |
| Flux | III | Powder | Grinding Maw | Slag + Obsidian |  | Star-steel, Lens |
| Brimstone Powder | III | Powder | Grinding Maw | Brimstone |  | Blasting Powder, **Burn** |
| Blasting Powder | III | Powder | Grinding Maw | Brimstone Powder + Charcoal |  | **Burst** |
| Essence | IV | Liquid | Essence Alembic | Verdant Essence |  | Maelstrom Draught, Moonwater, Shard, Wisp Ink |
| Maelstrom Draught | IV | Liquid | Whirling Cauldron | Essence + Salamander Ichor |  | **Ring** |
| Moonwater | IV | Liquid | Sky Stand | Essence | Taint | Quenched Steel |
| Quenched Steel | IV | Solid | Quenching Font | Cast Steel made Hot + Moonwater |  | **Hard** |
| Blighted Steel | IV | Solid | Shadow Stand | Cast Steel + Taint |  | Hexed Steel |
| Hexed Steel | IV | Solid | Shadow Stand | Blighted Steel |  | **Hex** |
| Shard | V | Solid | Crystal Garden | Quartz + Essence |  | Charged Shard, Attuned Shard, Frozen Shard |
| Charged Shard | V | Solid | Sky Stand | Shard |  | Quicksilver, Spent Shard, **Shock** |
| Filament | V | Solid | Filament Loom | Wire + Quartz |  | **Shock** |
| Attuned Shard | V | Solid | Prism Stand | Shard |  | **Seeking** |
| Quicksilver | V | Liquid | Transmutation Circle | 2 Iron Ingot + Charged Shard |  | **Seeking** |
| Star-steel | V | Solid | Mingling Crucible | Cast Steel + Star Metal + Flux |  | Blade, **Slayer** |
| Smoke Wisp | VI | Vapour | Wisp Snare | Smoke |  | Wisp Ink |
| Wisp Ink | VI | Liquid | Whirling Cauldron | Smoke Wisp + Essence |  | Wisp Rune |
| Wisp Rune | VI | Solid | Rune Scriber | Iron Ingot + Wisp Ink |  | **Chain** |
| Lens | VI | Solid | Sand Hearth | Quartz + Flux |  | **Focused** |
| Blessed Steel | VI | Solid | Sky Stand | Cast Steel |  | **Quell** |
| Rimed Steel | VII | Solid | Frost Stand | Cast Steel |  | **Broad** |
| Frozen Shard | VII | Solid | Frost Stand | Shard |  | Warded Shard |
| Warded Shard | VII | Solid | Ward Stand | Frozen Shard |  | Twin Shards |
| Twin Shards | VII | Solid | Mirror Circle | 2 Warded Shard |  | **Echo** |
| Meltwater | VII | Liquid | Thaw Font | Glacial Ice-Ore |  | Frost Draught |
| Frost Draught | VII | Liquid | Whirling Cauldron | Meltwater + Wraith Essence |  | **Chill** |
| Scrap | VIII | Solid | Slime Vat | Rejected Weapon + Void Slime Core |  | Reborn Ingot |
| Reborn Ingot | VIII | Solid | Transmutation Circle | 2 Scrap |  | Layered Billet |
| Layered Billet | VIII | Solid | Twining Forge | Reborn Ingot + Cast Steel made Hot |  | Blade, **Layered** |
| Living Graft | VIII | Solid | Hourglass Stand | Leather + Sap |  | **Hunger** |
| Spent Shard | VIII | Solid | Shadow Stand | Charged Shard |  | **Hunger** |
| Aged Vitriol | VIII | Liquid | Hourglass Stand | Sap |  | **Sunder** |

Three stations also have a recipe that gives a unit back and makes nothing new: the Sky Stand, set to moonlight, cleans, the Thaw Font thaws, the Ward Stand seals ([M_Material_States](../../02_Systems/Processing/M_Material_States.md#rules)).

### Components

The two parts of a weapon are made at stations like any material, and a modifier's materials are worked into them there ([M_Resource_Processing › Components](../../02_Systems/Processing/M_Resource_Processing.md#components)). Each comes in several stocks. The metal of a Blade and the essence of a Core set Base Damage ([Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage)); the timber of a Hilt or a shaft sets how long treatments last ([Crafting › Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber)).

| Component | Tier | Made at | From | Joined into |
| --- | --- | --- | --- | --- |
| [E_Blade](Components/E_Blade/E_Blade.md) | I | Rune Anvil | A blade metal made Hot: Iron Ingot (I), Cast Steel (III), Star-steel (V) or Layered Billet (VIII) | Sword |
| [E_Hilt](Components/E_Hilt/E_Hilt.md) | I | Carving Spindle | A Turned Shaft of Ironwood (I), Ash Wood (III), Ebony (V) or Willow (VII) | Sword |
| [E_Short_Shaft](Components/E_Short_Shaft/E_Short_Shaft.md) | I | Carving Spindle | A Turned Shaft of any of the four timbers | Wand |
| [E_Long_Shaft](Components/E_Long_Shaft/E_Long_Shaft.md) | I | Carving Spindle | A Turned Shaft of any of the four timbers | Staff |
| [E_Core](Components/E_Core/E_Core.md) | II | Spirit Stand | Wire + a mob's essence: Verdant Essence (II), Salamander Ichor (IV), Wraith Essence (VII) or Void Slime Core (VIII) | Wand, staff |

## Gaps

- **Where every raw comes from is open as a design.** The sources in the table are the ones the realms had before the technology tree, with the smallest additions that make every recipe possible: Bark and Sap as extras of the trees of L01, and one timber for each of the other realms. They hold until the realms are designed for the tree.
- The tier beside an essence is its first use in the tree, not the first moment it can become a Core: Salamander Ichor and Void Slime Core may be at hand earlier, depending on where the raws come from.
- Materials named in examples that the tree does not have: Ancient Bog-Wood, Sun-Forged metal, Phoenix Feather.
