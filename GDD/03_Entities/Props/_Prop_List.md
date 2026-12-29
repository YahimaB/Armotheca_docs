---
id: _Prop_List
type: roster
status: Draft
---

# Prop List

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **Balancing:** [Exploration › Nodes](../../06_Balancing/Exploration.md#nodes)

## Overview

World objects players interact with. Props are reused across locations, so behaviour lives here and each location lists which props it contains.

- `Interactive/`: doors, portals, chutes, the mailbox, the merchant.
- `Workstations/`: the assembly bench, the Great Crucible and the stations cut on 2026-12-27. Look and modeling requirements: [L00_Props › Workstations](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).
- The 32 stations of the technology tree have no docs of their own yet; they are listed in [Stations of the Technology Tree](#stations-of-the-technology-tree). Their look: [L00_Props › Stations of the Technology Tree](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#stations-of-the-technology-tree).
- `Resource_Nodes/`: harvestable nodes in realms. Look and modeling requirements: [Realm Props › Resource Nodes](../../../Art_Direction/01_Shared/Realm_Props.md#resource-nodes).

## Roster

| ID | Name | Group | Appears In | Status |
| --- | --- | --- | --- | --- |
| [E_Magic_Door](Interactive/E_Magic_Door/E_Magic_Door.md) | Magic Door | Interactive | Workshop | Draft |
| [E_Exit_Portal](Interactive/E_Exit_Portal/E_Exit_Portal.md) | Exit Portal | Interactive | Every realm (Entry) | Draft |
| [E_Aether_Chute](Interactive/E_Aether_Chute/E_Aether_Chute.md) | Aether Drop-Chute | Interactive | Every realm (Entry) → workshop basket | Draft |
| [E_Mailbox_Nexus](Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Mailbox Nexus | Interactive | Workshop | Draft |
| [E_Void_Merchant](Interactive/E_Void_Merchant/E_Void_Merchant.md) | Void Merchant | Interactive | Workshop | Draft |
| [E_Smelting_Forge](Workstations/E_Smelting_Forge/E_Smelting_Forge.md) | Smelting Forge | Workstations | White-block build only | Cut |
| [E_Anvil](Workstations/E_Anvil/E_Anvil.md) | Anvil | Workstations | White-block build only | Cut |
| [E_Quenching_Basin](Workstations/E_Quenching_Basin/E_Quenching_Basin.md) | Quenching Basin | Workstations | White-block build only | Cut |
| [E_Woodworking_Lathe](Workstations/E_Woodworking_Lathe/E_Woodworking_Lathe.md) | Woodworking Lathe | Workstations | White-block build only | Cut |
| [E_Carving_Bench](Workstations/E_Carving_Bench/E_Carving_Bench.md) | Carving Bench | Workstations | White-block build only | Cut |
| [E_Arcane_Extractor](Workstations/E_Arcane_Extractor/E_Arcane_Extractor.md) | Arcane Extractor | Workstations | White-block build only | Cut |
| [E_Purity_Distiller](Workstations/E_Purity_Distiller/E_Purity_Distiller.md) | Purity Distiller | Workstations | White-block build only | Cut |
| [E_Assembly_Bench](Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | Assembly Bench | Workstations | Workshop | Draft |
| [E_Great_Crucible](Workstations/E_Great_Crucible/E_Great_Crucible.md) | The Great Crucible | Workstations | Workshop, Crucible Hall | Draft |
| [E_Mineral_Vein](Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md) | Mineral Vein | Resource Nodes | Realms | Draft |
| [E_Arcane_Flora](Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md) | Arcane Flora | Resource Nodes | Realms | Draft |

## Stations of the Technology Tree

The stations the team researches ([M_Research](../../02_Systems/Progression/M_Research.md)), in the order of the tree. What the four kinds are: [M_Material_Processing › Station Kinds](../../02_Systems/Processing/M_Material_Processing.md#station-kinds). What each product is made from: [_Item_List › Materials](../Items/_Item_List.md#materials). The Rune Anvil, the Carving Spindle and the Spirit Stand also make the weapon's components and work modifiers into them ([M_Material_Processing › Components](../../02_Systems/Processing/M_Material_Processing.md#components)). None has a doc of its own yet. Duration, work and fire of each: [Processing › Stations](../../06_Balancing/Processing.md#stations).

A station's ID in code and in asset names is its name in PascalCase without spaces: `CinderKiln`, `EmberheartForge`. The same rule gives a material its ID: `CastSteel`, `StarSteel`, `GlacialIceOre`.

A product with a tier in brackets is a new work: the station learns it in that tier, by a research of its own ([M_Research](../../02_Systems/Progression/M_Research.md#rules)). A station with several works is set to one of them ([M_Material_Processing › Chains](../../02_Systems/Processing/M_Material_Processing.md#chains)).

| Station | Kind | Tier | What it does | Makes |
| --- | --- | --- | --- | --- |
| Cinder Kiln | Maker | I | Burns Bog Oak down to charcoal | Charcoal |
| Emberheart Forge | Maker | I | A living coal smelts ore | Iron Ingot |
| Ember Stand | Stand | I | Makes what lies on it Hot | Glowing Ingot |
| Rune Anvil | Maker | I | Hammers Hot metal into shape | Forged Head, Blade |
| Carving Spindle | Maker | I | Spins timber into shafts | Turned Shaft, Hilt, Short Shaft, Long Shaft |
| Bramble Vat | Maker | II | Bark liquor turns pelt to leather | Leather |
| Whirling Cauldron | Mixer | II | Stirs what is put into it into one: glue first, draughts and ink later | Hide Glue; Maelstrom Draught (IV); Smoke Ink (VI); Frost Draught (VII) |
| Essence Extractor | Maker | II | Draws the essence out of an essence core | Verdant Essence, Salamander Essence, Wraith Essence, Void Essence |
| Drawing Eye | Maker | II | Pulls Hot iron through a rune eye | Wire |
| Rivet Stamp | Maker | II | Stamps wire into rivets | Rivets, Harvest Rig |
| Spirit Stand | Stand | II | Binds a spirit into what lies on it | Imp, Core, Pixie; Nixie, once a station that makes something Shapeless is researched |
| Mingling Crucible | Mixer | III | Melts metals together by ratio | Molten Steel; Star-steel (V) |
| Casting Bed | Maker | III | Molten metal sets in rune moulds | Cast Steel |
| Grinding Maw | Mixer | III | A stone maw chews rock to powder, and powders into one | Flux, Brimstone Powder, Blasting Powder |
| Essence Alembic | Maker | IV | Boils essence down to a concentrate | Essence Concentrate |
| Sky Stand | Stand | IV | The light of the open sky changes what lies on it: moonlight draws the taint out of a concentrate, a storm makes a thing Charged, the dawn blesses steel | Moonwater; Charged Shard (V); Blessed Steel (VI) |
| Quenching Font | Mixer | IV | A Hot part takes the bath's nature | Quenched Steel |
| Shadow Stand | Stand | IV | Steeps a thing in the taint the Sky Stand left, curses it, or drains it | Blighted Steel, Hexed Steel; Spent Shard (VIII) |
| Crystal Garden | Maker | V | Seed shards grow in essence concentrate | Shard |
| Filament Loom | Maker | V | Winds wire around quartz | Filament |
| Prism Stand | Stand | V | Tunes a thing to one Element | Attuned Shard |
| Transmutation Circle | Circle | V | Turns one material into another, and a made thing back to stock | Quicksilver; Reborn Ingot (VIII) |
| Smoke Snare | Maker | VI | Binds smoke before it drifts off | Bound Smoke |
| Rune Scriber | Maker | VI | An enchanted quill inks runes | Smoke Rune |
| Sand Hearth | Maker | VI | Melts powder into glass | Lens |
| Frost Stand | Stand | VII | Freezes what lies on it | Rimed Steel, Frozen Shard |
| Ward Stand | Stand | VII | Seals a thing: its condition stops fading | Warded Shard |
| Mirror Circle | Circle | VII | Turns one thing into a matched pair | Twin Shards |
| Thaw Font | Maker | VII | Melts Ice-Ore, drop by drop | Meltwater |
| Slime Vat | Maker | VIII | A living slime eats old weapons | Scrap |
| Twining Forge | Mixer | VIII | Folds metals, layer on layer | Layered Billet |
| Hourglass Stand | Stand | VIII | A year passes in a minute on it: a liquid ages, a graft takes | Aged Vitriol, Living Graft |

## Gaps

Mentioned in the design or in the build, but without a doc yet:

- Storage crate (workshop backpack drop-off, [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md)); shelves, one per item, in the build.
- Weapon Rack (keeps finished weapons), Void Bin (destroys items) and Training Dummy (in the build only; since weapons no longer attack in the workshop it stands in the test arena, not in the hall).
- Receiving baskets for the Aether Chute and for rigs, one beside each door. A basket keeps raws as a stock that players take out into the backpack; anything else lies in it as an item.
- Catalyst display pedestal ([E_Primordial_Catalyst](../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md)).
- Upgrade ledger of the cut workshop tiers, in the build only ([M_Workshop_Tiers](../../02_Systems/Progression/M_Workshop_Tiers.md)). The lectern of the Armoury takes its place.
- The Armoury: eight racks on the north-east wall of the Workshop Hall, one for each tier, and the lectern with the technology tree before them ([M_Research](../../02_Systems/Progression/M_Research.md#the-armoury)).
- Harvest Rig ([M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md)).
- What holds and keeps the states of matter. Vessels, seen only while they are full, on the floor and as the picture of a backpack slot ([M_Item › Containers](../../02_Systems/Inventory/M_Item.md#containers), [Vessels](../../02_Systems/Inventory/M_Item.md#vessels)): Ember Pot, Pot, Ladle, Sack, Phial, Jar. Stores, all two cells wide and one deep ([M_Material_Storage](../../02_Systems/Processing/M_Material_Storage.md#stores)): Raw Shelf, Rack, Lidded Pot, Bin, Tank.
- Pixie and nixie: sit on a perch of an output ([M_Material_Processing › Perches](../../02_Systems/Processing/M_Material_Processing.md#perches)) and carry from it to one target, a pixie what is Shaped, a nixie what is Shapeless. Their rules are in [M_Material_Transport › Pixies](../../02_Systems/Processing/M_Material_Transport.md#pixies) and [Nixies](../../02_Systems/Processing/M_Material_Transport.md#nixies).
- Essence Extractor: it has no model and no look yet.
- Grand Assembly Bench and high-speed lathe used by the ritual ([M_Forging_Ritual](../../02_Systems/Endgame/M_Forging_Ritual.md)).
- Runed Mallet and tongs (tools used at stations).
- Rune Lift: a see-through rune platform that fills the open middle of the Tower of Void Rooms and is the only way between its levels; it fades when left empty and comes back when a player walks up to a walkway edge ([L00_Workshop](../../04_Locations/L00_Workshop/L00_Workshop.md)).
- Void-room doors in the Tower of Void Rooms ([Prototype: Void Factory](../../../Development_Phases/Prototype_Void_Factory.md#void-room)).
