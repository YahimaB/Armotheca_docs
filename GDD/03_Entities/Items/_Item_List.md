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

Everything the workshop's chains run on. A recipe is one row: what goes in, at which station, and what is left over ([M_Resource_Processing](../../02_Systems/Processing/M_Resource_Processing.md)). Tiers are those of the technology tree ([M_Research](../../02_Systems/Progression/M_Research.md)); states are those of [M_Material_States](../../02_Systems/Processing/M_Material_States.md). A name in bold is a weapon modifier ([M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

A material has an identity that letters, names and looks use. It has no Element: a weapon gets its Element from a treatment ([M_Element_Effects](../../02_Systems/Combat/M_Element_Effects.md)). Base Damage of a payload: [Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage).

### Raw Materials

They come only from the realms. The tier is the first one that uses the raw. Where each one comes from is open: [Gaps](#gaps).

Four of them are timbers for Hilts and shafts, one for each realm: Ironwood, Ash Wood, Ebony and Willow. Bog Oak is burned to Charcoal only.

| Raw | Tier | Goes into |
| --- | --- | --- |
| Iron Ore | I | Iron Ingot |
| Bog Oak | I | Charcoal |
| Ironwood | I | Turned Shaft |
| Thorned Pelt | II | Leather, Hide Glue |
| Bark | II | Leather, Hide Glue |
| Brimstone | III | Brimstone Powder |
| Obsidian | III | Flux |
| Verdant Essence | II | Core, Essence |
| Salamander Ichor | IV | Maelstrom Draught, Core |
| Quartz | V | Shard, Filament, Lens |
| Star Metal | V | Star-steel |
| Glacial Ice-Ore | VII | Meltwater |
| Wraith Essence | VII | Frost Draught, Core |
| Void Slime Core | VIII | Scrap, Core |
| Sap | VIII | Living Graft, Aged Vitriol |
| Rejected Weapon | VIII | Scrap |
| Ash Wood | III | Turned Shaft |
| Ebony | V | Turned Shaft |
| Willow | VII | Turned Shaft |

### Leftovers

What a station leaves over besides its product. Another station takes it.

| Leftover | Left by | Goes into |
| --- | --- | --- |
| Smoke | Cinder Kiln (I), Emberheart Forge (I) | Smoke Wisp |
| Slag | Mingling Crucible (III) | Flux |
| Taint | Moon Stand (IV) | Blighted Steel |

### Made Materials

| Material | Tier | State | Made at | From | Leaves | Goes into |
| --- | --- | --- | --- | --- | --- | --- |
| Charcoal | I | Solid | Cinder Kiln | Bog Oak | Smoke | Iron Ingot, Molten Steel, Blasting Powder |
| Iron Ingot | I | Solid | Emberheart Forge | Iron Ore + Charcoal | Smoke | Glowing Ingot, Molten Steel, Quicksilver, Wisp Rune, **Heavy** |
| Glowing Ingot | I | Solid | Ember Stand | Iron Ingot |  | Forged Head, Wire, Blade |
| Forged Head | I | Solid | Rune Anvil | Glowing Ingot |  | Bound Tool, **Pierce**, **Forked** |
| Turned Shaft | I | Solid | Carving Spindle | Ironwood, or Ash Wood, Ebony or Willow |  | Hilt, Short Shaft, Long Shaft, **Long** |
| Leather | II | Solid | Bramble Vat | Thorned Pelt + Bark |  | Living Graft, **Swift** |
| Hide Glue | II | Paste | Binding Cauldron | Thorned Pelt + Bark |  | **Swift** |
| Wire | II | Solid | Drawing Eye | Glowing Ingot |  | Rivets, Core, Filament, **Impact** |
| Rivets | II | Solid | Rivet Stamp | Wire |  | **Forked** |
| Bound Tool | II | Solid | Spirit Stand | Forged Head |  | Nothing: a helper that works a station |
| Molten Steel | III | Molten | Mingling Crucible | Iron Ingot + Charcoal | Slag | Cast Steel |
| Cast Steel | III | Solid | Casting Bed | Molten Steel |  | Quenched Steel, Blighted Steel, Star-steel, Blessed Steel, Rimed Steel, Layered Billet, Blade, **Keen** |
| Flux | III | Powder | Grinding Maw | Slag + Obsidian |  | Star-steel, Lens |
| Brimstone Powder | III | Powder | Grinding Maw | Brimstone |  | Blasting Powder, **Burn** |
| Blasting Powder | III | Powder | Powder Mortar | Brimstone Powder + Charcoal |  | **Burst** |
| Essence | IV | Liquid | Essence Alembic | Verdant Essence |  | Maelstrom Draught, Moonwater, Shard, Wisp Ink |
| Maelstrom Draught | IV | Liquid | Whirling Cauldron | Essence + Salamander Ichor |  | **Ring** |
| Moonwater | IV | Liquid | Moon Stand | Essence | Taint | Quenched Steel |
| Quenched Steel | IV | Solid | Quenching Font | Cast Steel + Moonwater |  | **Hard** |
| Blighted Steel | IV | Solid | Blight Stand | Cast Steel + Taint |  | Hexed Steel |
| Hexed Steel | IV | Solid | Hex Stand | Blighted Steel |  | **Hex** |
| Shard | V | Solid | Crystal Garden | Quartz + Essence |  | Charged Shard, Attuned Shard, Frozen Shard |
| Charged Shard | V | Solid | Storm Stand | Shard |  | Quicksilver, Spent Shard, **Shock** |
| Filament | V | Solid | Filament Loom | Wire + Quartz |  | **Shock** |
| Attuned Shard | V | Solid | Prism Stand | Shard |  | **Seeking** |
| Quicksilver | V | Liquid | Transmutation Circle | Iron Ingot + Charged Shard |  | **Seeking** |
| Star-steel | V | Solid | Star Crucible | Cast Steel + Star Metal + Flux |  | Blade, **Slayer** |
| Smoke Wisp | VI | Vapour | Wisp Snare | Smoke |  | Wisp Ink |
| Wisp Ink | VI | Liquid | Ink Cauldron | Smoke Wisp + Essence |  | Wisp Rune |
| Wisp Rune | VI | Solid | Rune Scriber | Iron Ingot + Wisp Ink |  | **Chain** |
| Lens | VI | Solid | Sand Hearth | Quartz + Flux |  | **Focused** |
| Blessed Steel | VI | Solid | Dawn Stand | Cast Steel |  | **Quell** |
| Rimed Steel | VII | Solid | Frost Stand | Cast Steel |  | **Broad** |
| Frozen Shard | VII | Solid | Frost Stand | Shard |  | Warded Shard |
| Warded Shard | VII | Solid | Ward Stand | Frozen Shard |  | Twin Shards |
| Twin Shards | VII | Solid | Mirror Circle | Warded Shard |  | **Echo** |
| Meltwater | VII | Liquid | Thaw Font | Glacial Ice-Ore |  | Frost Draught |
| Frost Draught | VII | Liquid | Winter Cauldron | Meltwater + Wraith Essence |  | **Chill** |
| Scrap | VIII | Solid | Slime Vat | Rejected Weapon + Void Slime Core |  | Reborn Ingot |
| Reborn Ingot | VIII | Solid | Ouroboros Circle | Scrap |  | Layered Billet |
| Layered Billet | VIII | Solid | Twining Forge | Reborn Ingot + Cast Steel |  | Blade, **Layered** |
| Living Graft | VIII | Solid | Bloom Stand | Leather + Sap |  | **Hunger** |
| Spent Shard | VIII | Solid | Hollow Stand | Charged Shard |  | **Hunger** |
| Aged Vitriol | VIII | Liquid | Hourglass Stand | Sap |  | **Sunder** |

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

- **Where every raw comes from is open.** Which realm, which node or which mob gives each of the nineteen raws has to be set for the technology tree. What the realms hold today ([_World_Map](../../04_Locations/_World_Map.md), [Combat › Mob Drops](../../06_Balancing/Combat.md#mob-drops)) was made for the cut pipelines and is a starting point only; Bark and Sap have never had a source.
- The tier beside an essence is its first use in the tree, not the first moment it can become a Core: Salamander Ichor and Void Slime Core may be at hand earlier, depending on where the raws come from.
- A Rejected Weapon is not defined beyond "a weapon the team gives up": does a weapon a client sent back count, and a faded one of the team's own?
- Materials named in examples that the tree does not have: Ancient Bog-Wood, Sun-Forged metal, Phoenix Feather.
