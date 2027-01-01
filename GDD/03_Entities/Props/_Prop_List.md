---
id: _Prop_List
type: roster
status: Draft
---

# Prop List

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **Balancing:** [Processing](../../06_Balancing/Processing.md) · **Technical:** [_Processing_Module › Data](../../../Technical_Design/Processing/_Processing_Module.md#data)

## Overview

The things of the world that players use. A prop is the same wherever it stands, so its behaviour is told once and a location only lists which props it has.

Back are the stations, the assembly bench, the mailbox and the Void Merchant. The lectern and the racks of the Armoury are told with research ([M_Research › The Armoury](../../02_Systems/Progression/M_Research.md#the-armoury)). The five storages are listed with their mechanic ([M_Material_Storage › The Five Storages](../../02_Systems/Inventory/M_Material_Storage.md#the-five-storages)). Every other prop returns with its system ([Waits for Later Steps](#waits-for-later-steps)).

## Roster

The props with a doc of their own.

| ID | Name | Group | Appears In | Status |
| --- | --- | --- | --- | --- |
| [E_Assembly_Bench](Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | Assembly Bench | Workstations | Workshop | Draft |
| [E_Mailbox_Nexus](Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Mailbox Nexus | Interactive | Workshop | Draft |
| [E_Void_Merchant](Interactive/E_Void_Merchant/E_Void_Merchant.md) | Void Merchant | Interactive | Workshop | Draft |

## Stations

What the four kinds are, and what all stations have in common: [M_Material_Processing](../../02_Systems/Processing/M_Material_Processing.md#station-kinds). What each product is made from: [_Item_List › Materials](../Items/_Item_List.md#materials) and [Components](../Items/_Item_List.md#components). The three that make components also work modifiers into them ([M_Weapon_Modifiers › Working One In](../../02_Systems/Crafting/M_Weapon_Modifiers.md#working-one-in)), and the Spirit Stand merges helpers ([M_Helpers › Making and Merging](../../02_Systems/Transport/M_Helpers.md#making-and-merging)). How long each takes, who works it and its fire: [Processing › Stations](../../06_Balancing/Processing.md#stations). Their look: [L00_Props › Stations of the Technology Tree](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#stations-of-the-technology-tree). None needs a doc of its own yet.

"In the game" says whether the station exists on this branch. When the team can build it, and when it learns a work of a later tier, says research ([M_Research › The Tree](../../02_Systems/Progression/M_Research.md#the-tree)). One that is in the game makes everything its row names, and nothing else yet ([Waits for Later Steps](#waits-for-later-steps)).

| Station | Kind | What it does | Makes | In the game |
| --- | --- | --- | --- | --- |
| Cinder Kiln | Maker | Burns Bog Oak down to charcoal | Charcoal | Yes |
| Emberheart Forge | Maker | A living coal smelts ore | Iron Ingot | Yes |
| Ember Stand | Stand | Makes what lies on it Hot | Glowing Ingot, and every other blade metal Hot | Yes |
| Rune Anvil | Maker | Hammers Hot metal into shape | Forged Head, Blade | Yes |
| Carving Spindle | Maker | Spins timber into shafts, and carves them | Turned Shaft, Hilt, Short Shaft, Long Shaft | Yes |
| Bramble Vat | Maker | Bark liquor turns pelt to leather | Leather | Yes |
| Whirling Cauldron | Mixer | Stirs what is put into it into one | Hide Glue, Maelstrom Draught, Smoke Ink, Frost Draught | Yes |
| Essence Extractor | Maker | Draws the essence out of an essence core | Verdant Essence, Salamander Essence, Wraith Essence, Void Essence | Yes |
| Drawing Eye | Maker | Pulls Hot iron through a rune eye | Wire | Yes |
| Rivet Stamp | Maker | Stamps wire into rivets | Rivets, Harvest Rig | Yes |
| Spirit Stand | Stand | Binds a spirit into what lies on it | Core, Imp, Pixie, Nixie | Yes |
| Mingling Crucible | Mixer | Melts metals together by ratio | Molten Steel, Star-steel | Yes |
| Casting Bed | Maker | Molten metal sets in rune moulds | Cast Steel | Yes |
| Grinding Maw | Mixer | A stone maw chews rock to powder, and powders into one | Flux, Brimstone Powder, Blasting Powder | Yes |
| Essence Alembic | Maker | Boils essence down to a concentrate | Essence Concentrate |  |
| Sky Stand | Stand | The light of the open sky changes what lies on it: moonlight draws the taint out of a concentrate, a storm makes a thing Charged, the dawn blesses steel | Moonwater, Charged Shard, Blessed Steel |  |
| Quenching Font | Mixer | A Hot part takes the bath's nature | Quenched Steel |  |
| Shadow Stand | Stand | Steeps a thing in the taint the Sky Stand left, curses it, or drains it | Blighted Steel, Hexed Steel, Spent Shard |  |
| Crystal Garden | Maker | Seed shards grow in essence concentrate | Shard |  |
| Filament Loom | Maker | Winds wire around quartz | Filament |  |
| Prism Stand | Stand | Tunes a thing to one Element | Attuned Shard |  |
| Transmutation Circle | Circle | Turns one material into another, and a made thing back to stock | Quicksilver, Reborn Ingot | Yes |
| Smoke Snare | Maker | Binds smoke before it drifts off | Bound Smoke |  |
| Rune Scriber | Maker | An enchanted quill inks runes | Smoke Rune |  |
| Sand Hearth | Maker | Melts powder into glass | Lens |  |
| Frost Stand | Stand | Freezes what lies on it | Rimed Steel, Frozen Shard |  |
| Ward Stand | Stand | Seals a thing: its condition stops fading | Warded Shard |  |
| Mirror Circle | Circle | Turns one thing into a matched pair | Twin Shards |  |
| Thaw Font | Maker | Melts Ice-Ore, drop by drop | Meltwater |  |
| Slime Vat | Maker | A living slime eats old weapons | Scrap |  |
| Twining Forge | Mixer | Folds metals, layer on layer | Layered Billet |  |
| Hourglass Stand | Stand | A year passes in a minute on it: a liquid ages, a graft takes | Aged Vitriol, Living Graft |  |

## Waits for Later Steps

What the list holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The roster of the other props,** each with its doc and its system: doors, portals and chutes; the Great Crucible; the nodes of the realms; and the props that `master` names without a doc.
